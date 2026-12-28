import { PageLayout, SharedLayout } from "./quartz/cfg"
import * as Component from "./quartz/components"

export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [],
  afterBody: [],
  footer: Component.Footer({ links: { "Код і рисунки на GitHub": "https://github.com/MaksymSokolnytskyi/math-atlas" } }),
}
const explorer = Component.Explorer({
  title: "Зміст",
  folderClickBehavior: "collapse",
  sortFn: (a, b) => {
    // runs in the browser from its source text, so no named inner functions here
    const order = ["analysis", "algebra", "ode", "complex", "concepts", "progress", "glossary"]
    const i = order.indexOf(a.slugSegment)
    const j = order.indexOf(b.slugSegment)
    if (i >= 0 && j >= 0) return i - j
    const numbered = /^([a-z]{2}\.)?\d\d/
    const s = numbered.test(a.slugSegment) ? a.slugSegment : a.displayName
    const t = numbered.test(b.slugSegment) ? b.slugSegment : b.displayName
    return s.localeCompare(t, "uk", { numeric: true })
  },
})
const left = [
  Component.PageTitle(),
  Component.MobileOnly(Component.Spacer()),
  Component.Flex({ components: [{ Component: Component.Search(), grow: true }, { Component: Component.Darkmode() }] }),
  explorer,
]
export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    Component.ConditionalRender({ component: Component.Breadcrumbs({ rootName: "Атлас" }), condition: (p) => p.fileData.slug !== "index" }),
    Component.ArticleTitle(),
  ],
  left,
  right: [Component.DesktopOnly(Component.TableOfContents()), Component.Backlinks()],
}
export const defaultListPageLayout: PageLayout = { beforeBody: [Component.Breadcrumbs({ rootName: "Атлас" }), Component.ArticleTitle()], left, right: [] }
