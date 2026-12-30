// @ts-check
import { defineConfig } from "astro/config";
import { satteri } from "@astrojs/markdown-satteri";
import starlight from "@astrojs/starlight";
import starlightImageZoom from "starlight-image-zoom";
import { codeLineBreaks, japaneseLineBreaks } from "./src/plugins/line-breaks.mjs";

// Published with GitHub Pages at https://7rikazhexde.github.io/pyrecslot/
export default defineConfig({
  site: "https://7rikazhexde.github.io",
  base: "/pyrecslot",
  redirects: {
    "/getting-started/requirements": "/pyrecslot/getting-started/overview/",
    "/ja/getting-started/requirements": "/pyrecslot/ja/getting-started/overview/",
    "/reference/privacy": "/pyrecslot/reference/privacy-policy/",
    "/ja/reference/privacy": "/pyrecslot/ja/reference/privacy-policy/",
  },
  markdown: { processor: satteri({ hastPlugins: [codeLineBreaks, japaneseLineBreaks] }) },
  integrations: [
    starlight({
      title: "pyrecslot",
      // Click an image (a screenshot) to see it full size.
      plugins: [starlightImageZoom()],
      components: {
        // Adds the privacy links, the consent banner and the analytics behind it.
        Footer: "./src/components/Footer.astro",
        // Adds the day of the last change to every page.
        MarkdownContent: "./src/components/MarkdownContent.astro",
      },
      description:
        "Schedule screen recordings on Windows, macOS and Linux, then crop and resize them.",
      logo: { src: "./src/assets/pyrecslot.png" },
      favicon: "/favicon.ico",
      customCss: [
        "./src/styles/tables.css",
        "./src/styles/images.css",
        "./src/styles/japanese.css",
      ],
      social: [
        { icon: "github", label: "GitHub", href: "https://github.com/7rikazhexde/pyrecslot" },
      ],
      editLink: {
        baseUrl: "https://github.com/7rikazhexde/pyrecslot/edit/main/docs/",
      },
      defaultLocale: "root",
      locales: {
        root: { label: "English", lang: "en" },
        ja: { label: "日本語", lang: "ja" },
      },
      sidebar: [
        {
          label: "Getting started",
          translations: { ja: "はじめに" },
          items: [
            { slug: "getting-started/overview" },
            { slug: "getting-started/installation" },
            { slug: "getting-started/recorders" },
          ],
        },
        {
          label: "GUI",
          items: [
            { slug: "gui/overview" },
            { slug: "gui/several-recordings" },
            { slug: "gui/crop-and-resize" },
            { slug: "gui/log" },
          ],
        },
        {
          label: "CLI",
          items: [
            { slug: "cli/run" },
            { slug: "cli/stop-and-status" },
            { slug: "cli/show" },
            { slug: "cli/crop-and-resize" },
            { slug: "cli/detect-crop" },
          ],
        },
        {
          label: "Settings",
          translations: { ja: "設定" },
          items: [
            { slug: "settings/recording-folder" },
            { slug: "settings/config-file" },
            { slug: "settings/notifications" },
            { slug: "settings/discord-status" },
          ],
        },
        {
          label: "Reference",
          translations: { ja: "リファレンス" },
          items: [
            { slug: "reference/notes" },
            { slug: "reference/troubleshooting" },
            { slug: "reference/bug-report" },
            { slug: "reference/development" },
            { slug: "reference/contributing" },
            { slug: "reference/privacy-policy" },
          ],
        },
      ],
    }),
  ],
});
