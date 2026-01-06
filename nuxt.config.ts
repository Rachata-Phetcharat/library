// https://nuxt.com/docs/api/configuration/nuxt-config
import tailwindcss from "@tailwindcss/vite";

export default defineNuxtConfig({
  compatibilityDate: "2025-07-15",
  devtools: { enabled: true },

  css: ["./app/assets/css/main.css"],
  vite: {
    plugins: [tailwindcss()],
  },
  modules: [
    "@nuxt/content",
    "@nuxt/eslint",
    "@nuxt/hints",
    "@nuxt/image",
    "@nuxt/scripts",
    "@nuxt/test-utils",
    "@nuxt/ui",
  ],
  runtimeConfig: {
    public: {
      apiBase: "", // Nuxt จะดึงค่าจาก NUXT_PUBLIC_API_BASE มาใส่ให้เองอัตโนมัติ
    },
  },
  ui: {
    colorMode: false,
  },
});
