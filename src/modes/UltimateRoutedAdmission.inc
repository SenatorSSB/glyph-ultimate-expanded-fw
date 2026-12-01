// Included by the native codec so standalone host builds exercise target admission.
#if defined(__arm__) && defined(__GNUC__) && !defined(__clang__)
// Admission runs on publication. Keep the bounded token checks compact on Mk6.
#pragma GCC push_options
#pragma GCC optimize ("Os")
#endif
namespace {
constexpr uint8_t kMenuInput = 49;
struct RoutedInputs {
    uint64_t claimed = 0, remapped = 0, menu_remapped = 0;
    uint16_t digital = 0;
    uint8_t cardinals = 0;
};

uint64_t InputBit(unsigned id) { return uint64_t{1} << (id - 1); }

bool CollectAction(uint8_t action, RoutedInputs &inputs) {
    if (action > 20) return false;
    if (action >= 13) inputs.cardinals |= 1u << (action - 13);
    else if (action) inputs.digital |= 1u << (action - 1);
    return true;
}

// Read pointers/counts only after the common native structural pass. A null
// context checks body-only facts. Admission against a row additionally proves
// the actual first-match remap provenance, including many-to-one aliases.
bool RoutedGroups(const PreparedView &v, const GameModeConfig *row, RoutedInputs &inputs) {
    const uint8_t *route = v.body + v.mask_offset + 8;
    if (v.body_length < v.mask_offset + 16) return false;
    const unsigned prefix = route[4], groups = route[5], overrides = route[6];
    if (prefix > 16 || prefix > v.early_condition_count || groups > 32 ||
        overrides > 64 || route[7] || v.body_length != v.mask_offset + 16 + groups*3 + overrides*2)
        return false;
    const uint8_t *group = route + 8;
    const uint8_t *override = group + 3*groups;
    unsigned used = 0, previous = 0;
    for (unsigned i = 0; i < groups; ++i, group += 3) {
        const unsigned id = group[0], count = group[2];
        if (id <= previous || id > 60 || id == kMenuInput || count > 8 ||
            count + used > overrides || !CollectAction(group[1], inputs)) return false;
        previous = id;
        inputs.claimed |= InputBit(id);
        for (unsigned j = 0; j < count; ++j, override += 2) {
            if (override[0] >= prefix || !CollectAction(override[1], inputs)) return false;
        }
        used += count;
    }
    if (used != overrides) return false;
    for (unsigned axis = 0; axis < 4; ++axis) {
        if (route[axis] > 5 || (route[axis] >= 4 && ((inputs.cardinals >> (axis*2)) & 3) != 3))
            return false;
    }
    if (row) {
        if (row->socd_pairs_count) return false;
        for (unsigned id = 1; id <= 60; ++id) {
            if (id != kMenuInput && !(inputs.claimed & InputBit(id))) continue;
            unsigned target = id;
            for (unsigned j = 0; j < row->button_remapping_count; ++j) {
                if (unsigned(row->button_remapping[j].physical_button) == id) {
                    target = row->button_remapping[j].activates;
                    break;
                }
            }
            if (target) {
                if (id == kMenuInput) inputs.menu_remapped = InputBit(target);
                else inputs.remapped |= InputBit(target);
            }
        }
    }
    return true;
}

struct RoleBits {
    uint32_t words[3] = {};
    bool Has(unsigned id) const { return words[id/32] & (uint32_t{1} << (id%32)); }
    void Add(unsigned id) { words[id/32] |= uint32_t{1} << (id%32); }
};

bool ClaimedToken(uint16_t token, const RoutedInputs &inputs, const RoleBits &roles) {
    if (!token || token == kTrue) return false;
    const unsigned id = token & 0xfff;
    switch (token >> 12) {
        case 0: return inputs.claimed & InputBit(id);
        case 1: case 2: return inputs.remapped & InputBit(id);
        case 3: return roles.Has(id-1);
        case 4: return true; // no history-readable authoring vocabulary
        case 5: return inputs.digital & (1u << (id-1));
        default: return true;
    }
}

bool RoutedConsumers(const PreparedView &v, const RoutedInputs &inputs) {
    const uint8_t prefix = v.body[v.mask_offset+12];
    RoleBits claimed_roles;
    unsigned routing_tokens = 0;
    for (unsigned i = 0; i < v.condition_count; ++i) {
        const uint8_t *p = v.body + v.condition_token_offsets[i];
        const unsigned n = v.all_counts[i] + v.any_counts[i] + v.none_counts[i];
        if (i < prefix) routing_tokens += n;
        for (unsigned j = 0; j < n; ++j) {
            const uint16_t t = Read16(p + 2*j);
            if (!t || t == kTrue) continue;
            const unsigned kind = t >> 12, id = t & 0xfff;
            if (kind == 4) return false;
            if (i < prefix && ((kind != 0 && kind != 1 && kind != 3) ||
                (kind == 0 && id == kMenuInput) ||
                (kind == 1 && (inputs.menu_remapped & InputBit(id))))) return false;
            if (ClaimedToken(t, inputs, claimed_roles)) claimed_roles.Add(i);
        }
    }
    if (routing_tokens > 64 || v.ls_source != 1 || v.rs_source != 2 || v.source_count != 2)
        return false;
    // Source IDs now name the two clean sticks. Their legacy token slots
    // must be empty, so an effect cannot supply a second raw cardinal path.
    for (unsigned i = 0; i < 2; ++i)
        if (!Zero(v.body + v.source_offset + 9*i + 1, 8)) return false;
    auto unsafe = [&](const uint8_t *field) {
        return ClaimedToken(Read16(field), inputs, claimed_roles);
    };
    for (unsigned i = 0; i < 4; ++i) if (unsafe(v.body + 20 + 2*i)) return false;
    for (unsigned i = 0; i < v.rule_count; ++i)
        if (unsafe(v.body + v.rule_offset + 4*i + 2)) return false;
    for (unsigned i = 0; i < v.binding_count; ++i)
        if (unsafe(v.body + v.binding_offset + 6*i)) return false;
    const uint8_t *mask = v.body + v.mask_offset;
    if (unsafe(mask) || ((Read16(mask+2) | Read16(mask+4)) & inputs.digital)) return false;
    for (unsigned i = 0; i < v.effect_count; ++i) {
        const uint8_t *e = v.body + v.effect_offset + 32*i;
        if (unsafe(e+2) || unsafe(e+4)) return false;
        if (e[0] == 3 || e[0] == 4) continue;
        if (e[6] != (e[0] == 2 ? 2 : 1) || (e[0] == 5 && e[7] != 3)) return false;
    }
    return true;
}
__attribute__((noinline)) bool RoutedAdmission(const PreparedView &v, const GameModeConfig *row) {
    RoutedInputs inputs;
    return RoutedGroups(v, row, inputs) && RoutedConsumers(v, inputs);
}
} // namespace
#if defined(__arm__) && defined(__GNUC__) && !defined(__clang__)
#pragma GCC pop_options
#endif
