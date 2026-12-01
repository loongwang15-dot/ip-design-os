# Lovart Custom Skill Instructions — SEH / Knowledge Hub baseline

## Fidelity Rule
Use `01_Skill完整定义.md` as the sole behavioral source. Do not summarize, omit, reinterpret, or replace any rule.

## Platform Adaptation
Only adapt syntax/input framing required by Lovart Custom Skills.
Preserve trigger, anti-trigger, boundary, input, dependencies, workflow, state/lock, QA, retry, user decisions, stop conditions, outputs, asset/resource interfaces, versioning and observability.

If Lovart cannot express a required behavior:
**UNSUPPORTED / PLATFORM GAP**
and stop deployment verification for that capability.

Do not add business logic that is absent from the canonical source.

## Deployment Gate
This candidate is not VERIFIED until Runtime Test Suite and Deployment Verification PASS.
