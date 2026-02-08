import { NextRequest, NextResponse } from 'next/server';

// This middleware protects all routes under /dashboard
export function middleware(request: NextRequest) {
  // In a real implementation, this would check for valid session/JWT
  // For now, we'll implement basic protection for protected routes
  const isAuthenticated = checkAuth(request);

  if (request.nextUrl.pathname.startsWith('/dashboard') && !isAuthenticated) {
    return NextResponse.redirect(new URL('/auth/signin', request.url));
  }

  return NextResponse.next();
}

function checkAuth(request: NextRequest): boolean {
  // Placeholder - in real implementation, would check JWT token from cookies/headers
  const token = request.cookies.get('auth-token'); // or however token is stored
  return !!token; // Return true if token exists and is valid
}

// Apply middleware to protected routes
export const config = {
  matcher: ['/dashboard/:path*', '/api/:path*'],
};