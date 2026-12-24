import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
export default defineConfig({
  base: '/onsite/',
  plugins: [vue()],
  build: { emptyOutDir: true },
  server: { port: 5174, strictPort: true, proxy: {
    '/onsite/api/': { target: 'http://127.0.0.1:8001', rewrite: p => p.replace(/^\/onsite/, '') }
  } }
})
