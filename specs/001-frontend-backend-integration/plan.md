# Implementation Plan: Frontend-Backend Integration

**Branch**: `001-frontend-backend-integration` | **Date**: 2026-02-08 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-frontend-backend-integration/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the technical implementation for integrating a Next.js frontend with a FastAPI backend, enabling full end-to-end functionality on localhost. The primary goal is to establish seamless communication between the frontend and backend systems through properly configured API endpoints, authentication token management, and error handling. The implementation will ensure that the frontend can perform all CRUD operations on tasks with proper user authentication and isolation, while maintaining data persistence in the backend database.

## Technical Context

**Backend**:
- **Language/Version**: Python 3.13.1
- **Framework**: FastAPI 0.115.0
- **ORM**: SQLModel 0.0.22 with SQLAlchemy 2.0.36
- **Auth**: python-jose 3.3.0 (JWT token handling)
- **Server**: Uvicorn 0.34.0
- **Storage**: SQLite (via SQLAlchemy, file-based database)

**Frontend**:
- **Language/Version**: TypeScript 5.3.3
- **Framework**: Next.js 14.0.4 (App Router)
- **Runtime**: React 18.2.0
- **Styling**: Tailwind CSS 3.3.0
- **Build Tool**: Next.js built-in (Turbopack/Webpack)

**Integration**:
- **API Protocol**: REST over HTTP
- **Auth Method**: JWT Bearer tokens in Authorization header
- **Data Format**: JSON
- **CORS**: Configured for localhost:3000 → localhost:8000
- **Environment Variables**: NEXT_PUBLIC_API_BASE_URL for frontend, DATABASE_URL and BETTER_AUTH_SECRET for backend

**Testing**: NEEDS CLARIFICATION - test framework selection for integration tests
**Project Type**: Web application (separate frontend/backend)
**Performance Goals**:
- API response time <1-2 seconds for CRUD operations
- Dashboard load time <2 seconds
**Constraints**:
- Localhost development only (no production deployment)
- User isolation enforced via JWT user_id claim
- All task data persisted to backend database
**Scale/Scope**:
- Single-user development environment
- ~15 API endpoints (task CRUD + auth)
- 5 frontend pages (dashboard, auth, landing)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Status**: PASS (No constitution file found - no gates to enforce)

**Note**: The project does not have a constitution.md file with defined principles and gates. Integration work will proceed following general best practices:
- Test integration points with both unit and integration tests
- Document API contracts clearly
- Follow existing code patterns in both frontend and backend
- Ensure proper error handling and user feedback
- Maintain security through proper token validation

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/                        # FastAPI backend server
├── routes/                     # API route handlers
│   ├── __init__.py
│   └── tasks.py               # Task CRUD endpoints
├── utils/                      # Utility modules
│   ├── __init__.py
│   ├── auth.py                # Auth utilities
│   └── jwt_handler.py         # JWT token management
├── config.py                   # Configuration and settings
├── database.py                 # Database connection and session management
├── dependencies.py             # FastAPI dependencies (auth, DB)
├── logger.py                   # Logging configuration
├── main.py                     # Application entry point
├── models.py                   # SQLModel data models (Task, User)
├── schemas.py                  # Pydantic schemas for API
├── test_api.py                 # API tests
├── requirements.txt            # Python dependencies
└── .env                        # Environment variables

frontend/                       # Next.js frontend application
├── app/                        # Next.js App Router pages
│   ├── auth/                   # Authentication pages
│   │   ├── signin/page.tsx
│   │   └── signup/page.tsx
│   ├── dashboard/              # Dashboard pages
│   │   ├── layout.tsx
│   │   └── page.tsx
│   ├── layout.tsx              # Root layout
│   ├── page.tsx                # Landing page
│   └── not-found.tsx           # 404 page
├── lib/                        # Shared libraries
│   ├── api.ts                  # API client for backend communication
│   ├── auth.ts                 # Authentication client (mock)
│   └── utils.ts                # Utility functions
├── types/                      # TypeScript type definitions
│   └── index.ts
├── middleware.ts               # Next.js middleware (auth)
├── package.json                # Node.js dependencies
├── tsconfig.json               # TypeScript configuration
└── .env.local                  # Environment variables

specs/                          # Feature specifications
└── 001-frontend-backend-integration/
    ├── spec.md                 # Feature specification
    ├── plan.md                 # This implementation plan
    ├── research.md             # Research findings (Phase 0)
    ├── data-model.md           # Data model documentation (Phase 1)
    ├── quickstart.md           # Integration guide (Phase 1)
    ├── contracts/              # API contracts (Phase 1)
    │   └── openapi.json       # OpenAPI specification
    └── checklists/
        └── requirements.md     # Spec quality checklist
```

**Structure Decision**: This is a web application with separate frontend and backend directories. The backend uses a flat structure with organized modules (routes, utils), while the frontend follows Next.js App Router conventions. No changes to the existing structure are needed for this integration work - we'll work within the established patterns.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

N/A - No constitution violations detected.

## Phase 0: Research (Completed)

**Output**: `research.md`

All technical unknowns have been resolved through research:

1. **Testing Framework**: pytest (backend) + Jest (frontend) + manual E2E
2. **API Client Pattern**: Enhanced singleton ApiClient class
3. **Error Handling**: Centralized in ApiClient with user-friendly messages
4. **Token Storage**: localStorage for development
5. **Environment Configuration**: .env (backend) + .env.local (frontend)

Key findings documented in `research.md` including best practices, security considerations, and implementation patterns.

---

## Phase 1: Design & Contracts (Completed)

**Outputs**:
- `data-model.md` - Complete documentation of Task and User entities with validation rules
- `contracts/openapi.json` - Auto-generated OpenAPI 3.1 specification from backend
- `quickstart.md` - Step-by-step integration guide for localhost development

### Data Model Summary

**Entities**:
- **Task**: User's to-do item (id, user_id, title, description, completed, timestamps)
- **User**: Authenticated user (id, email, name, created_at)

**Schemas**:
- TaskCreate, TaskUpdate, TaskResponse for API requests/responses
- All validation rules documented and enforced

### API Contracts

**Endpoints** (all under `/api/{user_id}/tasks`):
- `GET /` - List tasks (with filtering and sorting)
- `POST /` - Create task
- `GET /{task_id}` - Get single task
- `PUT /{task_id}` - Update task
- `DELETE /{task_id}` - Delete task
- `PATCH /{task_id}/complete` - Toggle completion

**Authentication**: All endpoints require JWT Bearer token in Authorization header

**User Isolation**: Enforced at multiple levels (JWT validation, path verification, query filtering)

### Integration Guide

Comprehensive quickstart guide created covering:
- Environment setup (backend + frontend)
- Server startup procedures
- End-to-end testing steps
- Troubleshooting common issues
- Development workflow
- Success checklist

---

## Phase 2: Tasks (Next Step)

**Command**: `/sp.tasks`

The next phase will break down the implementation into concrete, testable tasks based on this plan and the specifications. This will include:

- Frontend API client enhancements
- Backend endpoint verification
- Authentication flow integration
- Error handling implementation
- Integration testing
- Documentation updates

---

## Implementation Strategy

### Approach

This integration feature leverages existing code in both frontend and backend. The strategy is to **connect** rather than **rebuild**:

1. **Verify** existing backend API endpoints are functional
2. **Enhance** frontend API client with proper error handling
3. **Configure** environment variables correctly
4. **Test** integration points manually and programmatically
5. **Document** any issues or improvements needed

### Risk Mitigation

**Low Risk Areas**:
- Backend API is already implemented and tested
- Frontend UI components exist
- CORS is already configured
- Data models are stable

**Medium Risk Areas**:
- Authentication token flow (mock auth may need adjustments)
- Error handling edge cases
- Frontend-backend schema mapping

**Mitigation**:
- Start with manual testing of each endpoint
- Add comprehensive error handling with logging
- Validate all API responses match expected schemas
- Test authentication flow thoroughly

### Success Metrics

Integration is complete when:
- ✅ All CRUD operations work end-to-end
- ✅ Authentication flow functions correctly
- ✅ Errors are handled gracefully with user-friendly messages
- ✅ Data persists correctly in backend database
- ✅ No CORS or network errors
- ✅ Quickstart guide is validated by testing
- ✅ OpenAPI documentation is accurate

---

## Architecture Decision Records

No ADRs created for this feature as all architectural decisions were already made in previous features:
- Backend API design (1-backend-jwt-api)
- Frontend structure (1-frontend-todo-app)
- Authentication mechanism (JWT with Better Auth)

This feature focuses on integration, not new architectural patterns.

---

## Notes

**Constitution Status**: No constitution file exists, so no gate violations to track.

**Technology Choices**: All technologies are already in place (FastAPI, Next.js, SQLite, JWT). No new dependencies added.

**Scope**: Integration work only - no new features, no refactoring of existing code beyond what's needed for connectivity.

**Timeline**: This is a short-duration feature focused on configuration and testing rather than new development.

---

**Plan Status**: ✅ Complete - Ready for `/sp.tasks`

