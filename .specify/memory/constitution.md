<!--
Sync Impact Report:
- Version change: 0.0.0 → 1.0.0
- List of modified principles: 5 principles added
- Added sections: Technical Stack, Quality Requirements
- Removed sections: None
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
- Follow-up TODOs: None
-->
# calc Constitution

## Core Principles

### I. Write tests first (TDD approach)
TDD is mandatory: Tests are written, get user approval, and are confirmed to fail before implementation begins. The Red-Green-Refactor cycle is strictly enforced.

### II. Use Python 3.12+ with type hints everywhere
All new code must be written in Python 3.12 or a later version. Type hints are required for all function signatures and variable declarations to ensure code clarity and maintainability.

### III. Keep code clean and easy to read
Code should be self-documenting where possible. Follow consistent style guidelines and prioritize readability to facilitate collaboration and future maintenance.

### IV. Document important decisions with ADRs
Architecturally significant decisions must be documented in Architecture Decision Records (ADRs) to capture the context, trade-offs, and rationale behind them.

### V. Follow essential Object-Oriented Programming principles
Adhere to fundamental Object-Oriented Programming principles, including SOLID, Don't Repeat Yourself (DRY), and Keep It Simple, Stupid (KISS).

## Technical Stack

- **Language and Package Manager**: Python 3.12+ with UV.
- **Testing Framework**: `pytest` is the standard for all automated tests.
- **Version Control**: All project files must be tracked in `git`.

## Quality Requirements

- **Test Execution**: All tests must pass before any code is merged.
- **Code Coverage**: Maintain a minimum of 80% test coverage.
- **Data Structures**: Use `dataclasses` for creating data-holding objects.

## Governance

This Constitution is the authoritative source for all development practices. All pull requests and code reviews must verify compliance with these principles. Any proposed amendments require documentation, team approval, and a clear migration plan.

**Version**: 1.0.0 | **Ratified**: 2025-11-15 | **Last Amended**: 2025-11-15