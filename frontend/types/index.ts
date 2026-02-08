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

export interface TaskFormData {
  title: string;
  description?: string;
}