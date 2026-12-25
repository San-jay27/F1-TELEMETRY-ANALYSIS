import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  build: {
    chunkSizeWarningLimit: 1600,
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('plotly.js-dist-min')) return 'plotly';
          if (id.includes('node_modules/react/') || id.includes('node_modules/react-dom/') || id.includes('node_modules/react-router-dom/')) return 'reactVendor';
          if (id.includes('node_modules/@tanstack/react-query')) return 'queryVendor';
          if (id.includes('node_modules/framer-motion')) return 'framerMotion';
          if (id.includes('node_modules/lucide-react')) return 'lucide';
        },
      },
    },
  },
})
