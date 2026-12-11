import fs from 'node:fs'
import path from 'node:path'

const DIST = path.resolve(process.cwd(), 'docs/.vitepress/dist')
const IS_INDEXABLE = process.env.INDEXABLE !== 'false'

function walkHtml(dir, base = dir) {
  const out = []
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, e.name)
    if (e.isDirectory()) {
      if (e.name === 'pagefind' || e.name === 'assets') continue
      out.push(...walkHtml(full, base))
    } else if (e.name.endsWith('.html')) {
      out.push(full)
    }
  }
  return out
}

function main() {
  if (!fs.existsSync(DIST)) throw new Error('dist directory missing — run npm run build first')

  const htmlFiles = walkHtml(DIST)
  const issues = []

  for (const file of htmlFiles) {
    const rel = path.relative(DIST, file).replace(/\\/g, '/')
    const html = fs.readFileSync(file, 'utf-8')
    const is404 = rel === '404.html'
    const isSearch = rel === 'search/index.html'

    if (!/<title>[^<]+<\/title>/i.test(html)) {
      issues.push({ level: 'P0', file: rel, msg: 'Missing <title>' })
    }
    if (!is404) {
      const h1Count = (html.match(/<h1[\s>]/gi) || []).length
      if (h1Count !== 1) {
        issues.push({ level: 'P1', file: rel, msg: `Expected 1 <h1>, found ${h1Count}` })
      }
      if (!/<meta\s+name="description"\s+content="[^"]+"/i.test(html)) {
        issues.push({ level: 'P1', file: rel, msg: 'Missing meta description' })
      }
    }
    if (!/<link\s+rel="canonical"\s+href="https:\/\/jichangc\.homes\//i.test(html)) {
      issues.push({ level: 'P0', file: rel, msg: 'Missing or invalid canonical URL' })
    }

    // Indexability check
    const expectNoindex = !IS_INDEXABLE || is404 || isSearch
    const hasNoindex = /<meta\s+name="robots"\s+content="noindex,\s*nofollow"/i.test(html)
    const hasIndex = /<meta\s+name="robots"\s+content="index,\s*follow"/i.test(html)
    if (expectNoindex && !hasNoindex) {
      issues.push({ level: 'P0', file: rel, msg: 'Expected noindex, nofollow meta tag missing' })
    }
    if (!expectNoindex && !hasIndex) {
      issues.push({ level: 'P0', file: rel, msg: 'Expected index, follow meta tag missing' })
    }

    // Check duplicate H2 within main article
    const h2Matches = [...html.matchAll(/<h2[^>]*>(.*?)<\/h2>/gis)].map(m =>
      m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim()
    )
    const seenH2 = new Set()
    for (const h2 of h2Matches) {
      if (h2 && seenH2.has(h2)) {
        issues.push({ level: 'P1', file: rel, msg: `Duplicate <h2>: ${h2}` })
      }
      seenH2.add(h2)
    }

    // Check unparsed ** bold markers in rendered prose (outside script/style)
    const bodyOnly = html.replace(/<script[\s\S]*?<\/script>/gi, '').replace(/<style[\s\S]*?<\/style>/gi, '')
    if (/\*\*[^*<>\n]{2,40}\*\*/.test(bodyOnly)) {
      issues.push({ level: 'P1', file: rel, msg: 'Unparsed ** markdown marker detected in HTML' })
    }
  }

  // Check robots.txt, sitemap.xml, rss.xml, pagefind, _headers, .htaccess
  const robots = fs.readFileSync(path.join(DIST, 'robots.txt'), 'utf-8')
  if (!IS_INDEXABLE && !robots.includes('Disallow: /')) {
    issues.push({ level: 'P0', file: 'robots.txt', msg: 'Dev build robots.txt must Disallow: /' })
  }
  const sitemap = fs.readFileSync(path.join(DIST, 'sitemap.xml'), 'utf-8')
  if (!sitemap.includes('<urlset') || sitemap.includes('/404.html') || sitemap.includes('/search/')) {
    issues.push({ level: 'P0', file: 'sitemap.xml', msg: 'Invalid sitemap or contains 404/search' })
  }
  const sitemapUrls = (sitemap.match(/<loc>/g) || []).length
  if (!fs.existsSync(path.join(DIST, 'rss.xml'))) {
    issues.push({ level: 'P1', file: 'rss.xml', msg: 'Missing rss.xml' })
  }
  if (!fs.existsSync(path.join(DIST, '_headers'))) {
    issues.push({ level: 'P1', file: '_headers', msg: 'Missing Cloudflare _headers' })
  }
  if (!fs.existsSync(path.join(DIST, '.htaccess'))) {
    issues.push({ level: 'P1', file: '.htaccess', msg: 'Missing Apache .htaccess' })
  }
  if (!fs.existsSync(path.join(DIST, 'pagefind/pagefind.js'))) {
    issues.push({ level: 'P0', file: 'pagefind/pagefind.js', msg: 'Missing Pagefind search bundle' })
  }

  const p0 = issues.filter(i => i.level === 'P0')
  const p1 = issues.filter(i => i.level === 'P1')
  console.log(`verify-seo scanned ${htmlFiles.length} HTML files, ${sitemapUrls} sitemap URLs. Issues: P0=${p0.length}, P1=${p1.length}`)
  if (issues.length) {
    console.log(JSON.stringify(issues, null, 2))
  }
  if (p0.length > 0) {
    process.exit(1)
  }
}

main()
