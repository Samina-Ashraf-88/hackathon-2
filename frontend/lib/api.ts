import { getAuthToken } from '@/lib/auth'; // Better Auth session management

class ApiClient {
  private baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";

  private async request(endpoint: string, options: RequestInit = {}) {
    const token = await getAuthToken(); // Get current JWT token

    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      ...options,
      headers: {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${token}`,
        ...options.headers,
      },
    });

    if (response.status === 401) {
      // Handle 401 by redirecting to login
      // Note: This might need to be handled differently in Next.js App Router
      if (typeof window !== 'undefined') {
        window.location.href = "/auth/signin";
      }
      throw new Error('Unauthorized: Please log in again');
    }

    if (!response.ok) {
      throw new Error(`API request failed: ${response.statusText}`);
    }

    return response.json();
  }

  // Task management methods with loading states and error handling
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

  async updateTask(userId: string, taskId: string, taskData: { title?: string; description?: string }) {
    return this.request(`/api/${userId}/tasks/${taskId}`, {
      method: "PUT",
      body: JSON.stringify(taskData),
    });
  }

  async deleteTask(userId: string, taskId: string) {
    return this.request(`/api/${userId}/tasks/${taskId}`, {
      method: "DELETE",
    });
  }

  async toggleTaskCompletion(userId: string, taskId: string, completed: boolean) {
    return this.request(`/api/${userId}/tasks/${taskId}/complete`, {
      method: "PATCH",
      body: JSON.stringify({ completed }),
    });
  }

  // Additional helper methods can be added here
}

export const api = new ApiClient();