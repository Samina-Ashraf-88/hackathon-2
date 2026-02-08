# Research: Frontend-Backend Integration

**Feature**: 001-frontend-backend-integration
**Date**: 2026-02-08
**Phase**: 0 (Outline & Research)

## Research Questions

Based on the Technical Context section, the following areas required research:

1. **Testing Framework Selection**: What test framework should be used for integration tests?
2. **API Client Pattern**: What pattern should be used for frontend API calls (existing vs. enhanced)?
3. **Error Handling Strategy**: How should API errors be propagated and displayed?
4. **Token Storage**: Where should JWT tokens be stored securely in the frontend?
5. **Environment Configuration**: How should environment variables be managed across frontend/backend?

---

## Research Findings

### 1. Testing Framework for Integration Tests

**Decision**: Use pytest for backend integration tests, Jest/React Testing Library for frontend component tests, and manual E2E testing for full integration flow

**Rationale**:
- Backend already has pytest installed (via FastAPI testing ecosystem)
- Frontend Next.js projects come with Jest configured by default
- Integration testing can be done at the API boundary level (backend) and component level (frontend)
- Full E2E testing for localhost can be manual initially to avoid Playwright/Cypress overhead

**Alternatives Considered**:
- **Playwright E2E**: Too heavy for localhost-only development, adds complexity
- **Postman/Insomnia**: Good for manual API testing but doesn't integrate into CI/CD
- **Cypress**: Better for E2E but requires additional setup and maintenance

**Implementation Approach**:
- Backend: Add pytest tests for API endpoints with mocked auth tokens
- Frontend: Test API client functions with mocked fetch responses
- Manual: Test full flow (login → dashboard → CRUD operations) manually

---

### 2. API Client Pattern

**Decision**: Enhance the existing singleton ApiClient class pattern in `frontend/lib/api.ts`

**Rationale**:
- Frontend already has an ApiClient class with JWT token injection
- Singleton pattern provides centralized error handling and token management
- Methods already match backend route structure (`/api/{user_id}/tasks`)
- Easy to extend with retry logic, loading states, and error handling

**Alternatives Considered**:
- **React Query / TanStack Query**: Powerful but adds dependency and learning curve for simple CRUD
- **SWR**: Good for data fetching but existing pattern is sufficient for current needs
- **Direct fetch calls**: Would duplicate auth/error logic across components

**Implementation Approach**:
- Keep existing ApiClient class structure
- Enhance error handling to parse backend error messages
- Add response validation to ensure data matches expected schema
- Consider adding request interceptors for logging/debugging

---

### 3. Error Handling Strategy

**Decision**: Centralized error handling in ApiClient with typed error responses and user-friendly messages

**Rationale**:
- Backend returns structured JSON errors with detail field
- Frontend can catch errors in ApiClient and transform them to user-friendly messages
- React components can display errors via state (error boundary pattern)
- Prevents technical error details from leaking to users

**Best Practices**:
- Parse HTTP status codes (401 → redirect to login, 403 → access denied, 500 → server error)
- Extract `detail` field from backend error responses
- Map technical errors to user-friendly messages
- Log full errors to console for debugging but show sanitized messages to users

**Implementation Pattern**:
```typescript
// In ApiClient
private async request(endpoint: string, options: RequestInit = {}) {
  try {
    const response = await fetch(`${this.baseUrl}${endpoint}`, options);

    if (response.status === 401) {
      // Redirect to login
      window.location.href = "/auth/signin";
      throw new Error('Unauthorized');
    }

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'An error occurred');
    }

    return response.json();
  } catch (error) {
    console.error('API Error:', error);
    throw error; // Re-throw for component handling
  }
}
```

---

### 4. Token Storage Strategy

**Decision**: Use localStorage for JWT token storage with HttpOnly consideration for future

**Rationale**:
- Frontend already uses localStorage in mock auth client (`frontend/lib/auth.ts`)
- Sufficient security for localhost development and demo purposes
- Easy to implement and debug
- Can be upgraded to HttpOnly cookies in production if needed

**Security Considerations**:
- **localStorage**: Vulnerable to XSS but acceptable for localhost dev
- **sessionStorage**: Clears on tab close, worse UX for development
- **HttpOnly cookies**: Most secure but requires backend to set cookies (more complex)
- **Memory only**: Would require re-login on every page refresh

**Current Implementation**:
The mock auth client already stores session data in localStorage:
```typescript
localStorage.setItem('mock-session', JSON.stringify(mockSession));
```

**Future Enhancement Path**:
For production, migrate to HttpOnly cookies:
1. Backend sets JWT as HttpOnly cookie in auth response
2. Browser automatically includes cookie in requests
3. Frontend no longer needs to manually manage tokens

---

### 5. Environment Configuration Management

**Decision**: Use `.env` for backend and `.env.local` for frontend with clear variable naming conventions

**Rationale**:
- Both systems already have env files in place
- Next.js requires `NEXT_PUBLIC_` prefix for client-side variables
- FastAPI uses pydantic-settings for type-safe env loading
- Keeps secrets separate from code and out of version control

**Configuration Structure**:

**Backend (.env)**:
```
DATABASE_URL=sqlite:///./task_management.db
BETTER_AUTH_SECRET=ZkqAFYScOvbLk1HYKVqN738UNCkUpzEY
SECRET_KEY=your-secret-key-for-additional-security
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Frontend (.env.local)**:
```
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
BETTER_AUTH_URL=http://localhost:8000
BETTER_AUTH_SECRET=ZkqAFYScOvbLk1HYKVqN738UNCkUpzEY
```

**Best Practices**:
- Use `NEXT_PUBLIC_` prefix for any variable accessed in browser
- Keep secrets like `BETTER_AUTH_SECRET` consistent across frontend/backend
- Document all required env variables in README or quickstart guide
- Provide `.env.example` files for new developers

---

## Additional Research: CORS Configuration

**Decision**: Backend CORS already correctly configured for frontend origin

**Current Configuration** (in `backend/main.py`):
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Status**: ✅ Properly configured - no changes needed

**Verification**:
- `allow_origins` includes frontend URL (localhost:3000)
- `allow_credentials=True` permits cookies/auth headers
- `allow_methods=["*"]` allows all HTTP methods (GET, POST, PUT, DELETE, PATCH)
- `allow_headers=["*"]` allows Authorization header for JWT

---

## Additional Research: JWT Token Structure

**Backend JWT Implementation**:
- Library: python-jose 3.3.0
- Algorithm: HS256 (HMAC with SHA-256)
- Secret: Shared `BETTER_AUTH_SECRET` between frontend and backend
- Token claims: Should include `user_id` for user isolation

**Frontend JWT Handling**:
- Token retrieved from auth response (login/signup)
- Stored in localStorage via mock auth client
- Included in Authorization header: `Bearer {token}`
- Extracted by backend dependencies for user verification

**Integration Points**:
1. Frontend calls login endpoint (assumed at `/auth/*`)
2. Backend validates credentials and returns JWT token
3. Frontend stores token in localStorage
4. Frontend includes token in all API requests via ApiClient
5. Backend validates token in dependencies (`get_current_user_id`)
6. Backend extracts `user_id` from token for user isolation

---

## Open Questions Resolved

All technical context questions have been resolved through research:

- ✅ Testing framework: pytest (backend) + Jest (frontend) + manual E2E
- ✅ API client pattern: Enhanced singleton ApiClient class
- ✅ Error handling: Centralized in ApiClient with user-friendly messages
- ✅ Token storage: localStorage for development
- ✅ Environment config: .env (backend) + .env.local (frontend)

No further clarifications needed to proceed with Phase 1 (Design & Contracts).

---

## Implementation Priorities

Based on research findings, the implementation should follow this priority order:

1. **Verify environment variables** are correctly set in both systems
2. **Test backend API endpoints** independently (Postman/curl)
3. **Enhance frontend ApiClient** error handling and validation
4. **Implement token flow** from mock auth to API requests
5. **Test integration** manually end-to-end
6. **Add unit tests** for API client and backend endpoints
7. **Document integration** in quickstart guide

---

## References

- FastAPI Documentation: https://fastapi.tiangolo.com/tutorial/cors/
- Next.js Environment Variables: https://nextjs.org/docs/app/building-your-application/configuring/environment-variables
- JWT Best Practices: https://datatracker.ietf.org/doc/html/rfc8725
- python-jose Documentation: https://python-jose.readthedocs.io/
