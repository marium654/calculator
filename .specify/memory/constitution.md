<!--
Sync Impact Report:
- Version change: none -> 1.0.0
- Modified principles:
  - New: I. Simplicity
  - New: II. Correctness and Reliability
  - New: III. Test-First Development
- Added sections: none
- Removed sections:
  - [PRINCIPLE_4_NAME]
  - [PRINCIPLE_5_NAME]
  - [PRINCIPLE_6_NAME]
  - [SECTION_2_NAME]
  - [SECTION_3_NAME]
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
- Follow-up TODOs: none
-->
# Simple Calculator Constitution

## Core Principles

### I. Simplicity
The calculator must only perform basic arithmetic operations: addition, subtraction, multiplication, and division. No other functionality (e.g., scientific calculations, history) is permitted. Rationale: Restricts scope, ensuring the codebase remains small, focused, and maintainable. This adheres to the "You Ain't Gonna Need It" (YAGNI) principle.

### II. Correctness and Reliability
All calculations must be accurate and reliable. Edge cases, particularly division by zero, must be handled gracefully by returning a clear error message to the user. Rationale: The fundamental purpose of a calculator is to provide correct results. Unhandled errors degrade trust and utility.

### III. Test-First Development
Every functional component of the calculator must be developed using a strict Test-First Development (TFD) approach. Tests must be written before the implementation, fail first, and then pass. Rationale: Enforces correctness, prevents regressions, and ensures that the design is inherently testable.

## Governance
All code reviews must verify compliance with these principles. Any deviation requires an amendment to this constitution.

**Version**: 1.0.0 | **Ratified**: 2025-12-02 | **Last Amended**: 2025-12-02