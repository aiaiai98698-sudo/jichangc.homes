#!/usr/bin/env node
/**
 * Read-only Pre-Launch SEO / GEO / AEO Validator (V6.0)
 * Supports verifying either the default dev preview dist (indexable=false)
 * or an isolated production candidate dist (--dist <path> --indexable true).
 */

import fs from 'node:fs'
import path from 'node:path'

function parseArgs(argv) {
  const args = { dist: process.env.DIST_DIR || 'docs/.vitepress/dist', indexable: process.env.INDEXABLE !== 'false', jsonOut: '' }
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--dist' && argv[i + 1]) args.dist = argv[++i]
    else if (argv[i] === '--indexable' && argv[i + 1]) args.indexable = argv[++i] === 'true'
    else if (argv[i] === '--json' && argv[i + 1]) args.jsonOut = argv[++i]
  }
  return args
}

function walkHtml(dir) {
  const out = []
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, e.name)
    if (e.isDirectory()) {
      if (e.name === 'pagefind' || e.name === 'assets') continue
      out.push(...walkHtml(full))
    } else if (e.name.endsWith('.html')) {
      out.push(full)
    }
  }
  return out.sort()
}

function relToRoute(rel) {
  const norm = rel.replace(/\\/g, '/')
  if (norm === 'index.html') return '/'
  if (norm === '404.html') return '/404.html'
  if (norm.endsWith('/index.html')) return '/' + norm.slice(0, -'index.html'.length)
  return '/' + norm.replace(/\.html$/, '') + '/'
}

function main() {
  const opts = parseArgs(process.argv)
  const distDir = path.resolve(process.cwd(), opts.dist)
  if (!fs.existsSync(distDir)) {
    console.error(`Dist directory not found: ${distDir}`)
    process.exit(1)
  }

  const htmlFiles = walkHtml(distDir)
  const titles = new Map()
  const descriptions = new Map()
  const validations = []
  const blockers = []
  const warnings = []

  for (const file of htmlFiles) {
    const rel = path.relative(distDir, file).replace(/\\/g, '/')
    const route = relToRoute(rel)
    const html = fs.readFileSync(file, 'utf-8')
    const is404 = route === '/404.html'
    const isSearch = route === '/search/'
    const expectedIndexable = opts.indexable && !is404 && !isSearch

    const titleM = html.match(/<title>([^<]+)<\/title>/i)
    const title = titleM ? titleM[1].trim() : ''
    if (!title) blockers.push({ route, level: 'S', msg: 'Missing <title>' })
    else titles.set(title, (titles.get(title) || 0) + 1)

    const descM = html.match(/<meta\s+name="description"\s+content="([^"]*)"/i)
    const desc = descM ? descM[1].trim() : ''
    if (!is404 && !desc) warnings.push({ route, level: 'A', msg: 'Missing meta description' })
    else if (desc) descriptions.set(desc, (descriptions.get(desc) || 0) + 1)

    const h1Count = (html.match(/<h1[\s>]/gi) || []).length
    if (!is404 && h1Count !== 1) blockers.push({ route, level: 'A', msg: `Expected 1 <h1>, found ${h1Count}` })

    const canonMatches = [...html.matchAll(/<link\s+rel="canonical"\s+href="([^"]+)"/gi)].map((m) => m[1])
    if (canonMatches.length !== 1 || canonMatches[0] !== `https://jichangc.homes${route}`) {
      blockers.push({ route, level: 'S', msg: `Invalid canonical(s): ${canonMatches.join(', ')}` })
    }

    const robotsM = [...html.matchAll(/<meta\s+name="robots"\s+content="([^"]+)"/gi)].map((m) => m[1].toLowerCase())
    const expectedRobots = expectedIndexable ? 'index, follow' : 'noindex, nofollow'
    if (robotsM.length !== 1 || robotsM[0] !== expectedRobots) {
      blockers.push({ route, level: 'S', msg: `Robots mismatch: got [${robotsM.join(', ')}], expected "${expectedRobots}"` })
    }

    if (!/<html[^>]+lang="zh-CN"/i.test(html)) warnings.push({ route, level: 'B', msg: 'Missing lang="zh-CN"' })
    if (!/<meta\s+name="twitter:card"\s+content="summary_large_image"/i.test(html)) {
      warnings.push({ route, level: 'B', msg: 'Missing twitter:card meta' })
    }
    if (/(google-site-verification|msvalidate\.01|baidu-site-verification|shenma-site-verification)[^>]+placeholder/i.test(html)) {
      blockers.push({ route, level: 'S', msg: 'Placeholder verification meta tag detected' })
    }

    const jsonldBlocks = [...html.matchAll(/<script\s+type="application\/ld\+json">([\s\S]*?)<\/script>/gi)].map((m) => m[1])
    let jsonldOk = true
    const schemaTypes = []
    for (const blk of jsonldBlocks) {
      try {
        const obj = JSON.parse(blk)
        const arr = Array.isArray(obj) ? obj : [obj]
        arr.forEach((x) => x && x['@type'] && schemaTypes.push(x['@type']))
      } catch {
        jsonldOk = false
        blockers.push({ route, level: 'A', msg: 'Invalid JSON-LD syntax' })
      }
    }

    const h2s = [...html.matchAll(/<h2[^>]*>(.*?)<\/h2>/gis)].map((m) => m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim())
    const dupH2 = h2s.length !== new Set(h2s).size
    if (dupH2) warnings.push({ route, level: 'A', msg: 'Duplicate <h2> heading detected' })

    validations.push({
      route,
      file: rel,
      expectedIndexable,
      robotsMeta: robotsM[0] || '',
      canonical: canonMatches[0] || '',
      h1Count,
      dupH2,
      schemaTypes,
      jsonldOk,
      status: 'PASS',
    })
  }

  for (const [t, c] of titles.entries()) {
    if (c > 1) warnings.push({ route: '*', level: 'B', msg: `Duplicate <title> (${c}x): ${t}` })
  }
  for (const [d, c] of descriptions.entries()) {
    if (c > 1) warnings.push({ route: '*', level: 'B', msg: `Duplicate meta description (${c}x): ${d.slice(0, 60)}` })
  }

  // Sitemap, Robots, RSS, _headers, .htaccess, Pagefind
  const robotsPath = path.join(distDir, 'robots.txt')
  const sitemapPath = path.join(distDir, 'sitemap.xml')
  const headersPath = path.join(distDir, '_headers')
  const htaccessPath = path.join(distDir, '.htaccess')
  const rssPath = path.join(distDir, 'rss.xml')
  const pfPath = path.join(distDir, 'pagefind/pagefind.js')

  const robotsTxt = fs.existsSync(robotsPath) ? fs.readFileSync(robotsPath, 'utf-8') : ''
  if (opts.indexable) {
    if (!robotsTxt.includes('Allow: /') || !robotsTxt.includes('Sitemap: https://jichangc.homes/sitemap.xml')) {
      blockers.push({ route: '/robots.txt', level: 'S', msg: 'Prod robots.txt missing Allow:/ or Sitemap' })
    }
    if (robotsTxt.includes('Disallow: /search/')) {
      warnings.push({ route: '/robots.txt', level: 'B', msg: 'Disallow: /search/ blocks bots from seeing meta noindex' })
    }
  } else if (!robotsTxt.includes('Disallow: /')) {
    blockers.push({ route: '/robots.txt', level: 'S', msg: 'Dev robots.txt must Disallow: /' })
  }

  const sitemapXml = fs.existsSync(sitemapPath) ? fs.readFileSync(sitemapPath, 'utf-8') : ''
  const sitemapLocs = [...sitemapXml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1])
  const uniqueLocs = new Set(sitemapLocs)
  if (!sitemapXml.includes('<urlset') || sitemapLocs.length === 0 || uniqueLocs.size !== sitemapLocs.length) {
    blockers.push({ route: '/sitemap.xml', level: 'S', msg: 'Malformed or duplicate URLs in sitemap.xml' })
  }
  for (const u of sitemapLocs) {
    if (!u.startsWith('https://jichangc.homes/') || u.endsWith('/404.html') || u.endsWith('/search/')) {
      blockers.push({ route: '/sitemap.xml', level: 'S', msg: `Forbidden URL in sitemap.xml: ${u}` })
    }
  }

  const headersTxt = fs.existsSync(headersPath) ? fs.readFileSync(headersPath, 'utf-8') : ''
  const rootHeaderBlock = headersTxt.split('\n\n')[0] || ''
  if (opts.indexable && /X-Robots-Tag:\s*noindex/i.test(rootHeaderBlock)) {
    blockers.push({ route: '/_headers', level: 'S', msg: 'Prod _headers must NOT emit global X-Robots-Tag: noindex' })
  }
  if (!opts.indexable && !/X-Robots-Tag:\s*noindex/i.test(rootHeaderBlock)) {
    blockers.push({ route: '/_headers', level: 'S', msg: 'Dev _headers missing global X-Robots-Tag: noindex' })
  }

  const htaccessTxt = fs.existsSync(htaccessPath) ? fs.readFileSync(htaccessPath, 'utf-8') : ''
  if (opts.indexable && /^Header always set X-Robots-Tag/m.test(htaccessTxt)) {
    blockers.push({ route: '/.htaccess', level: 'S', msg: 'Prod .htaccess has unconditional global X-Robots-Tag noindex' })
  }
  if (!fs.existsSync(rssPath)) warnings.push({ route: '/rss.xml', level: 'B', msg: 'Missing rss.xml' })
  if (!fs.existsSync(pfPath)) blockers.push({ route: '/pagefind/pagefind.js', level: 'S', msg: 'Missing Pagefind index bundle' })

  const summary = {
    dist: path.relative(process.cwd(), distDir) || '.',
    indexable: opts.indexable,
    htmlFiles: htmlFiles.length,
    sitemapUrls: sitemapLocs.length,
    blockersCount: blockers.length,
    warningsCount: warnings.length,
    blockers,
    warnings,
    validations,
  }

  if (opts.jsonOut) {
    const outPath = path.resolve(process.cwd(), opts.jsonOut)
    fs.mkdirSync(path.dirname(outPath), { recursive: true })
    fs.writeFileSync(outPath, JSON.stringify(summary, null, 2), 'utf-8')
  }

  console.log(
    `audit-prelaunch-seo [indexable=${opts.indexable}]: ${htmlFiles.length} HTML, ${sitemapLocs.length} sitemap URLs, blockers=${blockers.length}, warnings=${warnings.length}`,
  )
  if (blockers.length > 0) {
    console.error(JSON.stringify(blockers, null, 2))
    process.exit(1)
  }
}

main()
