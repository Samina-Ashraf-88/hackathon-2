#!/usr/bin/env node

/**
 * Kill process running on a specific port
 * Usage: node kill-port.js <port>
 * Example: node kill-port.js 3000
 */

const { execSync } = require('child_process');

const port = process.argv[2] || '3000';

try {
  if (process.platform === 'win32') {
    // Windows
    try {
      const output = execSync(`netstat -ano | findstr :${port}`, { encoding: 'utf8' });
      const lines = output.split('\n').filter(line => line.trim());

      if (lines.length === 0) {
        console.log(`✓ Port ${port} is already free`);
        process.exit(0);
      }

      const pids = new Set();
      lines.forEach(line => {
        const parts = line.trim().split(/\s+/);
        const pid = parts[parts.length - 1];
        if (pid && !isNaN(pid)) {
          pids.add(pid);
        }
      });

      pids.forEach(pid => {
        try {
          execSync(`taskkill //F //PID ${pid}`, { stdio: 'ignore' });
          console.log(`✓ Killed process ${pid} on port ${port}`);
        } catch (err) {
          console.log(`✗ Failed to kill process ${pid}`);
        }
      });
    } catch (err) {
      console.log(`✓ Port ${port} is already free`);
    }
  } else {
    // Unix-like (macOS, Linux)
    try {
      const pid = execSync(`lsof -ti:${port}`, { encoding: 'utf8' }).trim();
      if (pid) {
        execSync(`kill -9 ${pid}`);
        console.log(`✓ Killed process ${pid} on port ${port}`);
      } else {
        console.log(`✓ Port ${port} is already free`);
      }
    } catch (err) {
      console.log(`✓ Port ${port} is already free`);
    }
  }
} catch (error) {
  console.error(`✗ Error: ${error.message}`);
  process.exit(1);
}
