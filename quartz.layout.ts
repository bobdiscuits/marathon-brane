import { PageLayout, SharedLayout } from "./quartz/cfg"
import * as Component from "./quartz/components"
import PilotFilm from "./quartz/components/PilotFilm"
import type { QuartzComponentProps } from "./quartz/components/types"

function isReaderPage({ fileData }: QuartzComponentProps): boolean {
  return fileData.slug === "index" || fileData.slug?.startsWith("Brane/") === true
}

const standardPage = (props: QuartzComponentProps) => !isReaderPage(props)

// components shared across all pages
export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [],
  afterBody: [
    PilotFilm,
    Component.ConditionalRender({ component: Component.ContentMeta(), condition: isReaderPage }),
    Component.ConditionalRender({ component: Component.TagList(), condition: isReaderPage }),
  ],
  footer: Component.Footer({
    links: {
      "Project repository": "https://github.com/bobdiscuits/marathon-brane",
      "Source leads": "https://github.com/bobdiscuits/marathon-brane/issues",
    },
  }),
}

// components for pages that display a single page (e.g. a single note)
export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    Component.ConditionalRender({
      component: Component.Breadcrumbs(),
      condition: (page) => page.fileData.slug !== "index",
    }),
    // The vault home and Brane notes supply their own title above the introduction.
    Component.ConditionalRender({ component: Component.ArticleTitle(), condition: standardPage }),
    Component.ConditionalRender({ component: Component.ContentMeta(), condition: standardPage }),
    Component.ConditionalRender({ component: Component.TagList(), condition: standardPage }),
  ],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
        { Component: Component.ReaderMode() },
      ],
    }),
    Component.Explorer(),
  ],
  right: [
    Component.Graph(),
    Component.DesktopOnly(Component.TableOfContents()),
    Component.Backlinks(),
  ],
}

// components for pages that display lists of pages  (e.g. tags or folders)
export const defaultListPageLayout: PageLayout = {
  beforeBody: [Component.Breadcrumbs(), Component.ArticleTitle(), Component.ContentMeta()],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
      ],
    }),
    Component.Explorer(),
  ],
  right: [],
}
