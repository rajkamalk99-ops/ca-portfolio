import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { resolve } from 'node:path';

const outDir = resolve(import.meta.dirname, '../app/static');

export default defineConfig({
  plugins: [react()],
  build: {
    // Compiled UI is served by FastAPI straight from app/static.
    outDir,
    emptyOutDir: true,
    rollupOptions: {
      input: {
        main: resolve(import.meta.dirname, 'index.html'),
        admin: resolve(import.meta.dirname, 'admin.html'),
      },
    },
  },
  server: {
    port: 5173,
    // `npm run dev` talks to the FastAPI backend on :8000.
    proxy: {
      '/api': 'http://127.0.0.1:8000',
    },
  },
});
