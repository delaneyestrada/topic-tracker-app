import { fileURLToPath, URL } from "node:url";
import { resolve } from "path";
import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";
import vueDevTools from "vite-plugin-vue-devtools";

/** @type {import('vite').UserConfig} */
export default defineConfig({
  plugins: [vue(), vueDevTools()],
  resolve: {
    alias: {
      "@": fileURLToPath(new URL("./src", import.meta.url)),
    },
  },
  build: {
    rollupOptions: {
      input: {
        main: resolve("./src/main.js"),
      },
      output: {
        dir: "../<your_django_app_dir>/static/vue/",
        entryFileNames: "[name].js",
      },
    },
  },
});
