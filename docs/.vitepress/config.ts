import { defineConfigWithTheme } from 'vitepress'
import type { DefaultTheme, HeadConfig } from 'vitepress'
import fs from 'node:fs'
import path from 'node:path'

interface ChaThemeConfig extends DefaultTheme.Config {
  indexable: boolean
  siteUrl: string
}

const SITE_URL = 'https://jichangc.homes'
const SITE_NAME = '查机场'
const IS_INDEXABLE = process.env.INDEXABLE !== 'false'

function readEnvToken(name: string): string {
  const val = (process.env[name] || '').trim()
  if (!val || /placeholder|example|your[_-]|xxx|todo|changeme/i.test(val)) return ''
  return val
}

const VERIFY_TAGS: HeadConfig[] = [
  ['google-site-verification', readEnvToken('GOOGLE_SITE_VERIFICATION') || readEnvToken('SITE_VERIFY_GOOGLE')],
  ['msvalidate.01', readEnvToken('BING_SITE_VERIFICATION') || readEnvToken('SITE_VERIFY_BING')],
  ['baidu-site-verification', readEnvToken('BAIDU_SITE_VERIFICATION') || readEnvToken('SITE_VERIFY_BAIDU')],
  ['shenma-site-verification', readEnvToken('SHENMA_SITE_VERIFICATION') || readEnvToken('SITE_VERIFY_SHENMA')],
]
  .filter(([, content]) => Boolean(content))
  .map(([name, content]) => ['meta', { name, content }] as HeadConfig)

function normalizeRoute(relativePath: string): string {
  if (relativePath === 'index.md') return '/'
  if (relativePath === '404.md') return '/404.html'
  const clean = relativePath.replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, '')
  const withSlash = clean.startsWith('/') ? clean : `/${clean}`
  return withSlash.endsWith('/') ? withSlash : `${withSlash}/`
}

export default defineConfigWithTheme<ChaThemeConfig>({
  lang: 'zh-CN',
  title: '查机场 ChaJichang',
  description: '查机场是中文机场品牌查询与网络服务研究门户，提供机场推荐、品牌档案、深度评测、套餐价格、线路协议、客户端兼容性、历史资料、事实证据及网络知识。',
  cleanUrls: true,
  lastUpdated: false,
  appearance: false,
  sitemap: undefined,

  vite: {
    resolve: {
      alias: {
        '@data': path.resolve(process.cwd(), 'data'),
      },
    },
    build: {
      rollupOptions: {
        output: {
          manualChunks(id) {
            if (id.includes('/data/facts.json')) return 'data-facts'
            if (id.includes('/data/brands.json') || id.includes('/data/plans.json') || id.includes('/data/price-history.json')) {
              return 'data-brands-plans'
            }
            if (id.includes('/data/')) return 'data-catalogs'
          },
        },
      },
    },
  },

  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/brand/favicon.svg' }],
    ['meta', { name: 'theme-color', content: '#174C48' }],
    ['meta', { property: 'og:site_name', content: '查机场 ChaJichang' }],
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:locale', content: 'zh_CN' }],
    ['meta', { property: 'og:image', content: `${SITE_URL}/brand/og-cover.svg` }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ['meta', { name: 'twitter:image', content: `${SITE_URL}/brand/og-cover.svg` }],
    ...VERIFY_TAGS,
  ],

  themeConfig: {
    siteTitle: '查机场',
    logo: '/brand/logo.svg',
    indexable: IS_INDEXABLE,
    siteUrl: SITE_URL,
  },

  transformPageData(pageData) {
    const route = normalizeRoute(pageData.relativePath)
    const canonical = `${SITE_URL}${route}`
    const fm = pageData.frontmatter || {}
    const is404 = route === '/404.html'
    const isNoindexPage = !IS_INDEXABLE || is404 || route === '/search/' || fm.noindex === true
    const robotsValue = isNoindexPage ? 'noindex, nofollow' : 'index, follow'

    const title = fm.title || pageData.title || SITE_NAME
    const description = fm.description || '查机场（ChaJichang）中文机场品牌查询、套餐价格核对、事实溯源与网络知识研究门户。'

    const head: HeadConfig[] = [
      ['meta', { name: 'robots', content: robotsValue }],
      ['link', { rel: 'canonical', href: canonical }],
      ['meta', { property: 'og:title', content: title }],
      ['meta', { property: 'og:description', content: description }],
      ['meta', { property: 'og:url', content: canonical }],
      ['meta', { name: 'twitter:title', content: title }],
      ['meta', { name: 'twitter:description', content: description }],
    ]

    // Build structured data strictly matching visible page role
    const schemas: Record<string, any>[] = []

    if (route === '/') {
      schemas.push({
        '@context': 'https://schema.org',
        '@type': 'Organization',
        name: '查机场 ChaJichang',
        url: SITE_URL,
        logo: `${SITE_URL}/brand/mark.svg`,
        sameAs: ['https://t.me/XXFF555333'],
      })
      schemas.push({
        '@context': 'https://schema.org',
        '@type': 'WebSite',
        name: '查机场 ChaJichang',
        url: SITE_URL,
        inLanguage: 'zh-CN',
      })
    } else if (!is404) {
      // BreadcrumbList
      const parts = route.split('/').filter(Boolean)
      const crumbs: any[] = [{ '@type': 'ListItem', position: 1, name: '首页', item: `${SITE_URL}/` }]
      let acc = ''
      parts.forEach((seg, idx) => {
        acc += `/${seg}`
        const isLast = idx === parts.length - 1
        const label = isLast ? (fm.breadcrumbTitle || title.split('｜')[0]) : (seg === 'brands' ? '品牌档案' : seg)
        const itemUrl = !isLast && seg === 'brands' ? `${SITE_URL}/archive/` : `${SITE_URL}${acc}/`
        crumbs.push({
          '@type': 'ListItem',
          position: idx + 2,
          name: label,
          item: itemUrl,
        })
      })
      schemas.push({
        '@context': 'https://schema.org',
        '@type': 'BreadcrumbList',
        itemListElement: crumbs,
      })

      const schemaType = fm.schemaType || (route.startsWith('/brands/') && parts.length === 2 ? 'Article' : 'WebPage')
      if (schemaType === 'Article' || schemaType === 'TechArticle') {
        schemas.push({
          '@context': 'https://schema.org',
          '@type': schemaType,
          headline: fm.h1 || title,
          description,
          datePublished: fm.datePublished || '2026-12-11',
          dateModified: fm.dateModified || '2026-12-11',
          mainEntityOfPage: canonical,
          publisher: {
            '@type': 'Organization',
            name: '查机场 ChaJichang',
            url: SITE_URL,
          },
        })
      } else if (schemaType === 'CollectionPage' || schemaType === 'Dataset' || schemaType === 'WebApplication') {
        schemas.push({
          '@context': 'https://schema.org',
          '@type': schemaType,
          name: title,
          description,
          url: canonical,
        })
      }

      // FAQPage schema strictly synced with visible FAQ items declared in frontmatter
      if (fm.faqItems && Array.isArray(fm.faqItems) && fm.faqItems.length > 0) {
        schemas.push({
          '@context': 'https://schema.org',
          '@type': 'FAQPage',
          mainEntity: fm.faqItems.map((q: any) => ({
            '@type': 'Question',
            name: q.q,
            acceptedAnswer: {
              '@type': 'Answer',
              text: q.a,
            },
          })),
        })
      }
    }

    for (const sc of schemas) {
      head.push(['script', { type: 'application/ld+json' }, JSON.stringify(sc)])
    }

    pageData.frontmatter.head = [...(pageData.frontmatter.head || []), ...head]
  },
})
