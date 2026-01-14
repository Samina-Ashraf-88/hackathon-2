# Tasks: Phase I: In-Memory Python Console Todo Application

## Phase 1: Setup

- [X] T001 Create project directory structure per implementation plan
- [X] T002 Initialize pyproject.toml for UV package management
- [X] T003 Create src directory structure (models/, services/, cli/)
- [X] T004 Create tests directory structure (unit/, integration/)

## Phase 2: Foundational

- [X] T005 [P] Create Task data model in src/models/task.py with id, title, description, completed fields
- [X] T006 [P] Create TaskList collection class in src/models/task.py with in-memory storage
- [X] T007 Create TodoService in src/services/todo_service.py with basic CRUD operations
- [X] T008 Create basic CLI structure in src/cli/main.py with menu display
- [X] T009 Create unit test structure for models in tests/unit/test_task.py

## Phase 3: User Story 1 - Add New Tasks (Priority: P1)

- [X] T010 [US1] Implement Task class with validation for required title field
- [X] T011 [US1] Implement TaskList.add_task method with unique ID assignment
- [X] T012 [US1] Implement add_task functionality in TodoService
- [X] T013 [US1] Create CLI handler for adding tasks in src/cli/main.py
- [X] T014 [US1] Add input validation for required title field in CLI
- [X] T015 [US1] Implement success confirmation message with assigned ID
- [X] T016 [US1] Handle optional description field in task creation
- [X] T017 [US1] Write unit tests for add_task functionality in tests/unit/test_task.py
- [X] T018 [US1] Write unit tests for TodoService add_task in tests/unit/test_todo_service.py

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

- [X] T019 [US2] Implement TaskList.get_all_tasks method to return all tasks
- [X] T020 [US2] Implement get_all_tasks functionality in TodoService
- [X] T021 [US2] Create CLI handler for viewing all tasks in src/cli/main.py
- [X] T022 [US2] Implement formatted display with ID, title, description, and completion status (✔/✗)
- [X] T023 [US2] Handle case when no tasks exist with appropriate message
- [X] T024 [US2] Write unit tests for get_all_tasks functionality in tests/unit/test_todo_service.py

## Phase 5: User Story 5 - Mark Tasks Complete/Incomplete (Priority: P1)

- [X] T025 [US5] Implement TaskList.toggle_task_status method
- [X] T026 [US5] Implement toggle_task_status functionality in TodoService
- [X] T027 [US5] Create CLI handler for toggling task status in src/cli/main.py
- [X] T028 [US5] Validate task existence before toggling status
- [X] T029 [US5] Write unit tests for toggle_task_status functionality in tests/unit/test_todo_service.py

## Phase 6: User Story 3 - Update Task Details (Priority: P2)

- [X] T030 [US3] Implement TaskList.update_task method with ID lookup
- [X] T031 [US3] Implement update_task functionality in TodoService
- [X] T032 [US3] Create CLI handler for updating task details in src/cli/main.py
- [X] T033 [US3] Validate task existence before updating
- [X] T034 [US3] Handle partial updates (title only, description only, or both)
- [X] T035 [US3] Write unit tests for update_task functionality in tests/unit/test_todo_service.py

## Phase 7: User Story 4 - Delete Tasks (Priority: P2)

- [X] T036 [US4] Implement TaskList.delete_task method with ID lookup
- [X] T037 [US4] Implement delete_task functionality in TodoService
- [X] T038 [US4] Create CLI handler for deleting tasks in src/cli/main.py
- [X] T039 [US4] Validate task existence before deletion
- [X] T040 [US4] Implement success confirmation for deletion
- [X] T041 [US4] Write unit tests for delete_task functionality in tests/unit/test_todo_service.py

## Phase 8: Polish & Cross-Cutting Concerns

- [X] T042 Implement comprehensive error handling and validation across all operations
- [X] T043 Add graceful error messages for invalid inputs and operations
- [X] T044 Create integration tests for CLI flow in tests/integration/test_cli_flow.py
- [X] T045 Create README.md with setup and usage instructions
- [X] T046 Create CLAUDE.md with instructions for Claude Code usage
- [X] T047 Implement input sanitization and validation for all user inputs
- [X] T048 Add memory usage consideration for large task lists (edge case handling)
- [X] T049 Create main application entry point in src/cli/main.py with loop
- [X] T050 Conduct end-to-end testing of all user stories

## Dependencies

- User Story 1 (Add Tasks) must be completed before other user stories can be fully tested
- User Story 2 (View Tasks) can be developed in parallel after foundational models exist
- User Story 5 (Toggle Status) depends on Task model and basic service layer
- User Stories 3 and 4 (Update/Delete) depend on Task model and service layer

## Parallel Execution Opportunities

- T005-T006: Model classes can be created in parallel
- T017-T018: Unit tests for User Story 1 can run in parallel
- T024: Unit tests for User Story 2 can run in parallel
- T029: Unit tests for User Story 5 can run in parallel
- T035: Unit tests for User Story 3 can run in parallel
- T041: Unit tests for User Story 4 can run in parallel

## Implementation Strategy

- MVP First: Implement User Story 1 (Add Tasks) to create a minimal working application
- Incremental Delivery: Add one user story at a time, ensuring each works independently
- Test-Driven Development: Write tests for each functionality before implementation
- Clean Architecture: Maintain separation of concerns between models, services, and CLI layers