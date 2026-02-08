# Quickstart Guide: Frontend-Backend Integration

**Feature**: 001-frontend-backend-integration
**Date**: 2026-02-08
**Purpose**: Step-by-step guide to set up and test the integrated frontend-backend application on localhost

---

## Prerequisites

Ensure you have the following installed:

- **Python 3.13+** with pip
- **Node.js 18+** with npm
- **Git** for version control
- **Code editor** (VS Code, Cursor, etc.)

---

## Step 1: Clone and Navigate to Project

```bash
# If not already cloned
git clone <repository-url>
cd phase-2

# Switch to integration branch
git checkout 001-frontend-backend-integration
```

---

## Step 2: Backend Setup

### 2.1 Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

**Expected Output**: All packages installed without errors (fastapi, sqlmodel, uvicorn, etc.)

### 2.2 Configure Backend Environment

Create or verify `.env` file in `backend/` directory:

```bash
# backend/.env
DATABASE_URL=sqlite:///./task_management.db
BETTER_AUTH_SECRET=ZkqAFYScOvbLk1HYKVqN738UNCkUpzEY
SECRET_KEY=your-secret-key-for-additional-security
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 2.3 Start Backend Server

```bash
# From backend/ directory
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

**Expected Output**:
```
INFO:     Will watch for changes in these directories: ['E:\\phase-2\\backend']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [xxxxx] using WatchFiles
INFO:     Started server process [xxxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### 2.4 Verify Backend is Running

Open a new terminal and test:

```bash
# Test health endpoint
curl http://127.0.0.1:8000/health

# Expected: {"status":"healthy"}

# Test root endpoint
curl http://127.0.0.1:8000/

# Expected: {"message":"Task Management API is running!"}
```

**Verify OpenAPI Docs**: Navigate to http://127.0.0.1:8000/docs in your browser to see the interactive API documentation.

---

## Step 3: Frontend Setup

### 3.1 Install Node Dependencies

Open a new terminal (keep backend running):

```bash
cd frontend
npm install
```

**Expected Output**: Dependencies installed successfully, no errors.

### 3.2 Configure Frontend Environment

Create or verify `.env.local` file in `frontend/` directory:

```bash
# frontend/.env.local
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
BETTER_AUTH_URL=http://localhost:8000
BETTER_AUTH_SECRET=ZkqAFYScOvbLk1HYKVqN738UNCkUpzEY
```

**Important**: The `NEXT_PUBLIC_API_BASE_URL` variable **must** match the backend URL (http://localhost:8000).

### 3.3 Start Frontend Development Server

```bash
# From frontend/ directory
npm run dev
```

**Expected Output**:
```
  ▲ Next.js 14.0.4
  - Local:        http://localhost:3000
  - Network:      http://0.0.0.0:3000

 ✓ Ready in 2.3s
```

### 3.4 Verify Frontend is Running

Navigate to http://localhost:3000 in your browser.

**Expected**: Landing page should load without errors.

---

## Step 4: Test Integration End-to-End

### 4.1 Authentication Flow

1. **Navigate to Sign In**: http://localhost:3000/auth/signin
2. **Enter credentials** (mock auth will accept any email/password)
3. **Click Sign In**
4. **Expected**: Redirect to dashboard at http://localhost:3000/dashboard

**Note**: The current implementation uses mock authentication. The JWT token is stored in localStorage.

### 4.2 Verify API Connection

Open browser DevTools (F12) → Network tab:

1. **Refresh dashboard page**
2. **Look for request to**: `http://localhost:8000/api/{user_id}/tasks`
3. **Verify**:
   - Request includes `Authorization: Bearer <token>` header
   - Response status is 200 OK
   - Response body is JSON array of tasks

**If you see CORS errors**: Verify backend CORS configuration allows `http://localhost:3000`.

### 4.3 Test Task Creation

1. **On dashboard**, find the "Add Task" or "New Task" form
2. **Enter task details**:
   - Title: "Test Task 1"
   - Description: "Testing integration"
3. **Submit form**
4. **Expected**:
   - API request to `POST http://localhost:8000/api/{user_id}/tasks`
   - Task appears in the list
   - Task persists after page refresh

### 4.4 Test Task Operations

**Update Task**:
1. Click edit on a task
2. Change title to "Updated Test Task"
3. Save
4. Verify API request to `PUT http://localhost:8000/api/{user_id}/tasks/{task_id}`
5. Verify task title updates in UI

**Toggle Completion**:
1. Click checkbox/toggle on a task
2. Verify API request to `PATCH http://localhost:8000/api/{user_id}/tasks/{task_id}/complete`
3. Verify task completion status updates

**Delete Task**:
1. Click delete button on a task
2. Confirm deletion
3. Verify API request to `DELETE http://localhost:8000/api/{user_id}/tasks/{task_id}`
4. Verify task is removed from UI

### 4.5 Test Filtering and Sorting

If implemented in the dashboard UI:

**Filter by Status**:
1. Select "Pending" from filter dropdown
2. Verify API request includes `?status_filter=pending`
3. Verify only pending tasks are displayed

**Sort by Title**:
1. Select "Title" from sort dropdown
2. Verify API request includes `?sort=title`
3. Verify tasks are sorted alphabetically

---

## Step 5: Verify Data Persistence

### 5.1 Check Database

```bash
# From backend/ directory
sqlite3 task_management.db

# In SQLite shell:
.tables
# Expected: task, user

SELECT * FROM task;
# Should show all created tasks

.quit
```

### 5.2 Test Across Sessions

1. Create a task in the frontend
2. Close the browser tab
3. Open a new tab and navigate to http://localhost:3000
4. Log in again
5. **Expected**: The task you created is still there

---

## Step 6: Troubleshooting

### Backend Not Starting

**Issue**: Port 8000 already in use
```
ERROR: Address already in use
```

**Solution**: Kill the process using port 8000 or use a different port:
```bash
# Find process on port 8000 (Windows)
netstat -ano | findstr :8000

# Kill process (replace PID)
taskkill /PID <PID> /F

# Or use different port
uvicorn main:app --reload --port 8001
# Update frontend .env.local: NEXT_PUBLIC_API_BASE_URL=http://localhost:8001
```

---

### Frontend Not Connecting to Backend

**Issue**: CORS errors in browser console
```
Access to fetch at 'http://localhost:8000/api/...' from origin 'http://localhost:3000' has been blocked by CORS policy
```

**Solution**: Verify backend CORS configuration in `backend/main.py`:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Must match frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

### 401 Unauthorized Errors

**Issue**: API requests return 401
```
{"detail":"Not authenticated"}
```

**Possible Causes**:
1. **No JWT token**: User not logged in or token not stored
2. **Invalid token**: Token format incorrect or secret mismatch
3. **Expired token**: Token lifetime exceeded

**Solution**:
1. Check localStorage in DevTools: Application → Local Storage → should have `mock-session`
2. Verify token is included in request headers: Network → Request Headers → `Authorization: Bearer <token>`
3. Check backend logs for token validation errors
4. Verify `BETTER_AUTH_SECRET` matches between frontend and backend `.env` files

---

### 403 Forbidden Errors

**Issue**: API requests return 403
```
{"detail":"Access denied: Insufficient permissions to access this resource"}
```

**Cause**: User ID in JWT token doesn't match `{user_id}` in API path

**Solution**:
1. Verify frontend is using the correct user ID in API calls
2. Check that `getAuthToken()` is returning a valid token
3. Verify backend `verify_user_access()` function is working correctly

---

### Tasks Not Persisting

**Issue**: Tasks disappear after page refresh

**Possible Causes**:
1. Frontend storing tasks in memory instead of calling API
2. Database not being written to
3. Different user ID used after refresh

**Solution**:
1. Verify API calls are being made (check Network tab)
2. Check `task_management.db` file exists in `backend/` directory
3. Verify same user ID is used consistently (check localStorage)

---

## Step 7: API Testing with curl

For manual API testing without the frontend:

### Get JWT Token (Mock)

Since we're using mock auth, manually create a token for testing:

```bash
# This is a simplified example - actual token generation would use python-jose
# For testing, you can extract a token from the frontend localStorage
```

### Test Task Endpoints

**List all tasks**:
```bash
curl -X GET "http://localhost:8000/api/{user_id}/tasks" \
  -H "Authorization: Bearer {your-token}"
```

**Create task**:
```bash
curl -X POST "http://localhost:8000/api/{user_id}/tasks" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {your-token}" \
  -d '{"title":"Test Task","description":"Created via curl"}'
```

**Update task**:
```bash
curl -X PUT "http://localhost:8000/api/{user_id}/tasks/{task_id}" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {your-token}" \
  -d '{"title":"Updated Task","completed":true}'
```

**Delete task**:
```bash
curl -X DELETE "http://localhost:8000/api/{user_id}/tasks/{task_id}" \
  -H "Authorization: Bearer {your-token}"
```

---

## Step 8: Development Workflow

### Starting a Development Session

```bash
# Terminal 1: Backend
cd backend
uvicorn main:app --reload

# Terminal 2: Frontend
cd frontend
npm run dev

# Terminal 3: Available for testing (curl, git, etc.)
```

### Making Changes

**Backend Changes**:
- Edit Python files in `backend/`
- Uvicorn auto-reloads on file changes
- Check terminal for errors

**Frontend Changes**:
- Edit TypeScript/React files in `frontend/`
- Next.js auto-reloads on file changes
- Check browser console for errors

### Stopping Servers

```bash
# In each terminal
Ctrl+C

# Or close terminal windows
```

---

## Step 9: Verifying Environment Variables

### Backend Environment Check

```bash
cd backend
python -c "from config import settings; print('DATABASE_URL:', settings.DATABASE_URL); print('SECRET present:', bool(settings.BETTER_AUTH_SECRET))"
```

**Expected Output**:
```
DATABASE_URL: sqlite:///./task_management.db
SECRET present: True
```

### Frontend Environment Check

```bash
cd frontend
npm run dev

# Then navigate to http://localhost:3000
# Open DevTools Console and type:
console.log('API URL:', process.env.NEXT_PUBLIC_API_BASE_URL)

# Expected: API URL: http://localhost:8000
```

---

## Step 10: Next Steps

After verifying the integration works:

1. **Run tests**: Execute backend tests with `pytest backend/test_api.py`
2. **Add more tasks**: Test with multiple tasks to verify filtering and sorting
3. **Test error scenarios**: Try invalid inputs, network failures, etc.
4. **Review code**: Check `frontend/lib/api.ts` and `backend/routes/tasks.py` for implementation details
5. **Explore OpenAPI docs**: Visit http://localhost:8000/docs to see all available endpoints

---

## Common Pitfalls

1. **Forgetting to start both servers**: Frontend needs backend to be running
2. **Port conflicts**: Ensure ports 3000 and 8000 are available
3. **Environment variable typos**: Double-check `.env` and `.env.local` files
4. **Cache issues**: Clear browser cache if seeing stale data
5. **Different user IDs**: Mock auth may generate different user IDs - check localStorage

---

## Success Checklist

- [ ] Backend starts without errors on port 8000
- [ ] Frontend starts without errors on port 3000
- [ ] Can access dashboard after login
- [ ] Tasks load from backend API
- [ ] Can create new tasks
- [ ] Can update existing tasks
- [ ] Can toggle task completion
- [ ] Can delete tasks
- [ ] Tasks persist after page refresh
- [ ] No CORS errors in console
- [ ] No 401/403 errors in console
- [ ] OpenAPI docs accessible at http://localhost:8000/docs

---

## Support

If you encounter issues not covered in this guide:

1. Check browser DevTools console for frontend errors
2. Check backend terminal logs for API errors
3. Review the specification at `specs/001-frontend-backend-integration/spec.md`
4. Review the data model at `specs/001-frontend-backend-integration/data-model.md`
5. Check API contracts at `specs/001-frontend-backend-integration/contracts/openapi.json`
