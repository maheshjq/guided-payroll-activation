import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Adapted under ref-raa-demo GOV-001 AUTH-059 from Task 16 ui/vite.config.ts (commit 26ebe131).
//
// Local dev proxy: browser calls `/api/*` on Vite (port 5173), Vite
// forwards to FastAPI (port 8000) on the loopback address. The dev server
// itself binds to 127.0.0.1 only: local machine, no exposure beyond it
// (ref-raa-demo CLAUDE.md §10 (b)). FastAPI still ships a scoped CORS policy; see
// api/main.py.
export default defineConfig({
  plugins: [react()],
  server: {
    host: '127.0.0.1',
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: false,
      },
    },
  },
});
