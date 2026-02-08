// Authentication client with backend integration

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

export interface Session {
  user: {
    id: string;
    email: string;
    name: string;
  };
  token: string;
}

interface SignInParams {
  email: string;
  password: string;
  callbackURL: string;
}

interface SignUpParams {
  email: string;
  password: string;
  name: string;
  callbackURL: string;
}

interface AuthResponse {
  token: string;
  user: {
    id: string;
    email: string;
    name: string;
  };
}

class AuthClient {
  async signIn(params: SignInParams) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/auth/signin`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          email: params.email,
          password: params.password,
        }),
      });

      if (!response.ok) {
        const error = await response.json();
        return { error: { message: error.detail || 'Sign in failed' } };
      }

      const data: AuthResponse = await response.json();

      // Store session in localStorage
      const session: Session = {
        user: data.user,
        token: data.token,
      };
      localStorage.setItem('auth-session', JSON.stringify(session));

      // Redirect to callback URL
      window.location.href = params.callbackURL;

      return { error: null };
    } catch (error) {
      console.error('Sign in error:', error);
      return { error: { message: 'Network error. Please try again.' } };
    }
  }

  async signUp(params: SignUpParams) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/auth/signup`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          email: params.email,
          password: params.password,
          name: params.name,
        }),
      });

      if (!response.ok) {
        const error = await response.json();
        return { error: { message: error.detail || 'Sign up failed' } };
      }

      const data: AuthResponse = await response.json();

      // Store session in localStorage
      const session: Session = {
        user: data.user,
        token: data.token,
      };
      localStorage.setItem('auth-session', JSON.stringify(session));

      // Redirect to callback URL
      window.location.href = params.callbackURL;

      return { error: null };
    } catch (error) {
      console.error('Sign up error:', error);
      return { error: { message: 'Network error. Please try again.' } };
    }
  }

  async getSession(): Promise<Session | null> {
    try {
      // Retrieve session from localStorage
      const sessionStr = localStorage.getItem('auth-session');
      if (sessionStr) {
        return JSON.parse(sessionStr) as Session;
      }
      return null;
    } catch (error) {
      console.error('Get session error:', error);
      return null;
    }
  }

  async signOut() {
    localStorage.removeItem('auth-session');
    window.location.href = '/';
  }
}

export const auth = new AuthClient();

// Helper function to get session token
export async function getAuthToken(): Promise<string | null> {
  try {
    const session = await auth.getSession();
    return session?.token || null;
  } catch (error) {
    console.error("Error getting auth token:", error);
    return null;
  }
}