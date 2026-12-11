import { chromium } from 'playwright'
import { spawn } from 'node:child_process'
import net from 'node:net'
import fs from 'node:fs'
import path from 'node:path'

const VIEWPORTS = [
  { w: 320, h: 720 },
  { w: 375, h: 812 },
  { w: 390, h: 844 },
  { w: 430, h: 932 },
  { w: 768, h: 1024 },
  { w: 820, h: 1180 },
  { w: 1024, h: 768 },
  { w: 1280, h: 800 },
  { w: 1440, h: 900 },
  { w: 1920, h: 1080 },
]

function getEphemeralPort() {
  return new Promise((resolve, reject) => {
    const srv = net.createServer()
    srv.listen(0, '127.0.0.1', () => {
      const addr = srv.address()
      const port = typeof addr === 'object' && addr ? addr.port : 4173
      srv.close(() => resolve(port))
    })
    srv.on('error', reject)
  })
}

async function waitForServer(url, timeoutMs = 15000) {
  const start = Date.now()
  while (Date.now() - start < timeoutMs) {
    try {
      const res = await fetch(url)
      if (res.ok) return
    } catch {}
    await new Promise(r => setTimeout(r, 250))
  }
  throw new Error(`Preview server timeout: ${url}`)
}

async function main() {
  const port = await getEphemeralPort()
  const baseUrl = `http://127.0.0.1:${port}`
  const proc = spawn('npx', ['vitepress', 'preview', 'docs', '--port', String(port), '--host', '127.0.0.1'], {
    stdio: 'ignore',
    env: process.env,
  })

  const report = {
    previewUrl: baseUrl,
    viewportsTested: [],
    pagesChecked: [],
    interactionsTested: [],
    pagefindQueries: [],
    errors: [],
  }

  try {
    await waitForServer(baseUrl)
    const macChrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    const browser = await chromium.launch({
      headless: true,
      ...(fs.existsSync(macChrome) ? { executablePath: macChrome } : {}),
    })
    const context = await browser.newContext()
    const page = await context.newPage()

    let ignoreNext404Error = false
    page.on('pageerror', err => report.errors.push(`pageerror: ${err.message}`))
    page.on('console', msg => {
      if (msg.type() === 'error') {
        const txt = msg.text()
        if (ignoreNext404Error && txt.includes('404')) return
        report.errors.push(`console.error: ${txt}`)
      }
    })

    // 1. Check all 10 responsive viewports on homepage & brand detail page
    const vpUrls = ['/', '/brands/guangsuyun/', '/archive/', '/facts/', '/compare/', '/ai/short-drama/']
    for (const vp of VIEWPORTS) {
      await page.setViewportSize({ width: vp.w, height: vp.h })
      const vpRes = { viewport: `${vp.w}x${vp.h}`, checks: [] }
      for (const u of vpUrls) {
        await page.goto(`${baseUrl}${u}`, { waitUntil: 'networkidle' })
        const overflow = await page.evaluate(() => {
          return document.documentElement.scrollWidth > window.innerWidth + 1
        })
        vpRes.checks.push({ url: u, overflow })
        if (overflow) {
          report.errors.push(`Horizontal overflow at ${vp.w}x${vp.h} on ${u}`)
        }
      }
      report.viewportsTested.push(vpRes)
    }

    // 2. Desktop full check (1280x800): verify key routes, interactive workbenches & Pagefind search
    await page.setViewportSize({ width: 1280, height: 800 })
    const keyRoutes = [
      '/',
      '/recommend/',
      '/archive/',
      '/brands/guangsuyun/',
      '/brands/roxi/',
      '/prices/',
      '/facts/',
      '/evidence/',
      '/timeline/',
      '/check/',
      '/compare/',
      '/clients/',
      '/network/',
      '/diagnostics/',
      '/intel/',
      '/ai/',
      '/ai/short-drama/',
      '/ai/short-drama/cost/',
      '/resources/',
      '/tools/',
      '/search/',
      '/about/',
    ]
    for (const u of keyRoutes) {
      const resp = await page.goto(`${baseUrl}${u}`, { waitUntil: 'networkidle' })
      const h1 = await page.locator('h1').first().textContent().catch(() => '')
      report.pagesChecked.push({ url: u, status: resp?.status(), h1: (h1 || '').trim() })
    }

    // Test 404 route returns 404 status or 404 heading
    ignoreNext404Error = true
    const resp404 = await page.goto(`${baseUrl}/non-existent-archive-page/`, { waitUntil: 'networkidle' })
    ignoreNext404Error = false
    report.pagesChecked.push({ url: '/non-existent-archive-page/', status: resp404?.status(), h1: (await page.locator('h1').first().textContent().catch(() => '')).trim() })

    // Measure local lab load timing on homepage and flagship brand page
    report.labPerformance = []
    for (const u of ['/', '/brands/guangsuyun/']) {
      await page.goto(`${baseUrl}${u}`, { waitUntil: 'load' })
      const perf = await page.evaluate(() => {
        const nav = performance.getEntriesByType('navigation')[0]
        const paints = performance.getEntriesByType('paint')
        const fcp = paints.find(p => p.name === 'first-contentful-paint')
        return {
          domContentLoadedMs: nav ? Math.round(nav.domContentLoadedEventEnd) : null,
          loadEventMs: nav ? Math.round(nav.loadEventEnd) : null,
          fcpMs: fcp ? Math.round(fcp.startTime) : null,
        }
      })
      report.labPerformance.push({ url: u, ...perf })
    }

    // Test Interactive Calculators (/tools/budget/ and /ai/short-drama/cost/)
    await page.goto(`${baseUrl}/tools/`, { waitUntil: 'networkidle' })
    const budgetOut = await page.locator('.ci-calc-result').first().textContent()
    report.interactionsTested.push({ tool: '/tools/', output: (budgetOut || '').trim().slice(0, 80) })

    await page.goto(`${baseUrl}/ai/short-drama/cost/`, { waitUntil: 'networkidle' })
    const sdOut = await page.locator('.ci-res-box').nth(2).textContent()
    report.interactionsTested.push({ tool: '/ai/short-drama/cost/', output: (sdOut || '').trim() })

    // Test Pagefind Chinese Search on /search/
    await page.goto(`${baseUrl}/search/`, { waitUntil: 'networkidle' })
    await page.waitForTimeout(500)
    const testTerms = ['光速云', 'Roxi', '99元年付', 'Clash', 'IEPL', 'AI短剧']
    for (const term of testTerms) {
      await page.fill('.ci-search-input', term)
      await page.waitForTimeout(50)
      await page.waitForFunction(
        () => {
          const dlg = document.querySelector('[role="dialog"]')
          return dlg && dlg.getAttribute('data-searching') === '0'
        },
        null,
        { timeout: 6000 }
      )
      const count = await page.locator('.ci-search-item').count()
      report.pagefindQueries.push({ term, resultCount: count })
    }

    await browser.close()
  } finally {
    proc.kill('SIGTERM')
  }

  fs.mkdirSync(path.resolve(process.cwd(), 'reports'), { recursive: true })
  fs.writeFileSync(path.resolve(process.cwd(), 'reports/browser-test-report.json'), JSON.stringify(report, null, 2))
  console.log(`verify-browser complete: ${report.viewportsTested.length} viewports, ${report.pagesChecked.length} pages, errors=${report.errors.length}`)
  console.log('Pagefind results:', JSON.stringify(report.pagefindQueries))
  if (report.errors.length > 0) {
    console.error('Errors:', report.errors)
    process.exit(1)
  }
}

main()
