---

description: "Task list for Todo Application CLI feature implementation"
---

# Tasks: Todo Application CLI

**Input**: Design documents from `/specs/001-todo-app-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md

**Tests**: Tests will be implemented as per constitution requirements (TDD approach)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 Initialize Python 3.13+ project with UV package manager
- [x] T003 [P] Configure linting (flake8) and formatting (black) tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task model in src/models/task.py with id, title, description, completed attributes
- [x] T005 Create TaskManager service in src/services/task_manager.py with foundational CRUD methods
- [x] T006 [P] Add validation logic to Task model (title required, ID unique, etc.)
- [x] T007 Create basic CLI interface in src/cli/main.py with menu structure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: User can add tasks to their todo list with a title and optional description

**Independent Test**: User can successfully add a task with a title and optional description via the command line, and the system assigns a unique ID to the task and marks it as incomplete by default.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T008 [P] [US1] Create unit test for Task model validation in tests/unit/models/test_task.py
- [x] T009 [P] [US1] Create unit test for TaskManager.create_task method in tests/unit/services/test_task_manager.py
- [x] T010 [P] [US1] Create integration test for add task CLI flow in tests/integration/cli/test_add_task.py

### Implementation for User Story 1

- [x] T011 [US1] Implement Task creation with auto-generated ID in src/models/task.py
- [x] T012 [US1] Implement create_task method in TaskManager service in src/services/task_manager.py
- [x] T013 [US1] Add CLI command to handle adding tasks in src/cli/main.py
- [x] T014 [US1] Add validation to ensure title is required in src/models/task.py
- [x] T015 [US1] Ensure new tasks are marked as incomplete by default in src/models/task.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P2)

**Goal**: User can view all tasks in their todo list with ID, title, and completion status

**Independent Test**: User can view a formatted list of all tasks with their ID, title, and completion status, or an appropriate message if no tasks exist.

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T016 [P] [US2] Create unit test for TaskManager.list_tasks method in tests/unit/services/test_task_manager.py
- [x] T017 [P] [US2] Create integration test for view tasks CLI flow in tests/integration/cli/test_view_tasks.py

### Implementation for User Story 2

- [x] T018 [US2] Implement list_tasks method in TaskManager service in src/services/task_manager.py
- [x] T019 [US2] Add CLI command to display all tasks with ID, title, and completion status in src/cli/main.py
- [x] T020 [US2] Implement logic to show appropriate message when no tasks exist in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P3)

**Goal**: User can toggle a task's completion status by providing its ID

**Independent Test**: User can toggle a task's completion status by providing its ID, resulting in an immediate update to the task's status.

### Tests for User Story 3 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T021 [P] [US3] Create unit test for TaskManager.toggle_completion method in tests/unit/services/test_task_manager.py
- [x] T022 [P] [US3] Create integration test for toggle completion CLI flow in tests/integration/cli/test_toggle_completion.py

### Implementation for User Story 3

- [x] T023 [US3] Implement toggle_completion method in TaskManager service in src/services/task_manager.py
- [x] T024 [US3] Add CLI command to toggle task completion status in src/cli/main.py
- [x] T025 [US3] Add validation to ensure the task exists before toggling in src/services/task_manager.py

**Checkpoint**: All user stories 1, 2, and 3 should now be independently functional

---

## Phase 6: User Story 4 - Update Task (Priority: P4)

**Goal**: User can update an existing task's title and/or description by providing the task ID

**Independent Test**: User can update a task's title and/or description by providing the task ID and new values.

### Tests for User Story 4 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T026 [P] [US4] Create unit test for TaskManager.update_task method in tests/unit/services/test_task_manager.py
- [x] T027 [P] [US4] Create integration test for update task CLI flow in tests/integration/cli/test_update_task.py

### Implementation for User Story 4

- [x] T028 [US4] Implement update_task method in TaskManager service in src/services/task_manager.py
- [x] T029 [US4] Add CLI command to update task information in src/cli/main.py
- [x] T030 [US4] Add validation to ensure the task exists before updating in src/services/task_manager.py

**Checkpoint**: All user stories 1, 2, 3, and 4 should now be independently functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P5)

**Goal**: User can delete a task by providing its ID

**Independent Test**: User can delete a task by providing its ID, resulting in its removal from the system.

### Tests for User Story 5 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T031 [P] [US5] Create unit test for TaskManager.delete_task method in tests/unit/services/test_task_manager.py
- [x] T032 [P] [US5] Create integration test for delete task CLI flow in tests/integration/cli/test_delete_task.py

### Implementation for User Story 5

- [x] T033 [US5] Implement delete_task method in TaskManager service in src/services/task_manager.py
- [x] T034 [US5] Add CLI command to delete tasks in src/cli/main.py
- [x] T035 [US5] Add validation to ensure the task exists before deletion in src/services/task_manager.py

**Checkpoint**: All user stories 1-5 should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T036 [P] Documentation updates in README.md
- [x] T037 Error handling and validation across all methods in all modules
- [ ] T038 [P] Additional unit tests for edge cases in tests/unit/
- [ ] T039 Performance optimization of operations
- [ ] T040 Run quickstart.md validation to ensure setup instructions work

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Models before services
- Services before endpoints/cli
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Create unit test for Task model validation in tests/unit/models/test_task.py"
Task: "Create unit test for TaskManager.create_task method in tests/unit/services/test_task_manager.py"
Task: "Create integration test for add task CLI flow in tests/integration/cli/test_add_task.py"

# Launch all implementation tasks for User Story 1 together:
Task: "Implement Task creation with auto-generated ID in src/models/task.py"
Task: "Implement create_task method in TaskManager service in src/services/task_manager.py"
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
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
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