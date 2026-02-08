# Port Management Guide

## Problem Solved
Fixed the "EADDRINUSE: address already in use :::3000" error that prevents the Next.js frontend from starting.

## Solution Overview

### 1. **Environment-based Port Configuration**
   - Next.js automatically reads the `PORT` environment variable
   - Default port is set in `.env.local`
   - Can be overridden without code changes

### 2. **Automatic Port Cleanup**
   - `kill-port.js` script automatically kills processes using specific ports
   - Works cross-platform (Windows, macOS, Linux)
   - Integrated into npm scripts for convenience

### 3. **Developer-friendly Scripts**
   - `npm run dev` - Start development server (may fail if port is busy)
   - `npm run dev:clean` - Kill port 3000 and start dev server
   - `npm run kill-port [port]` - Kill specific port (default: 3000)

## Configuration Files

### `.env.local`
```env
PORT=3000
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
BETTER_AUTH_URL=http://localhost:8000
BETTER_AUTH_SECRET=ZkqAFYScOvbLk1HYKVqN738UNCkUpzEY
```

### `package.json` (relevant scripts)
```json
{
  "scripts": {
    "dev": "next dev",
    "dev:clean": "node kill-port.js 3000 && next dev",
    "kill-port": "node kill-port.js"
  }
}
```

## Usage

### Quick Start
```bash
# Start development server (recommended)
npm run dev:clean

# Or if you know port is free
npm run dev
```

### Change Port
Edit `.env.local`:
```env
PORT=3001
```

Then restart the dev server.

### Kill Specific Port
```bash
# Kill port 3000 (default)
npm run kill-port

# Kill custom port
npm run kill-port 8080
```

### Override Port Temporarily (Windows PowerShell)
```powershell
$env:PORT=3001; npm run dev
```

### Override Port Temporarily (Unix/macOS)
```bash
PORT=3001 npm run dev
```

## How It Works

1. **Next.js reads PORT from environment**
   - Checks process.env.PORT first
   - Falls back to .env.local
   - Defaults to 3000 if not set

2. **kill-port.js handles cleanup**
   - Detects operating system
   - Finds processes using the port
   - Terminates them gracefully
   - Confirms success/failure

3. **No external dependencies**
   - Uses Node.js built-in `child_process`
   - Uses native OS commands (netstat, taskkill, lsof)
   - No need for additional npm packages

## Troubleshooting

### Port still in use after kill-port?
```bash
# Windows: Check what's using the port
netstat -ano | findstr :3000

# Then manually kill the PID
taskkill //F //PID <PID>
```

### Want to use a different port permanently?
1. Edit `.env.local` and set `PORT=3001`
2. Update `NEXT_PUBLIC_API_BASE_URL` if needed
3. Restart the dev server

### Frontend can't connect to backend?
- Ensure backend is running on port 8000
- Check `NEXT_PUBLIC_API_BASE_URL` in `.env.local`
- Verify CORS settings in backend allow your frontend port

## Benefits

✅ **No manual port killing** - `npm run dev:clean` handles everything
✅ **Cross-platform** - Works on Windows, macOS, Linux
✅ **No global tools** - Everything uses built-in Node.js
✅ **Configurable** - Easy to change ports via environment variables
✅ **Developer-friendly** - Clear error messages and convenience scripts
✅ **Zero dependencies** - No extra npm packages needed

## Next.js Port Priority

Next.js checks ports in this order:
1. `process.env.PORT` (runtime environment variable)
2. `PORT` in `.env.local` (local environment file)
3. Port flag in command (e.g., `next dev -p 3000`)
4. Default: `3000`

## Best Practices

- Use `npm run dev:clean` for daily development
- Keep `.env.local` in `.gitignore`
- Document custom ports in team README
- Use consistent ports across team members
- Keep `kill-port.js` for emergency port cleanup

## Integration with CI/CD

For production builds, the PORT environment variable should be set by your hosting platform (Vercel, AWS, etc.). This solution focuses on local development convenience.
