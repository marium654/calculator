# Tasks: Calculator Expression Evaluator

**Input**: Design documents from `specs/001-calculate-expression/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: Tests are MANDATORY as per the constitution, and must be written before implementation.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create a `pyproject.toml` file to define the project and its dependencies.
- [x] T002 [P] Create the source directory `src/calculator`.
- [x] T003 [P] Create the test directory `tests`.
- [x] T004 Install `pytest` and add it to the `dev-dependencies` in `pyproject.toml`.

---

## Phase 2: Foundational (Blocking Prerequisites)

No foundational tasks are required for this simple library. User story implementation can begin immediately after setup.

---

## Phase 3: User Story 1 - Evaluate Basic Arithmetic (Priority: P1) 🎯 MVP

**Goal**: Implement the core functionality of the calculator to evaluate simple arithmetic expressions.

**Independent Test**: The `evaluate_expression` function can be tested by providing a string and verifying the output.

### Tests for User Story 1 (MANDATORY - as per constitution) ⚠️

> **NOTE: As per the constitution, write these tests FIRST, ensure they FAIL before implementation**

- [x] T005 [P] [US1] Create `tests/test_calculator.py` with a failing test for a simple addition expression.
- [x] T006 [P] [US1] Add a failing test for a subtraction expression to `tests/test_calculator.py`.
- [x] T007 [P] [US1] Add a failing test for a multiplication expression to `tests/test_calculator.py`.
- [x] T008 [P] [US1] Add a failing test for a division expression to `tests/test_calculator.py`.
- [x] T009 [P] [US1] Add a failing test for an expression with mixed operations to `tests/test_calculator.py`.
- [x] T010 [P] [US1] Add a failing test for an expression with whitespace to `tests/test_calculator.py`.
- [x] T011 [P] [US1] Add a failing test for division by zero to `tests/test_calculator.py`.
- [x] T012 [P] [US1] Add a failing test for an invalid expression to `tests/test_calculator.py`.

### Implementation for User Story 1

- [x] T013 [US1] Create `src/calculator/__init__.py`.
- [x] T014 [US1] Implement the `evaluate_expression` function in `src/calculator/__init__.py` to pass the addition test (T005).
- [x] T015 [US1] Enhance `evaluate_expression` to pass the subtraction test (T006).
- [x] T016 [US1] Enhance `evaluate_expression` to pass the multiplication test (T007).
- [x] T017 [US1] Enhance `evaluate_expression` to pass the division test (T008).
- [x] T018 [US1] Enhance `evaluate_expression` to correctly handle order of operations and pass the mixed operations test (T009).
- [x] T019 [US1] Enhance `evaluate_expression` to handle whitespace and pass the test (T010).
- [x] T020 [US1] Enhance `evaluate_expression` to raise a `ValueError` for division by zero and pass the test (T011).
- [x] T021 [US1] Enhance `evaluate_expression` to raise a `ValueError` for invalid expressions and pass the test (T012).

**Checkpoint**: At this point, User Story 1 should be fully functional and all tests in `tests/test_calculator.py` should pass.

---

## Phase 5: User Story 2 - Web UI (Priority: P2)

**Goal**: Provide a simple web interface for the calculator.

**Independent Test**: The web UI can be tested by opening the web page, entering an expression, and verifying the result.

### Implementation for User Story 2

- [x] T024 [P] [US2] Add `flask` to `pyproject.toml`.
- [x] T025 [P] [US2] Create `templates/index.html` with a form for the calculator.
- [x] T026 [US2] Create `main.py` with a Flask app to handle requests and render the template.
- [x] T027 [P] [US2] Update `README.md` with instructions to run the web UI.

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T022 [P] Add comprehensive docstrings to the `evaluate_expression` function in `src/calculator/__init__.py`.
- [x] T023 [P] Create a `README.md` at the project root with instructions on how to install and use the calculator library.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Must be completed before any other phase.
- **User Story 1 (Phase 3)**: Depends on Setup completion.
- **Polish (Phase 4)**: Depends on User Story 1 completion.

### Within Each User Story

- Tests (T005-T012) MUST be written and FAIL before implementation tasks (T013-T021).
- Implementation tasks should be completed in order to incrementally pass the tests.

### Parallel Opportunities

- Setup tasks T002 and T003 can be run in parallel.
- All test creation tasks (T005-T012) can be done in parallel before implementation begins.
- Polish tasks T022 and T023 can be done in parallel.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 3: User Story 1
3. **STOP and VALIDATE**: Ensure all tests for User Story 1 pass.
4. Complete Phase 4: Polish
5. The library is now ready for its first release.
