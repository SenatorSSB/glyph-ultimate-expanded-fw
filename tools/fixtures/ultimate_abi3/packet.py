"""Reproduce the five host-only package bodies and seal the WUP-028 packet."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
FIXTURES = ROOT / "tools/fixtures/ultimate_abi3"
PACKET = ROOT / "docs/evidence/routed_stick_abi3/hardware"
PROFILES = ("multi", "last", "nr", "sparse", "fixed")


def encode(message):
    return message.SerializeToString(deterministic=True)


def generate(cfg, pkg, destination):
    from convert_glyph_native_ultimate_profile import preprocessing_bytes
    rows = {}
    outputs = {}
    routes = (cfg.COMMS_BACKEND_GAMECUBE, cfg.COMMS_BACKEND_XINPUT,
              cfg.COMMS_BACKEND_DINPUT, cfg.COMMS_BACKEND_NINTENDO_SWITCH)
    for index, name in enumerate(PROFILES):
        native = (FIXTURES / (name+".gnp5")).read_bytes()
        wrapper = cfg.UltimateProfile.FromString((FIXTURES / (name+".pb")).read_bytes())
        if wrapper.schema_version != 5 or wrapper.native_payload != native:
            raise ValueError(f"{name} has a different wrapper and native body")
        title = "ABI3 "+name.title()
        package = pkg.PackageBody(version=1, name=title, display_rank=index+1, native_body=native)
        package.row.name = title
        package.row.layout_plate = cfg.LAYOUT_PLATE_PLATFORM_FIGHTER
        package.row.applicable_backends.extend(routes)
        row = cfg.GameModeConfig(mode_id=cfg.MODE_ULTIMATE, ultimate_profile_engine=1,
                                 managed_format=1, layout_plate=package.row.layout_plate, name=title)
        row.applicable_backends.extend(routes)
        digest = hashlib.sha256(preprocessing_bytes(row, cfg)).digest()
        if native[28:60] != digest:
            raise ValueError(f"{name} requires a different static Config context")
        rows[name] = dict(name=title, mode="MODE_ULTIMATE", ultimate_profile_engine=1,
                          layout_plate="LAYOUT_PLATE_PLATFORM_FIGHTER", managed_format=1,
                          owned_profile_id="assigned by CREATE", button_remapping=[], socd_pairs=[],
                          activation_binding=[], menu_button_icon=[], rgb_config=0,
                          applicable_backends=[cfg.CommunicationBackendId.Name(r) for r in routes],
                          preprocessing_sha256=digest.hex())
        path = destination / (name+".package.pb")
        path.write_bytes(encode(package))
        outputs[name] = path
    (destination/"expected-rows.json").write_text(json.dumps(rows, indent=2)+"\n")
    return outputs


def identity(path):
    data = path.read_bytes()
    return dict(path=path.relative_to(ROOT).as_posix(), bytes=len(data),
                sha256=hashlib.sha256(data).hexdigest())


def seal(args, packages):
    commit = subprocess.check_output(["git", "rev-parse", "--verify", args.commit+"^{commit}"],
                                     text=True, cwd=ROOT).strip()
    tree = subprocess.check_output(["git", "rev-parse", commit+"^{tree}"], text=True, cwd=ROOT).strip()
    firmware = args.uf2.read_bytes()
    packet = dict(packet_id="GLYPH-ABI3-WUP028-01", target="glyph_mk6", candidate_commit=commit,
                  candidate_tree=tree, uf2=dict(bytes=len(firmware), sha256=hashlib.sha256(firmware).hexdigest()),
                  receiver="Nintendo WUP-028", state="PHYSICAL_PENDING", real_hardware_operations=0,
                  schema=5, native_encoding=3, engine_abi=3, required_package_capability="0x800",
                  expected_config=identity(PACKET/"expected-rows.json"),
                  receiver_trace=identity(args.receiver.resolve()), profiles={})
    for name in PROFILES:
        packet["profiles"][name] = {
            field: identity(path) for field, path in (
                ("source", FIXTURES/(name+".json")), ("body", FIXTURES/(name+".gnp5")),
                ("wrapper", FIXTURES/(name+".pb")), ("semantic_trace", FIXTURES/(name+".trace.json")),
                ("managed_package", packages[name]))}
    raw = json.dumps(packet, indent=2)+"\n"
    (PACKET/"manifest.json").write_text(raw)
    print(hashlib.sha256(raw.encode()).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit")
    parser.add_argument("--uf2", type=Path)
    parser.add_argument("--receiver", type=Path, help="retained production receiver trace JSON")
    args = parser.parse_args()
    if any((args.commit,args.uf2,args.receiver)) and not all((args.commit,args.uf2,args.receiver)):
        parser.error("sealing requires --commit, --uf2 and --receiver together")
    with tempfile.TemporaryDirectory() as generated:
        schema = ROOT/"schema/haybox"
        subprocess.run([sys.executable, "-m", "grpc_tools.protoc", "-I"+str(schema),
                        "--python_out="+generated, schema/"config.proto", schema/"package.proto"], check=True)
        sys.path[:0] = [generated, str(ROOT/"tools")]
        import config_pb2 as cfg
        import package_pb2 as pkg
        PACKET.mkdir(exist_ok=True, parents=True)
        packages = generate(cfg, pkg, PACKET)
        if args.commit:
            seal(args, packages)


if __name__ == "__main__":
    main()
