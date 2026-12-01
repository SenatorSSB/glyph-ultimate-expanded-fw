"""Inspect linked routed gameplay and managed admission on an extracted Mk6 ELF."""
import argparse
import hashlib
import gzip
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def load(path):
    return json.loads(path.read_bytes())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Graph:
    def __init__(self, directory):
        self.directory = directory
        self.functions = load(directory/'functions.json')
        self.vtables = load(directory/'vtables.json')

    def one(self, prefix):
        if prefix in self.functions:
            return prefix
        names = [n for n in self.functions if n.startswith(prefix) and '::{lambda' not in n]
        if len(names) != 1:
            raise ValueError(f'{prefix}: {names}')
        return names[0]

    def slot(self, prefix):
        name = self.one(prefix)
        entries = self.vtables['vtable for Ultimate']
        if not any(name in entry['aliases'] for entry in entries):
            raise ValueError('missing Ultimate slot '+name)
        return name

    def frame(self, name):
        return self.functions[self.one(name)]['resolved_frame_bytes']

    def depth(self, name, virtual=None, exclusions=None, chain=()):
        virtual = virtual or {}
        exclusions = exclusions or {}
        name = self.one(name)
        row = self.functions[name]
        if name.startswith(('operator new', 'operator delete', 'malloc', 'calloc', 'realloc', 'free', 'lfs_', 'ProfileStore::')):
            raise ValueError('unexpected allocator or filesystem operation '+name)
        if name in chain:
            raise ValueError('unmodeled recursion ' + name)
        # Source-qualified RP2040 BOOTROM and compiler veneers from retained
        # native/GOPT stack proofs. Copy and zero include the ROM implementation.
        rom = {'__wrap___aeabi_memcpy':12, '__wrap_memset':8, '__aeabi_llsl':0, '__aeabi_llsr':0,
               '____aeabi_llsl_veneer':4, '____aeabi_llsr_veneer':4,
               '__memcmp_veneer':16, '__memmove_veneer':12}
        if name in rom:
            if row['calls'] or row['tail'] or row['indirect'] or row['resolved_frame_bytes'] > rom[name]:
                raise ValueError('changed ROM/veneer '+name)
            return [(name,rom[name])]
        if row['indirect'] and name not in virtual:
            raise ValueError('unresolved indirect '+name+str(row['indirect']))
        edges = {e['name'] for e in row['calls'] + row['tail']}
        edges.difference_update(exclusions.get(name, ()))
        if row['indirect']:
            edges.update(virtual[name])
        routes = [self.depth(child, virtual, exclusions, (*chain,name)) for child in sorted(edges)]
        return [(name,row['resolved_frame_bytes'])] + max(routes, key=route_sum, default=[])


def route_sum(components):
    return sum(n for _,n in components)


def measure(g, routed):
    vtab = g.slot('ControllerMode::UpdateDirections(')
    application = 'ultimate_native::(anonymous namespace)::ApplyOutputs('
    evaluator=g.one('ultimate_native::EvaluateRouted(' if routed else 'ultimate_native::Evaluate(')
    apply = g.one(application) if any(n.startswith(application) for n in g.functions) else evaluator
    virtual={apply:[vtab]}
    # GCC can inline ABI3 selection into EvaluateRouted alongside the ABI2
    # arm. Its sole indirect call invokes UpdateDirections on the same mode.
    if routed and evaluator != apply and g.functions[evaluator]['indirect']:
        site, = g.functions[evaluator]['indirect']
        address = site['at'][2:]
        register = re.fullmatch(r'blx\s+(r[0-7])', site['instruction']).group(1)
        slot, = [e['offset_from_vptr'] for e in g.vtables['vtable for Ultimate'] if vtab in e['aliases']]
        asm = (g.directory/'disassembly.txt').read_text()
        # Verify the exact slot load and absence of an intervening register
        # write. A changed indirect sequence must receive fresh inspection.
        pattern = (rf'ldr\s+{register}, \[r[0-7], #{slot}\][^\n]*\n'
                   rf'(?:[^\n]*\s(?:mov|ldr|str)s?\s+(?!{register}\b)[^\n]*\n){{0,4}}'
                   rf'{address}:.*blx\s+{register}\b')
        if not re.search(pattern, asm):
            raise ValueError('review changed ABI3 UpdateDirections call')
        virtual[evaluator] = [vtab]
    eval_depth = g.depth(evaluator, virtual)
    backend = 'CommunicationBackend::UpdateOutputs()'
    sources=['NintendoSwitchBackend','XInputBackend','DInputBackend','GamecubeBackend']
    routes={}
    for source in sources:
        name=source+'::SendReport()'
        v=g.vtables['vtable for '+source]
        if not any(backend in entry['aliases'] for entry in v):
            raise ValueError('missing backend dispatch '+source)
        parts = [(n,g.frame(n)) for n in ('main','loop',name)]
        if routed:
            # Receiver is the selected Ultimate mode, with UsesRoutedStream true.
            # The legacy UpdateOutputs virtual is exclusively in the false arm.
            front=g.slot('Ultimate::UpdateRoutedOutputs(')
            mode_targets=[g.slot(k) for k in ('Ultimate::UsesRoutedStream(', 'Ultimate::DiagnosticNativeGeneration(')]
            for lam in (source+'::BackendId(', source+'::SupportsRoutedGameplay(', source+'::RoutedSession('):
                item=g.one(lam)
                if not any(item in entry['aliases'] for entry in v):
                    raise ValueError('missing backend slot '+item)
                mode_targets.append(item)
            calls={**virtual,front:[*mode_targets[:2],g.slot('InputMode::HandleRemap(')],
                        backend:[front,*mode_targets]}
            generation = mode_targets[1]
            if g.functions[generation]['indirect']:
                site, = g.functions[generation]['indirect']
                offset, = [e['offset_from_vptr'] for e in g.vtables['vtable for Ultimate']
                           if mode_targets[0] in e['aliases']]
                # HasNativeEngine calls UsesRoutedStream. The conditional
                # devirtualization emits a single indirect fall-through target.
                addr = site['at'][2:]
                reg = re.fullmatch(r'blx\s+(r[0-7])', site['instruction']).group(1)
                asm = (g.directory/'disassembly.txt').read_text()
                if not re.search(rf'ldr\s+{reg}, \[{reg}, #{offset}\]\n[^\n]*cmp\s+{reg}, [^\n]+\n'
                                 rf'[^\n]*bne.n\s+{addr} ', asm):
                    raise ValueError('review changed generation query')
                calls[generation] = [mode_targets[0]]
            # If the build splits the routed backend's work into a helper, it
            # has the same receiver and mode as the original member function.
            for target in g.functions[backend]['calls']+g.functions[backend]['tail']:
                helper=target['name']
                if helper.startswith('CommunicationBackend::') and 'Routed' in helper:
                    calls[helper]=[front,*mode_targets]
            parts+=g.depth(backend,calls)
        else:
            parts.append((backend,g.frame(backend)))
            front=g.one('ControllerMode::UpdateOutputs(')
            override='Ultimate::UpdateOutputs('
            if any(n.startswith(override) for n in g.functions):
                gateway=g.slot(override)
                row=g.functions[gateway]
                if front not in {e['name'] for e in row['calls']+row['tail']}:
                    raise ValueError('missing legacy base-mode dispatch')
                if front in {e['name'] for e in row['tail']}:
                    # Tail transfer drops the caller's frame; use the larger of
                    # the two alternatives to allow its mode check as well.
                    if g.frame(gateway) > g.frame(front):
                        raise ValueError('review changed legacy tail wrapper')
                else:
                    parts.append((gateway,g.frame(gateway)))
            else:
                g.slot(front)
            dispatch=g.slot('Ultimate::UpdatePreprocessedOutputs(')
            parts+= [(front,g.frame(front)),(dispatch,g.frame(dispatch))]
            parts += eval_depth
        parts += [('physical IRQ (inclusive upper)',408)]
        routes[source] = {'upper':route_sum(parts), 'components':parts}
    return {'gameplay':routes, 'evaluate_subtree':eval_depth}


def installed_admission(g, paths):
    # This prefix includes IRQ in the classifier context. See the qualified
    # inclusive owner bound of 680 in the current core0.py checker.
    valid = g.one('ultimate_native::ValidProfile(')
    def find(part):
        names = [n for n in g.functions if part in n and '::{lambda' not in n]
        if len(names) != 1:
            raise ValueError((part, names))
        return names[0]
    def frames(*tokens):
        return [(find(n),g.frame(find(n))) for n in tokens]
    store_validate = frames('ProfileStore::ValidateProfile(', 'validate_ultimate_profile_semantics(',
                            '::validate_ultimate_profile_semantics_impl(', '::ultimate_profile_semantics_error(')
    classifier = [('maximum classifier owner inclusive of IRQ',680)]
    classifier += frames('::ClassifyNamespaceInto(')
    outer = max((frames('Classifier::'+phase+'(') for phase in ('RunInstalled','RunBaseline','RunFinal')), key=route_sum)
    reader = classifier + outer + frames('Classifier::OwnedSet(', 'GlyphPackageSourceReader::Native(',
                                            'GlyphPackageSourceReader::ValidateMaterializedNative()')
    def entry(reader):
        return reader + store_validate + paths[valid]
    accepted_rich = [('main',g.frame('main')),('loop',g.frame('loop'))]
    accepted_rich += frames('ConfiguratorBackend::SendReport()')
    accepted_rich += [('retained caller reserve',64)]
    package=[('packet foreground including dispatch, from retained core0 proof',168)]
    package+=max((frames('ProfileStore::'+n+'(') for n in ('PreparePackageTransaction','PrepareLifecycleTransaction')),key=route_sum)
    boot=[('main',g.frame('main')),('setup',g.frame('setup'))]+frames('InitializeBootBackends()', 'initialize_backends(', '::FinishBackendPhase()', 'set_mode(CommunicationBackend', 'Ultimate::SetConfig(')
    chord=[('main',g.frame('main')),('loop',g.frame('loop'))]
    chord+=max((frames(k) for k in ('::persist_managed_chord(', '::service_profile_selection(')),key=route_sum)
    chord+=frames('profile_selection::Persist<')
    return {
        'package.direct_native_validation':entry(package)+[('Configurator IRQ',348)],
        'package.direct_native_context':package+paths[g.one('ultimate_native::ContextMatches(')]+[('Configurator IRQ',348)],
        'mode.boot_context':boot+paths[g.one('ultimate_native::ContextMatches(')]+[('physical IRQ',408)],
        'mode.chord_context':chord+paths[g.one('ultimate_native::ContextMatches(')]+[('physical IRQ',408)],
        'classifier.migration.raw_profile_validation':entry(classifier+outer+frames('Classifier::Migration(', 'GlyphPackageSourceReader::Profile(')),
        'classifier.intent.managed_profile_validation':entry(classifier+outer+frames('GlyphPackageSourceReader::Profile(')),
        'rich.read.native_context': accepted_rich + frames('ConfiguratorBackend::HandleRichProfileRead()', 'ConfiguratorBackend::PrepareRichProfileRead(') + paths[g.one('ultimate_native::ContextMatches(')] + [('Configurator IRQ',348)],
        'classifier.native_validation':entry(reader),
        'classifier.native_context':reader+paths[g.one('ultimate_native::ContextMatches(')],
        'rich.read.native_validation':entry(accepted_rich + frames('ConfiguratorBackend::HandleRichProfileRead()',
                'ConfiguratorBackend::PrepareRichProfileRead(', 'ProfileStore::ReadRich(', 'ProfileStore::ReadProfile('))
                + [('Configurator IRQ',348)],
    }




def arm_layout(repo, toolchain, out):
    """Use the target's generated schema headers and both ARM enum layouts."""
    src=out/'abi-layout.cpp'
    src.write_text('''#include "core/CommunicationBackend.hpp"
#include "modes/UltimateNativeEvaluator.hpp"
#include "modes/UltimateNativeProfile.cpp"
char routed_validator_inputs[sizeof(ultimate_native::RoutedInputs)];
char routed_validator_roles[sizeof(ultimate_native::RoleBits)];
char routed_stream[sizeof(RoutedGameplayStream)];
char routed_history[sizeof(RoutedGameplayStream::axes)];
char communication_backend[sizeof(CommunicationBackend)];
char native_view[sizeof(ultimate_native::PreparedView)];
char native_frame[sizeof(ultimate_native::FrameState)];
char native_active[sizeof(ultimate_native::OwnedProgram)];
char native_candidate[sizeof(ultimate_native::CandidateWorkspace)];
char native_body[ultimate_native::kBodyMax];
''')
    sizes={}
    includes=[repo/x for x in ('tools/fixtures/stage_c_ultimate_profiles_host/include',
            '.pio/build/glyph_mk6/nanopb/generated-src','.pio/libdeps/glyph_mk6/Nanopb','include','HAL/pico/include','src')]
    for abi,flags in [('short','-fshort-enums'),('no-short','-fno-short-enums')]:
        obj=out/(abi+'-layout.o')
        subprocess.run([toolchain/'arm-none-eabi-g++','-std=c++17','-mcpu=cortex-m0plus','-mthumb','-O3',
                        '-fno-exceptions','-fno-rtti',flags,*[f'-I{x}' for x in includes],'-c',src,'-o',obj],check=True)
        nm=subprocess.check_output([toolchain/'arm-none-eabi-nm','-S',obj],text=True)
        sizes[abi]={m[1]:int(m[0],16) for m in re.findall(r'^[0-9a-f]+ ([0-9a-f]+) B ((?:routed_|native_|communication_backend)\w*)$',nm,re.M)}
        (out/(abi+'-layout.nm')).write_text(nm)
    return sizes

def observer_and_rx(g):
    # The complete Config codec bound includes UltimateProfile as a submessage.
    # A standalone legacy UltimateProfile is shallower. Native schema 5 has one
    # bytes callback at top level; its long bytes go through the same SHA writer.
    def parts(*names):
        return [(n,g.frame(n)) for n in names]
    poll=next(n for n in g.functions if n.startswith('void runtime_identity::Service::Poll<'))
    caller=parts('main','loop',poll,'runtime_identity::Observe(')
    digest_prefix=caller+parts('runtime_identity::PayloadDigest(')
    sink=next(n for n in g.functions if n.startswith('runtime_identity::PayloadDigest(') and '::{lambda' in n)
    tx=digest_prefix+[('historical full Config encode (including nested messages)',712)]+g.depth(sink)
    rx=parts('main','loop','ConfiguratorBackend::SendReport()')
    candidates=('ConfiguratorBackend::HandleRuntimeIdentity()', 'ConfiguratorBackend::ReceiveProfileStore()')
    rx+=max((parts(n) for n in candidates),key=route_sum)
    rx+=parts('ConfiguratorBackend::ReadPacket(')
    cobs=max((parts('packetio::COBSStream::'+n+'()') for n in ('read','available','peek','next')),key=route_sum)
    coord=max((parts('CoordinatedCdcStream::'+n+'()') for n in ('read','available','peek')),key=route_sum)
    return {
        'identity.legacy_digest':tx+[('physical IRQ',408)],
        'identity.native_context':caller+g.depth('ultimate_native::ContextMatches(')+[('physical IRQ',408)],
        'identity.native_digest':digest_prefix + parts('pb_encode','encode_field','pb_default_field_callback',
                'ultimate_native::(anonymous namespace)::Encode(', 'pb_encode_string','pb_write')
            + g.depth(sink) + [('physical IRQ',408)],
        'configurator.read_packet':rx + [('retained caller reserve',64)] + cobs + coord +
            [('bounded foreground USB / delay leaf envelope',264),('Configurator IRQ',348)]
    }

def run(script, *args, log):
    with log.open('w') as output:
        subprocess.run([sys.executable, str(script), *map(str, args)], stdout=output, check=True)


def shape(row):
    return (row['resolved_frame_bytes'], sorted({e['name'] for e in row['calls']}),
            sorted({e['name'] for e in row['tail']}), sorted({e['instruction'] for e in row['indirect']}))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--elf',type=Path,required=True)
    parser.add_argument('--map',type=Path,required=True)
    parser.add_argument('--source',required=True)
    controls=parser.add_mutually_exclusive_group()
    controls.add_argument('--baseline-resource',type=Path,help='Output directory of accepted 7396b7b1 extract.py')
    controls.add_argument('--baseline-elf',type=Path,help='Accepted 7396b7b1 ELF, SHA-256 verified before extraction')
    parser.add_argument('--toolchain',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--require-engineering-targets',action='store_true')
    a=parser.parse_args()
    out=a.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    tools=a.repo/'docs/planning/gopt-qualification/resource'
    if a.baseline_elf:
        if digest(a.baseline_elf) != '97f271469e7085a1eaabc04cbfdc6c2e1b9a98d7cb2f37cf44c56d6859037657':
            raise ValueError('wrong accepted 7396b7b1 ELF')
        a.baseline_resource=out/'accepted'
        run(tools/'extract.py','--elf',a.baseline_elf,'--output-dir',a.baseline_resource,'--toolchain',a.toolchain,log=out/'baseline-extract.log')
    if not a.baseline_resource:
        a.baseline_resource=out/'accepted'
        a.baseline_resource.mkdir(exist_ok=True)
        for name in ('functions','vtables'):
            packed=Path(__file__).with_name('accepted-7396b7b1-'+name+'.json.gz')
            (a.baseline_resource/(name+'.json')).write_bytes(gzip.decompress(packed.read_bytes()))
    if digest(a.baseline_resource/'vtables.json') != 'b151eb0e0bc4e23b7dba91eca11f20bfa00e534e184eb23139e8eb9acc9cbd26':
        raise ValueError('wrong accepted 7396b7b1 vtable inventory')
    if digest(a.baseline_resource/'functions.json') != 'e2414f7511c27e6c94869b1412edc3c4038cfff594b7a571dcebee9551242a01':
        raise ValueError('wrong accepted 7396b7b1 resource inventory')
    if not len(a.source)==40 or bytes.fromhex(a.source) not in a.elf.read_bytes():
        raise ValueError('exact SHA missing from supplied ELF')
    if not a.map.is_file():
        raise ValueError('missing linked MAP')
    tools=a.repo/'docs/planning/gopt-qualification/resource'
    elf=out/'firmware.elf'
    if elf.resolve()!=a.elf.resolve():
        shutil.copyfile(a.elf,elf)
    resource=out/'resource'
    run(tools/'extract.py','--elf',elf,'--output-dir',resource,'--toolchain',a.toolchain,log=out/'extract.log')
    run(tools/'core1.py','--output-dir',resource,log=out/'core1.log')
    run(tools/'core0.py','--resource',resource,'--baseline-functions',a.baseline_resource/'functions.json',
        '--baseline-ledger',a.repo/'docs/runtime_config/package_active_profile_display/resource/baseline-resource-source-predicate-ledger.json.gz',
        '--output',out/'core0.json',log=out/'core0.log')
    old=Graph(a.baseline_resource)
    new=Graph(resource)
    # New USB lifecycle callback may execute in foreground or TinyUSB IRQ.
    # It must be a zero-frame leaf. Preserve the old enclosure for tud_task_ext.
    irq_leaf=new.functions[new.one('tud_mount_cb')]
    if shape(irq_leaf) != (0,[],[],[]):
        raise ValueError('mount callback is no longer a leaf')
    for name in ('usb_task_irq()', 'TinyUSB_Device_Task','tud_mounted'):
        if shape(old.functions[old.one(name)]) != shape(new.functions[new.one(name)]):
            raise ValueError('review changed USB intermediate '+name)
    before=shape(old.functions[old.one('tud_task_ext')])
    after=shape(new.functions[new.one('tud_task_ext')])
    if before[0]!=after[0] or set(before[1])|{'tud_mount_cb'}!=set(after[1]) or before[2:]!=after[2:]:
        raise ValueError('review changed TinyUSB IRQ enclosure')
    old_summary=measure(old,False)
    new_summary=measure(new,True)
    new_summary["abi1"]=measure(new,False)
    for root in ['ultimate_native::ValidProfile(', 'ultimate_native::ContextMatches(', 'ultimate_native::PreserveProfile(']:
        old_summary[root]=old.depth(root)
        new_summary[root]=new.depth(root)
    new_summary['routed_admission_subtree']=new.depth('ultimate_native::(anonymous namespace)::RoutedAdmission(')
    roots={new.one(n):new.depth(n) for n in ('ultimate_native::ValidProfile(', 'ultimate_native::ContextMatches(')}
    new_summary['transaction_routes']=installed_admission(new, roots)
    new_summary['transaction_routes'].update(observer_and_rx(new))
    graph_delta={}
    for name in sorted(old.functions.keys() | new.functions.keys()):
        prev=old.functions.get(name);cur=new.functions.get(name)
        if prev is None or cur is None or shape(prev)!=shape(cur):
            graph_delta[name]=[shape(prev) if prev else None, shape(cur) if cur else None]
    (out/'changed-shapes.json').write_text(json.dumps(graph_delta,indent=2)+'\n')
    c0=load(out/'core0.json')
    c1=load(resource/'core1-bound-graph.json')
    if c1['unknown']:
        raise ValueError('unresolved core1 edges')
    sections=load(resource/'summary.json')
    map_text=a.map.read_text()
    for name in ('.boot2','.text','.rodata','.data','.bss'):
        match=re.search(r'^'+re.escape(name)+r'\s+(0x[0-9a-fA-F]+)\s+(0x[0-9a-fA-F]+)',map_text,re.M)
        if not match or tuple(int(x,16) for x in match.groups())!=(sections['sections'][name]['address'],sections['sections'][name]['size']):
            raise ValueError('ELF and MAP section differ: '+name)
    layouts=arm_layout(a.repo,a.toolchain,out)
    sym={s['name']:s['address'] for s in load(resource/'symbols.json')}
    gaming = max(r['upper'] for r in new_summary['gameplay'].values())
    route_costs = {n:route_sum(p) for n,p in new_summary['transaction_routes'].items()}
    flash=sum(sections['sections'][n]['size'] for n in ('.boot2','.text','.rodata','.data'))
    report = {'source':a.source,'elf_sha256':digest(elf),'map_sha256':digest(a.map),
              'whole_core0_retained_routes':len(c0['routes']),'core0_retained_bound':c0['maximum_affected_route'],
              'core1_setup':c1['bounds']['setup1']['bound'],'core1_loop':c1['bounds']['loop1']['bound'],
              'core1_envelope':max(c1['bounds'][k]['bound'] for k in ('setup1','loop1'))+16+68,
              'core0_additional_admission_bounds':route_costs,'routed_frame_plus_foreground_and_irq':gaming,
              'stack_reservations':sections['stack_reservations'],'elf_static_bytes':sections['static'],
              'heap_capacity':sections['heap_capacity'],'flash_program_bytes':flash,'flash_program_delta':flash-657004,
              'initialized_flash_span':sym['__flash_binary_end']-sym['__flash_binary_start'],
              'flash_partition_bytes':sym['_FS_start']-sym['__flash_binary_start'],
              'filesystem_bytes':sym['_FS_end']-sym['_FS_start'],
              'shape_changes':len(graph_delta),'hardware_peak_and_timing':'NOT_MEASURED'}
    report['legacy_frame_plus_foreground_and_irq']=max(r['upper'] for r in new_summary['abi1']['gameplay'].values())
    report['accepted_frame_plus_foreground_and_irq']=max(r['upper'] for r in old_summary['gameplay'].values())
    report['proposed_additional_hot_stack_bytes']=gaming-report['accepted_frame_plus_foreground_and_irq']
    report['arm_layout_bytes']=layouts
    report['hot_frame_allocations']=0
    report['routed_admission_subtree_bytes']=route_sum(new_summary['routed_admission_subtree'])
    report['hard_checks']={'both_stack_reservations':report['stack_reservations']==[2048,2048],
                            'native_objects':all(row['native_frame']<=144 and row['native_view']<=560 and
                               row['native_active']+row['native_candidate']<=7800 and row['native_body']==3336 and
                               row['routed_history']==4 and row['routed_stream']<=16 and
                               row['routed_validator_inputs']+row['routed_validator_roles']<=256 for row in layouts.values()),
                           'static':report['elf_static_bytes']<=199632,
                           'core1':report['core1_envelope']<=1152,
                           'core0':max(gaming,report['legacy_frame_plus_foreground_and_irq'],c0['maximum_affected_route'],*route_costs.values())<=2048,
                           'flash':sym['__flash_binary_end']<=sym['_FS_start'] and report['flash_partition_bytes']==1568768,
                           'filesystem':report['filesystem_bytes']==524288}
    report['initial_engineering_targets']={'additional_routed_stack_at_most_16':report['proposed_additional_hot_stack_bytes']<=16,
                                          'additional_abi1_stack_at_most_16':report['legacy_frame_plus_foreground_and_irq']-report['accepted_frame_plus_foreground_and_irq']<=16,
                                          'additional_flash_at_most_4096':report['flash_program_delta']<=4096}
    (out/'composition.json').write_text(json.dumps({'accepted':old_summary,'candidate':new_summary},indent=2)+'\n')
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    if not all(report['hard_checks'].values()) or (a.require_engineering_targets and not all(report['initial_engineering_targets'].values())):
        raise SystemExit(1)

if __name__=='__main__':
    main()
