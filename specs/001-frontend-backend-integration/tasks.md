# Tasks: Frontend-Backend Integration

**Input**: Design documents from `/specs/001-frontend-backend-integration/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are not explicitly requested in the feature specification, so test tasks are not included. Focus is on integration and manual verification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/` for FastAPI, `frontend/` for Next.js
- Backend paths: `backend/[file].py`
- Frontend paths: `frontend/lib/`, `frontend/app/`, `frontend/types/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and environment configuration

- [X] T001 Verify backend environment variables in backend/.env (DATABASE_URL, BETTER_AUTH_SECRET, SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES)
- [X] T002 Verify frontend environment variables in frontend/.env.local (NEXT_PUBLIC_API_BASE_URL=http://localhost:8000, BETTER_AUTH_URL, BETTER_AUTH_SECRET)
- [X] T003 [P] Verify backend dependencies installed (pip install -r backend/requirements.txt)
- [X] T004 [P] Verify frontend dependencies installed (npm install in frontend/)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Verify backend server starts successfully on http://localhost:8000 (uvicorn main:app --reload)
- [X] T006 Verify frontend server starts successfully on http://localhost:3000 (npm run dev)
- [X] T007 Verify CORS configuration allows localhost:3000 in backend/main.py
- [X] T008 Verify backend database initializes correctly (task_management.db created with task and user tables)
- [X] T009 [P] Verify backend /health endpoint returns 200 OK
- [X] T010 [P] Verify backend / endpoint returns JSON message
- [X] T011 [P] Verify frontend landing page loads without errors at http://localhost:3000
- [X] T012 Test backend OpenAPI documentation accessible at http://localhost:8000/docs

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 5 - Authentication Flow Integration (Priority: P1) 🎯 FOUNDATIONAL

**Goal**: Enable users to authenticate with the backend, with the frontend automatically including authentication tokens in API requests

**Independent Test**: Log in through the frontend, verify API requests include the Bearer token in Authorization header, and confirm the backend validates and accepts the token

**Note**: This user story is implemented first as it's a prerequisite for all task management operations

### Implementation for User Story 5

- [X] T013 [P] [US5] Verify mock auth client in frontend/lib/auth.ts generates and stores token in localStorage
- [X] T014 [P] [US5] Verify getAuthToken() function in frontend/lib/auth.ts retrieves token from localStorage
- [X] T015 [US5] Verify ApiClient in frontend/lib/api.ts includes Authorization header with Bearer token in all requests
- [ ] T016 [US5] Test token injection by inspecting Network tab in browser DevTools for Authorization header
- [X] T017 [US5] Verify backend dependencies.py get_current_user_id() extracts user_id from JWT token
- [X] T018 [US5] Verify backend dependencies.py verify_user_access() enforces user_id matching
- [ ] T019 [US5] Test authentication flow: sign in at http://localhost:3000/auth/signin and verify redirect to dashboard
- [ ] T020 [US5] Test 401 handling: verify unauthenticated requests redirect to login page (check ApiClient request method in frontend/lib/api.ts)
- [ ] T021 [US5] Test 403 handling: verify mismatched user_id returns appropriate error message
- [ ] T022 [US5] Verify token persistence: close browser, reopen, and confirm still authenticated (check localStorage)

**Checkpoint**: At this point, authentication should be fully functional - users can log in and API requests include valid tokens

---

## Phase 4: User Story 1 - View Task List on Dashboard (Priority: P1) 🎯 MVP

**Goal**: Display user's complete list of tasks loaded from backend API with data persistence

**Independent Test**: Log into the application and verify the dashboard displays tasks from the backend database (seed database with test tasks first)

### Implementation for User Story 1

- [ ] T023 [P] [US1] Verify Task model exists in backend/models.py with correct fields (id, user_id, title, description, completed, created_at, updated_at)
- [ ] T024 [P] [US1] Verify TaskResponse schema exists in backend/schemas.py
- [ ] T025 [US1] Verify GET /api/{user_id}/tasks endpoint exists in backend/routes/tasks.py
- [ ] T026 [US1] Test GET /api/{user_id}/tasks endpoint with curl including Authorization header
- [ ] T027 [US1] Verify getTasks() method exists in frontend/lib/api.ts
- [ ] T028 [US1] Update frontend/app/dashboard/page.tsx to call api.getTasks() on component mount
- [ ] T029 [US1] Add loading state to frontend/app/dashboard/page.tsx while fetching tasks
- [ ] T030 [US1] Add error handling to frontend/app/dashboard/page.tsx for failed API requests
- [ ] T031 [US1] Display task list in frontend/app/dashboard/page.tsx (title, description, completion status)
- [ ] T032 [US1] Add empty state message when no tasks exist in frontend/app/dashboard/page.tsx
- [ ] T033 [US1] Test User Story 1: Seed database with 5 test tasks, log in, verify all 5 tasks display
- [ ] T034 [US1] Test User Story 1: Remove all tasks from database, log in, verify empty state displays
- [ ] T035 [US1] Test User Story 1: Stop backend server, verify error message displays explaining connection issue

**Checkpoint**: At this point, User Story 1 should be fully functional - users can view their task list from the backend

---

## Phase 5: User Story 2 - Create New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new tasks through the frontend interface that persist to the backend database

**Independent Test**: Create a task, refresh the page, and verify the task still appears (persisted to backend)

### Implementation for User Story 2

- [ ] T036 [P] [US2] Verify TaskCreate schema exists in backend/schemas.py (title, description fields)
- [ ] T037 [P] [US2] Verify POST /api/{user_id}/tasks endpoint exists in backend/routes/tasks.py
- [ ] T038 [US2] Test POST /api/{user_id}/tasks endpoint with curl including Authorization header and JSON body
- [ ] T039 [US2] Verify createTask() method exists in frontend/lib/api.ts
- [ ] T040 [US2] Add task creation form to frontend/app/dashboard/page.tsx (title input, description textarea, submit button)
- [ ] T041 [US2] Add client-side validation in frontend/app/dashboard/page.tsx (title required, 1-200 chars; description max 1000 chars)
- [ ] T042 [US2] Implement form submission handler in frontend/app/dashboard/page.tsx calling api.createTask()
- [ ] T043 [US2] Add success feedback in frontend/app/dashboard/page.tsx after task creation (add task to list immediately)
- [ ] T044 [US2] Add error handling in frontend/app/dashboard/page.tsx for failed task creation
- [ ] T045 [US2] Clear form inputs after successful task creation in frontend/app/dashboard/page.tsx
- [ ] T046 [US2] Test User Story 2: Create task with title "Buy groceries", verify it appears in list and persists after refresh
- [ ] T047 [US2] Test User Story 2: Submit empty title, verify validation error prevents submission
- [ ] T048 [US2] Test User Story 2: Stop backend server, create task, verify error message displays

**Checkpoint**: At this point, User Stories 1 AND 2 should both work - users can view and create tasks

---

## Phase 6: User Story 3 - Update and Delete Tasks (Priority: P2)

**Goal**: Enable users to modify existing tasks and delete tasks they no longer need

**Independent Test**: Edit a task, refresh the page, verify changes persist; delete a task, refresh, verify it's gone

### Implementation for User Story 3

- [ ] T049 [P] [US3] Verify TaskUpdate schema exists in backend/schemas.py (optional title, description, completed fields)
- [ ] T050 [P] [US3] Verify PUT /api/{user_id}/tasks/{task_id} endpoint exists in backend/routes/tasks.py
- [ ] T051 [P] [US3] Verify DELETE /api/{user_id}/tasks/{task_id} endpoint exists in backend/routes/tasks.py
- [ ] T052 [P] [US3] Verify PATCH /api/{user_id}/tasks/{task_id}/complete endpoint exists in backend/routes/tasks.py
- [ ] T053 [P] [US3] Test PUT endpoint with curl including Authorization header and JSON body
- [ ] T054 [P] [US3] Test DELETE endpoint with curl including Authorization header
- [ ] T055 [P] [US3] Test PATCH endpoint with curl including Authorization header
- [ ] T056 [US3] Verify updateTask() method exists in frontend/lib/api.ts
- [ ] T057 [US3] Verify deleteTask() method exists in frontend/lib/api.ts
- [ ] T058 [US3] Verify toggleTaskCompletion() method exists in frontend/lib/api.ts
- [ ] T059 [US3] Add edit button/mode to each task in frontend/app/dashboard/page.tsx
- [ ] T060 [US3] Implement inline editing for task title and description in frontend/app/dashboard/page.tsx
- [ ] T061 [US3] Implement save handler calling api.updateTask() in frontend/app/dashboard/page.tsx
- [ ] T062 [US3] Add checkbox/toggle for task completion in frontend/app/dashboard/page.tsx
- [ ] T063 [US3] Implement toggle handler calling api.toggleTaskCompletion() in frontend/app/dashboard/page.tsx
- [ ] T064 [US3] Add delete button to each task in frontend/app/dashboard/page.tsx
- [ ] T065 [US3] Implement delete handler with confirmation calling api.deleteTask() in frontend/app/dashboard/page.tsx
- [ ] T066 [US3] Add error handling for update operations in frontend/app/dashboard/page.tsx
- [ ] T067 [US3] Add error handling for delete operations in frontend/app/dashboard/page.tsx
- [ ] T068 [US3] Update UI optimistically for better UX (update before API response) in frontend/app/dashboard/page.tsx
- [ ] T069 [US3] Test User Story 3: Update task title to "Buy groceries tomorrow", refresh, verify change persists
- [ ] T070 [US3] Test User Story 3: Toggle task completion, verify both UI and backend update
- [ ] T071 [US3] Test User Story 3: Delete task, refresh, verify task is removed from database
- [ ] T072 [US3] Test User Story 3: Stop backend during delete, verify error message and task remains in list

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work - full CRUD operations functional

---

## Phase 7: User Story 4 - Filter and Sort Tasks (Priority: P3)

**Goal**: Enable users to filter tasks by completion status and sort by creation date or title

**Independent Test**: Create multiple tasks, apply filters/sorts, verify the backend API correctly filters and orders results

### Implementation for User Story 4

- [ ] T073 [P] [US4] Verify GET /api/{user_id}/tasks endpoint supports status_filter query parameter in backend/routes/tasks.py
- [ ] T074 [P] [US4] Verify GET /api/{user_id}/tasks endpoint supports sort query parameter in backend/routes/tasks.py
- [ ] T075 [US4] Test GET endpoint with ?status_filter=pending using curl
- [ ] T076 [US4] Test GET endpoint with ?status_filter=completed using curl
- [ ] T077 [US4] Test GET endpoint with ?sort=title using curl
- [ ] T078 [US4] Test GET endpoint with ?sort=created using curl
- [ ] T079 [US4] Update getTasks() method in frontend/lib/api.ts to accept params for status and sort
- [ ] T080 [US4] Add filter dropdown to frontend/app/dashboard/page.tsx (options: all, pending, completed)
- [ ] T081 [US4] Add sort dropdown to frontend/app/dashboard/page.tsx (options: created date, title)
- [ ] T082 [US4] Implement filter change handler in frontend/app/dashboard/page.tsx calling api.getTasks() with params
- [ ] T083 [US4] Implement sort change handler in frontend/app/dashboard/page.tsx calling api.getTasks() with params
- [ ] T084 [US4] Save filter/sort preferences to localStorage in frontend/app/dashboard/page.tsx
- [ ] T085 [US4] Load filter/sort preferences from localStorage on component mount in frontend/app/dashboard/page.tsx
- [ ] T086 [US4] Test User Story 4: Create 10 tasks (5 pending, 5 completed), filter by "pending", verify only 5 display
- [ ] T087 [US4] Test User Story 4: Sort by "title", verify tasks display in alphabetical order
- [ ] T088 [US4] Test User Story 4: Set filter, navigate away, return, verify filter preference maintained

**Checkpoint**: All user stories should now be independently functional - complete feature set delivered

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories or enhance overall quality

- [ ] T089 [P] Enhance error messages in frontend/lib/api.ts to parse backend error detail field
- [ ] T090 [P] Add request/response logging to frontend/lib/api.ts for debugging (console.log in development)
- [ ] T091 [P] Verify all API methods in frontend/lib/api.ts have proper TypeScript types
- [ ] T092 [P] Add loading spinner component to frontend/app/dashboard/page.tsx for better UX
- [ ] T093 [P] Verify TypeScript types in frontend/types/index.ts match backend schemas exactly
- [ ] T094 [P] Test all edge cases from spec.md Edge Cases section
- [ ] T095 [P] Add user-friendly error messages for common failures (network timeout, server error, auth failure)
- [ ] T096 [P] Verify backend validation error messages are clear and actionable
- [ ] T097 Follow quickstart.md step-by-step to validate all instructions are accurate
- [ ] T098 Test complete user journey: sign up → sign in → create tasks → view → update → delete → filter → sort
- [ ] T099 Verify all Success Criteria from spec.md are met (SC-001 through SC-009)
- [ ] T100 Document any known issues or future improvements in specs/001-frontend-backend-integration/plan.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Story 5 - Auth (Phase 3)**: Depends on Foundational completion - BLOCKS all other user stories (authentication required)
- **User Story 1 - View (Phase 4)**: Depends on Auth (Phase 3) - No dependencies on other stories
- **User Story 2 - Create (Phase 5)**: Depends on Auth (Phase 3) and View (Phase 4) - Enhances US1
- **User Story 3 - Update/Delete (Phase 6)**: Depends on Auth (Phase 3) and View (Phase 4) - Enhances US1 & US2
- **User Story 4 - Filter/Sort (Phase 7)**: Depends on Auth (Phase 3) and View (Phase 4) - Enhances US1
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 5 (Auth) - P1**: FOUNDATIONAL - Must complete first, blocks all task operations
- **User Story 1 (View) - P1**: Depends on Auth - Can start after US5 complete
- **User Story 2 (Create) - P1**: Depends on Auth and View - Can start after US1 complete (needs view to display created tasks)
- **User Story 3 (Update/Delete) - P2**: Depends on Auth and View - Can start after US1 complete (independent of US2)
- **User Story 4 (Filter/Sort) - P3**: Depends on Auth and View - Can start after US1 complete (independent of US2/US3)

**Note**: US3 and US4 can be implemented in parallel after US1 is complete, as they don't depend on each other

### Within Each User Story

- Verification tasks before implementation (ensure backend endpoints exist)
- Backend testing with curl before frontend integration
- API client methods before UI components
- UI implementation before manual testing
- Error handling after happy path
- Story complete and tested before moving to next priority

### Parallel Opportunities

**Phase 1 (Setup)**:
- T003 and T004 can run in parallel (different package managers)

**Phase 2 (Foundational)**:
- T009, T010, T011 can run in parallel (independent verification tasks)

**Phase 3 (User Story 5 - Auth)**:
- T013 and T014 can run in parallel (different functions)

**Phase 4 (User Story 1 - View)**:
- T023 and T024 can run in parallel (different files)

**Phase 5 (User Story 2 - Create)**:
- T036 and T037 can run in parallel (different files)

**Phase 6 (User Story 3 - Update/Delete)**:
- T049, T050, T051, T052 can run in parallel (verification only)
- T053, T054, T055 can run in parallel (independent curl tests)

**Phase 7 (User Story 4 - Filter/Sort)**:
- T073 and T074 can run in parallel (same file, different sections)
- T075-T078 can all run in parallel (independent curl tests)

**Phase 8 (Polish)**:
- T089, T090, T091, T092, T093, T094, T095, T096 can all run in parallel (different files/concerns)

**After US1 completes**: US3 and US4 can be implemented in parallel by different developers

---

## Parallel Example: User Story 1

```bash
# Launch verification tasks together:
Task: "Verify Task model exists in backend/models.py" (T023)
Task: "Verify TaskResponse schema exists in backend/schemas.py" (T024)

# After verification, implement frontend:
Task: "Update dashboard page to call api.getTasks()" (T028)
Task: "Add loading state" (T029)
Task: "Add error handling" (T030)
```

---

## Parallel Example: User Story 3

```bash
# Launch all backend verification tasks together:
Task: "Verify TaskUpdate schema" (T049)
Task: "Verify PUT endpoint" (T050)
Task: "Verify DELETE endpoint" (T051)
Task: "Verify PATCH endpoint" (T052)

# Launch all curl tests together:
Task: "Test PUT endpoint with curl" (T053)
Task: "Test DELETE endpoint with curl" (T054)
Task: "Test PATCH endpoint with curl" (T055)
```

---

## Implementation Strategy

### MVP First (User Stories 5, 1, 2 Only)

1. Complete Phase 1: Setup (T001-T004)
2. Complete Phase 2: Foundational (T005-T012) - CRITICAL
3. Complete Phase 3: User Story 5 - Auth (T013-T022) - CRITICAL
4. Complete Phase 4: User Story 1 - View (T023-T035)
5. Complete Phase 5: User Story 2 - Create (T036-T048)
6. **STOP and VALIDATE**: Test MVP independently
   - Can authenticate
   - Can view tasks
   - Can create tasks
   - Tasks persist across sessions
7. Deploy/demo if ready

**MVP Scope**: Authentication + View Tasks + Create Tasks = Functional task management app

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 5 (Auth) → Test independently → Authentication working
3. Add User Story 1 (View) → Test independently → Can see tasks (MVP core!)
4. Add User Story 2 (Create) → Test independently → Can add tasks (MVP complete!)
5. Add User Story 3 (Update/Delete) → Test independently → Full CRUD operations
6. Add User Story 4 (Filter/Sort) → Test independently → Enhanced usability
7. Add Polish → Final quality improvements
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (T001-T012)
2. Team completes User Story 5 (Auth) together (T013-T022) - Required for all others
3. Once Auth is done:
   - Developer A: User Story 1 (View) - T023-T035
   - Developer B: Can prepare User Story 2 (Create) but wait for US1
4. Once View is done:
   - Developer A: User Story 2 (Create) - T036-T048
   - Developer B: User Story 3 (Update/Delete) - T049-T072
   - Developer C: User Story 4 (Filter/Sort) - T073-T088
5. Stories US2, US3, US4 can proceed in parallel after US1 completes
6. Team completes Polish together (T089-T100)

---

## Task Summary

**Total Tasks**: 100 tasks

**Tasks by Phase**:
- Phase 1 (Setup): 4 tasks
- Phase 2 (Foundational): 8 tasks
- Phase 3 (US5 - Auth): 10 tasks
- Phase 4 (US1 - View): 13 tasks
- Phase 5 (US2 - Create): 13 tasks
- Phase 6 (US3 - Update/Delete): 24 tasks
- Phase 7 (US4 - Filter/Sort): 16 tasks
- Phase 8 (Polish): 12 tasks

**Tasks by User Story**:
- User Story 5 (Auth - P1): 10 tasks
- User Story 1 (View - P1): 13 tasks
- User Story 2 (Create - P1): 13 tasks
- User Story 3 (Update/Delete - P2): 24 tasks
- User Story 4 (Filter/Sort - P3): 16 tasks
- Setup/Foundational/Polish: 24 tasks

**Parallel Opportunities**: 34 tasks marked with [P] can run in parallel with other tasks in the same phase

**MVP Scope** (Recommended first delivery):
- Phases 1-5: Setup + Foundational + Auth + View + Create = 48 tasks
- Delivers: Authentication + view task list + create tasks
- Estimated effort: ~60-70% of total work
- Delivers core value proposition

---

## Notes

- [P] tasks = different files, no dependencies, can run in parallel
- [Story] label maps task to specific user story for traceability (US1, US2, US3, US4, US5)
- Each user story should be independently completable and testable
- Tests are not included as they were not explicitly requested in the specification
- Manual verification and testing is emphasized throughout
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Backend verification (models, schemas, endpoints) happens before frontend integration
- Error handling is added after happy path implementation
- quickstart.md serves as the integration test script (T097)
