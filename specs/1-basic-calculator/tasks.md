# Tasks: Basic Calculator

**Input**: Design documents from `/specs/1-basic-calculator/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification and constitution mandate a TDD approach, so test tasks are included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `calculator_cli/` at repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure verification.

- [ ] T001 Initialize Python project using `uv init` in `calculator_cli/`
- [ ] T002 Install `pytest` using `uv pip install pytest` in `calculator_cli/`
- [ ] T003 Configure linting and formatting tools (if not already configured)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented. This includes defining the data model and core arithmetic functions.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Tests for Foundational Components

- [ ] T004 [P] Write unit tests for basic arithmetic operations (add, subtract, multiply, divide) in `calculator_cli/test_calculator.py`
- [ ] T005 [P] Write unit test for division by zero error handling in `calculator_cli/test_calculator.py`
- [ ] T006 [P] Write unit tests for handling 12 significant digits and exceeding limits in `calculator_cli/test_calculator.py`

### Implementation for Foundational Components

- [ ] T007 Define `Calculation` data structure using `dataclasses` in `calculator_cli/calculator.py`
- [ ] T008 Implement basic arithmetic functions (add, subtract, multiply, divide) in `calculator_cli/calculator.py`
- [ ] T009 Implement division by zero error handling within arithmetic functions in `calculator_cli/calculator.py`
- [ ] T010 Implement logic for handling 12 significant digits and scientific notation/error for exceeding limits in `calculator_cli/calculator.py`

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - Basic Arithmetic Operations (Priority: P1) 🎯 MVP

**Goal**: Implement the core calculator logic to perform basic arithmetic operations, handle display, and clear functionality as per the `spec.md`.

**Independent Test**: The calculator can be tested by inputting two numbers and an operator and verifying the result. This includes testing error cases (division by zero, digit limits) and the clear functionality.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T011 [US1] Write integration tests for basic arithmetic operations (addition, subtraction, multiplication, division) using the calculator's main interface in `calculator_cli/test_calculator.py`
- [ ] T012 [US1] Write integration test for division by zero scenario via the calculator's main interface in `calculator_cli/test_calculator.py`
- [ ] T013 [US1] Write integration test for clearing the display using the 'C' button functionality in `calculator_cli/test_calculator.py`
- [ ] T014 [US1] Write integration tests for sequential operations (e.g., `5 + 3 * 2 = 16`) in `calculator_cli/test_calculator.py`
- [ ] T015 [US1] Write integration tests for handling non-numeric keyboard input in `calculator_cli/test_calculator.py`

### Implementation for User Story 1

- [ ] T016 [US1] Implement the main calculator loop and input parsing in `calculator_cli/calculator.py`
- [ ] T017 [US1] Implement the logic to process operations sequentially (no PEMDAS) in `calculator_cli/calculator.py`
- [ ] T018 [US1] Integrate arithmetic functions and error handling into the main calculator logic in `calculator_cli/calculator.py`
- [ ] T019 [US1] Implement the "Clear" (C) button functionality to reset the calculator state in `calculator_cli/calculator.py`
- [ ] T020 [US1] Implement result display logic, including 'Error' messages and scientific notation, in `calculator_cli/calculator.py`
- [ ] T021 [US1] Implement logic to ignore non-numeric keyboard input (other than allowed operators) in `calculator_cli/calculator.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently.

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories.

- [ ] T022 Code cleanup and refactoring in `calculator_cli/calculator.py` and `calculator_cli/test_calculator.py`
- [ ] T023 Ensure 80% test coverage for `calculator_cli/calculator.py`
- [ ] T024 Run `quickstart.md` validation to ensure instructions are accurate

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Foundational components (data structures, core functions) before main calculator logic.
- Core implementation before integration.
- Story complete before moving to next priority.

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel.
- All Foundational test tasks (T004, T005, T006) can run in parallel.
- All Foundational implementation tasks (T007, T008, T009, T010) can run in parallel, but implementation tasks depend on their respective test tasks.
- Within User Story 1, test tasks (T011-T015) can run in parallel.
- Implementation tasks (T016-T021) can be parallelized if they operate on distinct parts of the code and have no direct dependencies on each other, but generally, they will be sequential for a single `calculator.py` file.

---

## Parallel Example: Foundational Phase

```bash
# Launch all tests for Foundational components together:
- [ ] T004 [P] Write unit tests for basic arithmetic operations (add, subtract, multiply, divide) in `calculator_cli/test_calculator.py`
- [ ] T005 [P] Write unit test for division by zero error handling in `calculator_cli/test_calculator.py`
- [ ] T006 [P] Write unit tests for handling 12 significant digits and exceeding limits in `calculator_cli/test_calculator.py`

# Once tests are written and failing, implement foundational components:
- [ ] T007 Define `Calculation` data structure using `dataclasses` in `calculator_cli/calculator.py`
- [ ] T008 Implement basic arithmetic functions (add, subtract, multiply, divide) in `calculator_cli/calculator.py`
- [ ] T009 Implement division by zero error handling within arithmetic functions in `calculator_cli/calculator.py`
- [ ] T010 Implement logic for handling 12 significant digits and scientific notation/error for exceeding limits in `calculator_cli/calculator.py`
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
