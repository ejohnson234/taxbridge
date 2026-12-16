import { defineConfig } from "vite";

export default defineConfig({
  root: "frontend",
  server: {
    host: "0.0.0.0",
    port: 5173,
    strictPort: true,
    allowedHosts: process.env.CODEX_PREVIEW_HOST
      ? [process.env.CODEX_PREVIEW_HOST]
      : [],
    fs: { allow: ["."] },
    proxy: { "/api": process.env.API_PROXY_TARGET || "http://127.0.0.1:8000" },
  },
});
