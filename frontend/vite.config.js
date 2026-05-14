import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue(), {
    name: 'custom-title',
    transformIndexHtml(html) {
      return html.replace(/<title>.*?<\/title>/g, '<title>天工大今天吃什么</title>')
    }
  }],
  server: {
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, '')
      }
    }
  }
})
