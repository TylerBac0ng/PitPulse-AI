# PitPulse AI — Final Project Deliverables

CS 4800.02 · Fall 2026 | Documentation baseline `b7e0b4b926215fb27af804a07b79360b5a2c0d5d`

This index combines existing repository documents with the new final-deliverable supplements. All deliverables are committed in this repository; no application source or existing specification was changed. Mermaid diagrams render directly in GitHub Markdown.

| Required deliverable | Location | Status after adding this bundle |
|---|---|---|
| Project Charter (PM) | [Project Charter](Project_Charter.md) | Drafted; team assignments/approval to confirm |
| Functional / Requirements Spec (BA) | [SRS](Software_Requirements_Specification.docx) | Existing |
| Use Cases | [Use Case Specification](Use_Case_Specification.docx) | Existing |
| Activity Diagrams | [Use Case and Activity Diagrams](Use_Case_and_Activity_Diagrams.png) | Existing |
| Domain Object Model or ER diagram | [Domain Object Model](Domain_Object_Model.md) | Added; conceptual diagram aligned to normalized objects |
| Technical / Design Spec (DEV) | [Architecture Specification](Software_Architecture_Specification.docx) | Existing, supplemented by as-built diagrams |
| Context / Deployment Diagram | [Technical Design Diagrams §§1–2](Technical_Design_Diagrams.md#1-system-context) | Added context and actual local deployment |
| Architecture Layout | [Architecture Diagram](Software_Architecture_Diagram.png), [as-built layout](Technical_Design_Diagrams.md#3-architecture-layout) | Existing + supplement |
| Component Diagram | [FastAPI component diagram](Technical_Design_Diagrams.md#4-component-diagram--fastapi-application-service) | Added detailed service view |
| Class Hierarchy & Relationship Diagrams | [Technical Design §5](Technical_Design_Diagrams.md#5-class-hierarchy-and-relationships--normalized-data-and-strategy-models) | Added class and error hierarchies |
| Sequence Diagrams | [Technical Design §6](Technical_Design_Diagrams.md#6-sequence-diagrams) | Added four primary interactions |
| Test Case Spec (QA) | [Test Case Specification](Test_Case_Specification.md) | Added |
| Test Strategy / Approach | [QA §1](Test_Case_Specification.md#1-test-strategy--approach) | Added |
| Test Plan | [QA §2](Test_Case_Specification.md#2-test-plan) | Added |
| Traceability Matrix | [QA §5](Test_Case_Specification.md#5-requirement-to-test-traceability-matrix) | Added all 25 SRS requirements + export |
| Test Cases | [QA §§3–4](Test_Case_Specification.md#3-functional-test-cases) | Added 16 functional, 12 NFR and 10 error cases |
| Test Results Summary | [Results Summary](Test_Results_Summary.md), [automated run](qa/Automated_Test_Run.md), [manual record](qa/Manual_Test_Record.md) | Executed: 61/61 backend, 14/14 frontend, build OK, demo workflow and E01–E10 verified; historical-data, usability and Firefox/Edge items open |
| Project Source Code | [backend](../backend), [frontend](../frontend) | Existing |
| Build & Deployment Instructions | [README](../README.md), [Build & Deployment](Build_Deployment_Instructions.md) | Existing + supplement |
| Project Release Notes | [Release Notes](../RELEASE_NOTES.md) | Added for source version 0.2.0 |
| Demo recording script & walkthrough | [Demo Script](demo/Demo_Script.md) | Two-presenter, timed click-by-click narration for the recorded demo |
| Application screenshots | [screenshots/](screenshots) | Captured from the running app (Chrome, 1440 px plus layout widths) |

Existing supporting artifacts: [Business Plan](Business_Plan_PitPulse_AI.pptx), [Prototype v1](PitPulse_AI_Prototype_GUI_v1.html).

## Before final submission

1. Run existing tests and build from the installed repository: `python docs/qa/run_checks.py`. Inspect the generated report and logs; do not commit test-cache data or secrets.
2. Complete [manual test record](qa/Manual_Test_Record.md) and update [Test Results Summary](Test_Results_Summary.md) from actual evidence. Resolve defects or record exceptions. Full-source checks may require permitted archive access.
3. Confirm team role assignments and approval of charter. Record actual tested revision and release status. If desired, publish GitHub release notes only after verification; this bundle does not create a tag or release.
4. Add screenshots from the running application if the submission requires them. Keep the existing source code and prior project documents.

The bundle intentionally does not introduce extra product features, a database, or new testing dependencies. It documents the actual file-based cache instead of requiring PostgreSQL solely to match an older design.
