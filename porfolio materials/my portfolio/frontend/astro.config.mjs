// @ts-check
import { defineConfig } from "astro/config";
import tailwind from "@astrojs/tailwind";

import react from "@astrojs/react";

const isVercel = Boolean(process.env.VERCEL);
const productionUrl =
  process.env.VERCEL_PROJECT_PRODUCTION_URL ||
  "ghayas11.github.io";

// https://astro.build/config
export default defineConfig({
  site: `https://${productionUrl}`,
  base: isVercel ? "/" : "/fde-course",
  integrations: [tailwind(), react()],
  vite: {
    resolve: {
      alias: {
        "@": "/src",
        "@components": "/src/components",
      },
    },
  },
  output: "static",
  build: {
    inlineStylesheets: "auto",
  },
  server: {
    host: true,
    port: 4321,
  },
});
