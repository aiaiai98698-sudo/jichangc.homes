import fs from 'node:fs'
import path from 'node:path'

const DIST = path.resolve(process.cwd(), process.env.DIST_DIR || 'docs/.vitepress/dist')
const SITE_URL = 'https://jichangc.homes'
const IS_INDEXABLE = process.env.INDEXABLE !== 'false'
const HISTORICAL_SLUGS = new Set(['yuzoucloud', 'lingdongcloud', 'wavenet', 'edgenova'])

function walkHtmlFiles(dir, base = dir) {
  const results = []
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name)
    if (entry.isDirectory()) {
      if (entry.name === 'pagefind' || entry.name === 'assets') continue
      results.push(...walkHtmlFiles(full, base))
    } else if (entry.name.endsWith('.html')) {
      results.push(path.relative(base, full))
    }
  }
  return results
}

function relToRoute(rel) {
  const norm = rel.replace(/\\/g, '/')
  if (norm === 'index.html') return '/'
  if (norm === '404.html') return '/404.html'
  if (norm.endsWith('/index.html')) {
    return '/' + norm.slice(0, -'index.html'.length)
  }
  return '/' + norm.replace(/\.html$/, '') + '/'
}

function getLastmodForRoute(route) {
  for (const slug of HISTORICAL_SLUGS) {
    if (route === `/brands/${slug}/`) return '2026-08-09'
  }
  const mdPath = route === '/'
    ? path.resolve(process.cwd(), 'docs/index.md')
    : path.resolve(process.cwd(), 'docs', route.replace(/^\/|\/$/g, ''), 'index.md')
  try {
    if (fs.existsSync(mdPath)) {
      const head = fs.readFileSync(mdPath, 'utf-8').slice(0, 1200)
      const m = head.match(/^dateModified:\s*["']?(\d{4}-\d{2}-\d{2})["']?/m)
      if (m) return m[1]
    }
  } catch {
    // Fallback below
  }
  if (route === '/evidence/') return '2026-08-11'
  if (route === '/prices/history/') return '2026-08-09'
  return '2026-12-11'
}

function escapeXml(s) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
}

function main() {
  if (!fs.existsSync(DIST)) {
    throw new Error(`Dist directory not found: ${DIST}`)
  }

  const htmlFiles = walkHtmlFiles(DIST)
  const publicRoutes = []

  for (const rel of htmlFiles) {
    const route = relToRoute(rel)
    if (route === '/404.html' || route === '/search/') continue
    publicRoutes.push(route)
  }
  publicRoutes.sort()

  // 1. robots.txt (avoid Disallow on /search/ in prod so crawlers can read its meta noindex, nofollow)
  const robotsTxt = IS_INDEXABLE
    ? `User-agent: *\nAllow: /\n\nSitemap: ${SITE_URL}/sitemap.xml\n`
    : `User-agent: *\nDisallow: /\n`
  fs.writeFileSync(path.join(DIST, 'robots.txt'), robotsTxt, 'utf-8')

  // 2. sitemap.xml (production candidate URLs, excluding 404 and /search/)
  const urlItems = publicRoutes.map(r => {
    const lastmod = getLastmodForRoute(r)
    return `  <url>\n    <loc>${escapeXml(SITE_URL + r)}</loc>\n    <lastmod>${lastmod}</lastmod>\n  </url>`
  })
  const sitemapXml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urlItems.join('\n')}\n</urlset>\n`
  fs.writeFileSync(path.join(DIST, 'sitemap.xml'), sitemapXml, 'utf-8')

  // 3. rss.xml
  const brands = JSON.parse(fs.readFileSync(path.resolve(process.cwd(), 'data/brands.json'), 'utf-8'))
  const rssItems = brands.slice(0, 15).map(b => `    <item>
      <title>${escapeXml(b.name + ' 机场品牌档案与价格核查')}</title>
      <link>${SITE_URL}${b.canonicalUrl}</link>
      <guid>${SITE_URL}${b.canonicalUrl}</guid>
      <pubDate>Fri, 11 Dec 2026 00:00:00 +0800</pubDate>
      <description>${escapeXml(b.seoDescription || b.researchFocus)}</description>
    </item>`)
  const rssXml = `<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n  <channel>\n    <title>查机场 ChaJichang｜品牌档案与事实研究</title>\n    <link>${SITE_URL}/</link>\n    <description>中文机场品牌查询、套餐价格核对与事实溯源研究门户</description>\n    <language>zh-CN</language>\n${rssItems.join('\n')}\n  </channel>\n</rss>\n`
  fs.writeFileSync(path.join(DIST, 'rss.xml'), rssXml, 'utf-8')

  // 4. Cloudflare Pages _headers & _redirects
  const headersLines = [
    '/*',
    '  X-Frame-Options: SAMEORIGIN',
    '  X-Content-Type-Options: nosniff',
    '  Referrer-Policy: strict-origin-when-cross-origin',
    '  Permissions-Policy: camera=(), microphone=(), geolocation=()',
  ]
  if (!IS_INDEXABLE) {
    headersLines.push('  X-Robots-Tag: noindex, nofollow')
  }
  headersLines.push(
    '',
    '/404.html',
    '  X-Robots-Tag: noindex, nofollow',
    '',
    '/search/*',
    '  X-Robots-Tag: noindex, nofollow',
    '  Cache-Control: public, max-age=300',
    '',
    '/robots.txt',
    '  Content-Type: text/plain; charset=utf-8',
    '  Cache-Control: public, max-age=300, must-revalidate',
    '',
    '/sitemap.xml',
    '  Content-Type: application/xml; charset=utf-8',
    '  Cache-Control: public, max-age=0, must-revalidate',
    '',
    '/rss.xml',
    '  Content-Type: application/xml; charset=utf-8',
    '  Cache-Control: public, max-age=0, must-revalidate',
    '',
    '/assets/*',
    '  Cache-Control: public, max-age=31536000, immutable',
    '',
    '/brand/*',
    '  Cache-Control: public, max-age=2592000',
    '',
    '/evidence/*',
    '  Cache-Control: public, max-age=2592000',
    ''
  )
  fs.writeFileSync(path.join(DIST, '_headers'), headersLines.join('\n'), 'utf-8')

  const redirects = `/brands /archive/ 301\n/brands/ /archive/ 301\n`
  fs.writeFileSync(path.join(DIST, '_redirects'), redirects, 'utf-8')

  // 5. Optional IndexNow ownership key file (zero-placeholder: only written when INDEXABLE=true & valid INDEXNOW_KEY set)
  const indexNowKey = (process.env.INDEXNOW_KEY || '').trim()
  if (IS_INDEXABLE && /^[a-zA-Z0-9-]{8,128}$/.test(indexNowKey) && !/placeholder|example|your[_-]|xxx|todo|changeme/i.test(indexNowKey)) {
    fs.writeFileSync(path.join(DIST, `${indexNowKey}.txt`), `${indexNowKey}\n`, 'utf-8')
  }

  // 6. Copy Apache dev or prod .htaccess into dist for Apache-ready candidate preview
  const apacheSrc = path.resolve(process.cwd(), IS_INDEXABLE ? 'deployment/apache/.htaccess.prod' : 'deployment/apache/.htaccess.dev')
  if (fs.existsSync(apacheSrc)) {
    fs.copyFileSync(apacheSrc, path.join(DIST, '.htaccess'))
  }

  console.log(`Postbuild complete: indexable=${IS_INDEXABLE}, sitemapUrls=${publicRoutes.length}`)
}

main()
