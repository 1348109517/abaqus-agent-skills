# Audit report: complete

Input SHA-256: `3fdb844294790b6f4238bc5df3756cb611be5934297741d873d1f02e657463c0`

| Status | Count |
|---|---:|
| PASS | 10 |
| WARNING | 0 |
| REVIEW_REQUIRED | 0 |

## Findings

### C-CONTRACT-001: PASS

Required contract fields have the expected JSON types.

- Location: `contract`
- Related skill: `abaqus-parametric-project-starter`
- Next action: Preserve the contract shape while extending the demo.

### C-UNITS-001: PASS

Length and force units are declared.

- Location: `units`
- Related skill: `abaqus-parametric-project-starter`
- Next action: Preserve the unit declaration through later script stages.

### C-NAME-001: PASS

Declared names are non-empty and unique within their namespaces.

- Location: `names`
- Related skill: `abaqus-shared-naming-manifest-builder`
- Next action: Preserve these names across all generated artifacts.

### C-REF-001: PASS

Declared consumer references resolve.

- Location: `references`
- Related skill: `abaqus-dependency-preflight-validator`
- Next action: Preserve these identifiers through later script stages.

### C-STEP-001: PASS

Step orders are unique nonnegative integers.

- Location: `steps`
- Related skill: `abaqus-step`
- Next action: Preserve this order when generating analysis steps.

### C-MESH-001: PASS

Every declared part has one mesh intent with an element family.

- Location: `mesh_intents`
- Related skill: `abaqus-mesh`
- Next action: Preserve the mesh intent through mesh generation and review.

### C-OUTPUT-001: PASS

Every required review output is declared.

- Location: `review_intent.requires_outputs`
- Related skill: `abaqus-output`
- Next action: Preserve output coverage through result extraction and review.

### C-EVIDENCE-001: PASS

The declared claim respects the evidence gates.

- Location: `evidence`
- Related skill: `abaqus-output`
- Next action: Continue to keep static, solver, physical, and claim stages separate.

### C-STAGE-001: PASS

Construction activation and deactivation events are valid and non-conflicting.

- Location: `construction_events`
- Related skill: `abaqus-staged-construction-auditor`
- Next action: Preserve the reviewed event sequence through model generation.

### C-MAPLOAD-001: PASS

Mapped-load provenance, references, digest, and face counts are consistent.

- Location: `mapped_loads`
- Related skill: `abaqus-mapped-load-provenance-auditor`
- Next action: Preserve the source digest and mapping counts through load generation and review.

## Boundary

Static contract review only. No Abaqus solver execution or physical engineering validation was performed.
