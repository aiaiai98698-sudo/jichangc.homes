#!/usr/bin/env node
/**
 * Pre-Launch IndexNow Submission Tool (defaults to --dry-run)
 * Never sends external requests unless explicitly invoked with --live AND a valid INDEXNOW_KEY AND INDEXABLE=true.
 */

import fs from 'node:fs'
import path from 'node:path'

function parseArgs(argv) {
  const opts = {
    sitemap: 'docs/.vitepress/dist/sitemap.xml',
    key: (process.env.INDEXNOW_KEY || '').trim(),
    dryRun: true,
  }
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--sitemap' && argv[i + 1]) opts.sitemap = argv[++i]
    else if (argv[i] === '--key' && argv[i + 1]) opts.key = argv[++i].trim()
    else if (argv[i] === '--live') opts.dryRun = false
    else if (argv[i] === '--dry-run') opts.dryRun = true
  }
  return opts
}

async function main() {
  const opts = parseArgs(process.argv)
  const smPath = path.resolve(process.cwd(), opts.sitemap)
  if (!fs.existsSync(smPath)) {
    console.error(`Sitemap not found: ${smPath}`)
    process.exit(1)
  }

  const xml = fs.readFileSync(smPath, 'utf-8')
  const rawUrls = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].trim())
  const deduped = [...new Set(rawUrls)].filter(
    (u) => u.startsWith('https://jichangc.homes/') && !u.endsWith('/404.html') && !u.endsWith('/search/'),
  )

  const keyValid = /^[a-zA-Z0-9-]{8,128}$/.test(opts.key) && !/placeholder|example|your[_-]|xxx|todo|changeme/i.test(opts.key)
  const payload = {
    host: 'jichangc.homes',
    key: keyValid ? opts.key : '<REQUIRES_REAL_INDEXNOW_KEY>',
    keyLocation: keyValid ? `https://jichangc.homes/${opts.key}.txt` : 'https://jichangc.homes/<KEY>.txt',
    urlList: deduped,
  }

  if (opts.dryRun) {
    console.log(
      JSON.stringify(
        {
          mode: 'DRY_RUN',
          endpoint: 'https://api.indexnow.org/indexnow',
          host: payload.host,
          keyConfigured: keyValid,
          urlCount: deduped.length,
          sampleUrls: deduped.slice(0, 5),
        },
        null,
        2,
      ),
    )
    return
  }

  if (process.env.INDEXABLE === 'false') {
    console.error('Refusing live IndexNow submit while INDEXABLE === "false".')
    process.exit(1)
  }
  if (!keyValid) {
    console.error('Refusing live IndexNow submit without a valid non-placeholder INDEXNOW_KEY.')
    process.exit(1)
  }

  const res = await fetch('https://api.indexnow.org/indexnow', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
    body: JSON.stringify(payload),
  })
  console.log(`IndexNow response: HTTP ${res.status}`)
  if (!res.ok) process.exit(1)
}

main()
