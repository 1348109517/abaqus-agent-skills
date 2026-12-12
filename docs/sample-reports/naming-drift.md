# Audit report: naming-drift

Input SHA-256: `c91509c7f47231722a8ee9bb39f76c337352a3975958bbe916ff208893a0aa21`

| Status | Count |
|---|---:|
| PASS | 7 |
| WARNING | 0 |
| REVIEW_REQUIRED | 1 |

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

### C-REF-001: REVIEW_REQUIRED

loads Gravity references undeclared region 'ExcavationFaceRenamed'.

- Location: `loads.Gravity.region`
- Related skill: `abaqus-dependency-preflight-validator`
- Next action: Reconcile the shared naming manifest before model edits or execution.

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

## Boundary

Static contract review only. No Abaqus solver execution or physical engineering validation was performed.
