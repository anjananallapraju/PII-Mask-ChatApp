import { defineConfig } from "vite"
import react from "@vitejs/plugin-react"

export default defineConfig({
  plugins: [react()],
  server: {
    // Proxy API requests from frontend to backend
    proxy: {
      "/api": {
        target: "http://localhost:8000", // FastAPI Backend URL
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ""),
      },
    },
  },
})