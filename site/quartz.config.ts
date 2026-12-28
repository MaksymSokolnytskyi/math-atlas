import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

const config: QuartzConfig = {
  configuration: {
    pageTitle: "Атлас математики",
    pageTitleSuffix: "",
    enableSPA: true,
    enablePopovers: true,
    analytics: null,
    locale: "uk-UA",
    baseUrl: "maksymsokolnytskyi.github.io/math-atlas",
    ignorePatterns: [],
    defaultDateType: "modified",
    theme: {
      fontOrigin: "googleFonts",
      cdnCaching: true,
      typography: { title: "Old Standard TT", header: "Old Standard TT", body: "Source Serif 4", code: "IBM Plex Mono" },
      colors: {
        lightMode: {
          light: "#faf8f3", lightgray: "#e6dfcf", gray: "#a89c85", darkgray: "#3a3129", dark: "#2a1d13",
          secondary: "#963424", tertiary: "#4f6976", highlight: "rgba(140,115,84,0.10)", textHighlight: "#f3dfa066",
        },
        darkMode: {
          light: "#1a1714", lightgray: "#3a342c", gray: "#80766a", darkgray: "#d8d0c2", dark: "#efe6d2",
          secondary: "#d98a6c", tertiary: "#8fabb8", highlight: "rgba(239,230,210,0.07)", textHighlight: "#b3904055",
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.SyntaxHighlighting({ theme: { light: "github-light", dark: "github-dark" }, keepBackground: false }),
      Plugin.ObsidianFlavoredMarkdown({ enableInHtmlEmbed: false, parseTags: false, parseArrows: false, highlight: false }),
      Plugin.GitHubFlavoredMarkdown({ enableSmartyPants: false }),
      Plugin.TableOfContents({ maxDepth: 3 }),
      Plugin.CrawlLinks({ markdownLinkResolution: "absolute", prettyLinks: false, lazyLoad: true }),
      Plugin.Description(),
      Plugin.Latex({ renderEngine: "katex", katexOptions: { strict: false, throwOnError: false } }),
    ],
    filters: [],
    emitters: [
      Plugin.ComponentResources(), Plugin.ContentPage(), Plugin.FolderPage(),
      Plugin.ContentIndex({ enableSiteMap: true, enableRSS: false }), Plugin.Static(), Plugin.NotFoundPage(),
    ],
  },
}
export default config
