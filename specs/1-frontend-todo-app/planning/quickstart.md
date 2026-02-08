# Quickstart Guide: Frontend Todo Application

## Prerequisites
- Node.js 18+ installed
- npm or yarn package manager
- Access to the backend API (assumed to be running at http://localhost:8000)
- Better Auth configured with JWT support
- BETTER_AUTH_SECRET environment variable set

## Setup Instructions

### 1. Clone and Initialize
```bash
# Clone the repository (or create new Next.js app)
npx create-next-app@latest frontend --typescript --tailwind --eslint --app --src-dir --import-alias "@/*"
cd frontend
```

### 2. Install Dependencies
```bash
npm install @better-auth/react @better-auth/client
# Additional dependencies as needed
```

### 3. Environment Configuration
Create a `.env.local` file in the frontend root:

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
BETTER_AUTH_URL=http://localhost:8000
BETTER_AUTH_SECRET=your_jwt_secret_key
```

### 4. Configure Better Auth
Set up Better Auth in `src/lib/auth.ts`:

```typescript
import { createAuthClient } from "@better-auth/client";

export const auth = createAuthClient({
  baseURL: process.env.BETTER_AUTH_URL!,
  // Additional configuration as needed
});
```

### 5. Create API Client
Create `src/lib/api.ts` with centralized API functions:

```typescript
import { getSession } from "@/lib/auth"; // Better Auth session management

class ApiClient {
  private baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";

  private async request(endpoint: string, options: RequestInit = {}) {
    const session = await getSession(); // Get current JWT token

    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      ...options,
      headers: {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${session?.token}`,
        ...options.headers,
      },
    });

    if (response.status === 401) {
      // Redirect to login on unauthorized
      window.location.href = "/auth/login";
      return;
    }

    if (!response.ok) {
      throw new Error(`API request failed: ${response.statusText}`);
    }

    return response.json();
  }

  // Implement all required API methods
  async getTasks(userId: string, params?: { status?: string; sort?: string }) {
    const queryParams = new URLSearchParams(params as any);
    return this.request(`/api/${userId}/tasks?${queryParams}`);
  }

  async createTask(userId: string, taskData: { title: string; description?: string }) {
    return this.request(`/api/${userId}/tasks`, {
      method: "POST",
      body: JSON.stringify(taskData),
    });
  }

  // Additional methods for update, delete, etc.
}

export const api = new ApiClient();
```

### 6. Create TypeScript Types
Create `src/types/index.ts`:

```typescript
export interface Task {
  taskId: string | number;
  title: string;
  description: string | null;
  completed: boolean;
  createdAt: string;
  userId: string;
}

export interface User {
  id: string;
  email: string;
  name: string;
  isLoggedIn: boolean;
}

export interface ApiResponse<T> {
  data: T;
  error?: string;
}
```

### 7. Create Directory Structure
```
frontend/
├── app/
│   ├── layout.tsx
│   ├── page.tsx
│   ├── dashboard/
│   │   ├── page.tsx
│   │   └── layout.tsx
│   ├── auth/
│   │   ├── login/
│   │   │   └── page.tsx
│   │   └── register/
│   │       └── page.tsx
│   └── globals.css
├── components/
│   ├── TaskList.tsx
│   ├── TaskForm.tsx
│   ├── TaskItem.tsx
│   └── Navbar.tsx
├── lib/
│   ├── api.ts
│   └── auth.ts
├── types/
│   └── index.ts
├── .env.local
├── next.config.js
├── package.json
└── tailwind.config.js
```

## Running the Application

### Development Mode
```bash
npm run dev
# Application will run on http://localhost:3000
```

### Production Build
```bash
npm run build
npm run start
```

## Key Features Implementation

### Authentication Guard
Create an authentication guard component for protected routes:

```typescript
// components/AuthGuard.tsx
'use client';

import { useSession } from '@better-auth/react';
import { useRouter } from 'next/navigation';
import { useEffect } from 'react';

export default function AuthGuard({ children }: { children: React.ReactNode }) {
  const { session } = useSession();
  const router = useRouter();

  useEffect(() => {
    if (!session?.user) {
      router.push('/auth/login');
    }
  }, [session, router]);

  if (!session?.user) {
    return <div>Redirecting...</div>;
  }

  return <>{children}</>;
}
```

### Task List Component
Create a responsive task list component with filtering:

```typescript
// components/TaskList.tsx
'use client';

import { useState, useEffect } from 'react';
import { Task } from '@/types';
import TaskItem from './TaskItem';
import { api } from '@/lib/api';

export default function TaskList({ userId }: { userId: string }) {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [filter, setFilter] = useState<'all' | 'pending' | 'completed'>('all');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadTasks();
  }, [filter]);

  const loadTasks = async () => {
    setLoading(true);
    try {
      const data = await api.getTasks(userId, { status: filter });
      setTasks(data.tasks);
    } catch (error) {
      console.error('Failed to load tasks:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container mx-auto p-4">
      <div className="flex mb-4 space-x-2">
        <button
          className={`px-3 py-1 rounded ${filter === 'all' ? 'bg-blue-500 text-white' : 'bg-gray-200'}`}
          onClick={() => setFilter('all')}
        >
          All
        </button>
        <button
          className={`px-3 py-1 rounded ${filter === 'pending' ? 'bg-blue-500 text-white' : 'bg-gray-200'}`}
          onClick={() => setFilter('pending')}
        >
          Pending
        </button>
        <button
          className={`px-3 py-1 rounded ${filter === 'completed' ? 'bg-blue-500 text-white' : 'bg-gray-200'}`}
          onClick={() => setFilter('completed')}
        >
          Completed
        </button>
      </div>

      {loading ? (
        <div>Loading tasks...</div>
      ) : (
        <div className="space-y-2">
          {tasks.map(task => (
            <TaskItem key={task.taskId} task={task} onUpdate={loadTasks} />
          ))}
        </div>
      )}
    </div>
  );
}
```

## Testing

### API Client Testing
Verify that the API client correctly attaches JWT tokens and handles errors:

```bash
# Test that requests include authorization headers
npm test api-client.test.ts

# Test error handling
npm test error-handling.test.ts
```

### Authentication Flow
Test the complete authentication flow:
1. Visit protected routes without authentication (should redirect to login)
2. Login with valid credentials (should redirect to dashboard)
3. Verify JWT tokens are attached to API requests
4. Test session expiration handling

## Troubleshooting

### Common Issues
- **401 Errors**: Verify JWT token is correctly attached to requests
- **CORS Issues**: Ensure backend allows requests from frontend origin
- **Session Issues**: Check that BETTER_AUTH_URL matches backend URL
- **Environment Variables**: Verify all required environment variables are set

### Debugging Tips
- Enable detailed logging in API client to inspect request headers
- Use browser dev tools to verify JWT token presence
- Check network tab for authentication-related requests