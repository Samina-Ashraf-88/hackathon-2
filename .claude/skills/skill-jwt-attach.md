# JWT Attach Skill

## Description
Ensures JWT token handling is correct (frontend attach + backend verify + user_id match).

## When to Use
Any change to auth endpoints, API client, or protected routes.

## Core Capability
Check header extraction, PyJWT decode/verify, user_id filtering in queries.

## Success Criteria
No 401/403 leaks, user isolation enforced.

## Usage Example
Apply jwt-attach to verify token attachment in frontend/lib/api.ts and backend verification.