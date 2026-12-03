import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      '/api': {
        // 127.0.0.1, not localhost: uvicorn listens on IPv4 by default and
        // "localhost" can resolve to IPv6 (::1) first, giving ECONNREFUSED.
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
      }
    }
  }
})
