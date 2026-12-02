# 5Rtool × D&D character creator

Decision: separate applications, coordinated rules identities, direct navigation. Character creator remains the primary player entry; 5Rtool remains the reference and DM toolkit. Do not combine repositories, duplicate character state, or embed the whole app in an iframe.

## Responsibilities
- Character creator: character state, creation, level progression, character sheet, cloud sharing, GM roster.
- 5Rtool: source browsing, searchable rule references, bestiary, encounters, loot, DM tools.
- Shared contract: edition + entity type + source + native canonical name; map to existing creator stable IDs, not display labels. Official rules and errata adjudicate differences. Existing canonical creator translation is a reusable input, not independent authority.
- Public deployment may only contain material authorized for redistribution. Private native archives and image assets remain outside public repositories and Pages. A link does not transfer character data or private rule content.

## Implemented
5Rtool homepage links to the existing creator in a separate tab. Private 2014/2024 preview homepages share the same navigation. No creator-side code changes. Reverse link and entity deep links need coordination with creator owner before release.

## Current rule reconciliation handoff
Creator main 42f56d5e2adcf13fd8f60f58e09a5181c58b1fc4: its two deployed PHB spell data files matched that commit byte for byte on 2026-12-02. 391/391 PHB spell identities matched to the native 2024 source, including explicit aliases; native mechanical fields preserved. No 2014 identity substitution. Seven school discrepancies (native values supported by official 2024 spell descriptions):
- aura-of-vitality: V -> A
- flaming-sphere: V -> C
- glibness: T -> E
- mass-cure-wounds: V -> A
- planar-binding: C -> A
- stoneskin: A -> T
- wind-wall: E -> V

Official descriptions: https://www.dndbeyond.com/sources/dnd/br-2024/spell-descriptions
Aura of Vitality also appears in the 2024 class list: https://www.dndbeyond.com/sources/dnd/br-2024/character-classes
Flaming Sphere's spell description is Conjuration; printed/list metadata may conflict. Preserve explicit source provenance and do not silently resolve unrelated fields. The creator owner must review current HEAD and canonical producer, then propagate and verify filters and calculations. 5Rtool retains native schools; 384 matching translation overlays remain candidates, 7 pending. Full body semantics remain unverified. The private detailed identity map is excluded from publishing.

## Next
Coordinate reverse link and version-aware entity deep links, validate 2014 and DLC identities, continue localization and rights-reviewed local-data loading. No claim of complete shared runtime.
