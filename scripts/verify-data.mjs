import fs from 'node:fs'
import path from 'node:path'

const ROOT = process.cwd()
const readJson = (f) => JSON.parse(fs.readFileSync(path.join(ROOT, 'data', f), 'utf-8'))

function assert(cond, msg) {
  if (!cond) throw new Error(`DATA ASSERTION FAILED: ${msg}`)
}

function scanMachinePaths(dir) {
  const hits = []
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === 'node_modules' || entry.name === 'dist' || entry.name === 'cache' || entry.name === '.git') continue
    const full = path.join(dir, entry.name)
    if (entry.isDirectory()) {
      hits.push(...scanMachinePaths(full))
    } else if (/\.(md|ts|vue|mjs|py|json|txt|conf|htaccess|dev|prod)$/i.test(entry.name) || entry.name.startsWith('.htaccess')) {
      const content = fs.readFileSync(full, 'utf-8')
      if (/\/Users\/[a-zA-Z0-9._-]+/.test(content)) {
        hits.push(path.relative(ROOT, full))
      }
    }
  }
  return hits
}

function main() {
  const summary = readJson('site-summary.json')
  const brands = readJson('brands.json')
  const plans = readJson('plans.json')
  const facts = readJson('facts.json')
  const evidence = readJson('evidence.json')
  const clients = readJson('clients.json')
  const aiTools = readJson('ai-tools.json')
  const resources = readJson('resources.json')
  const shortDrama = readJson('short-drama.json')
  const dedup = readJson('entity-dedup.json')
  const questions = readJson('questions.json')
  const keywords = readJson('keywords.json')

  assert(brands.length === 34, `Expected 34 brands, got ${brands.length}`)
  assert(brands[0].slug === 'guangsuyun' && brands[0].order === 1, 'First brand must be guangsuyun')
  assert(brands[14].slug === 'roxi' && brands[14].order === 15, '15th brand must be roxi')
  assert(summary.rawPriceTableRows === 231, `Expected 231 raw price rows, got ${summary.rawPriceTableRows}`)
  assert(clients.length === 28, `Expected 28 clients, got ${clients.length}`)
  assert(aiTools.length === 45, `Expected 45 AI tools, got ${aiTools.length}`)
  assert(resources.length === 48, `Expected 48 resources, got ${resources.length}`)
  assert(shortDrama.length === 40, `Expected 40 short drama tools, got ${shortDrama.length}`)
  assert(facts.length === 374, `Expected 374 facts, got ${facts.length}`)
  assert(questions.length === 707, `Expected 707 questions, got ${questions.length}`)
  assert(keywords.length === 2748, `Expected 2748 keywords, got ${keywords.length}`)
  assert(evidence.length === 23, `Expected 23 evidence items, got ${evidence.length}`)

  // Verify Guangsuyun 7 plans + 4 fixed homepage plans
  const gsyPlans = plans.filter(p => p.brandId === 'guangsuyun')
  assert(gsyPlans.length === 7, `Expected 7 guangsuyun plans, got ${gsyPlans.length}`)
  assert(brands[0].fixedShowcasePlanIds.length === 4, 'Guangsuyun must have 4 fixed showcase plans')
  assert(brands[0].affiliateUrl === 'https://sahude.gsyvipaff.com/#/?code=keqgvT5Y', 'Guangsuyun affiliateUrl mismatch')
  const roxi = brands.find(b => b.slug === 'roxi')
  assert(roxi.affiliateUrl === 'https://www.roxi123.us/leon', 'Roxi affiliateUrl mismatch')

  // Verify historical brands are marked historical
  for (const hSlug of ['yuzoucloud', 'lingdongcloud', 'wavenet', 'edgenova']) {
    const hb = brands.find(b => b.slug === hSlug)
    assert(hb && hb.isHistorical, `Brand ${hSlug} must be marked historical`)
  }

  // Verify entity dedup boundaries
  const sdChatGpt = dedup.find(d => d.shortDramaId === 'sd-chatgpt')
  assert(sdChatGpt && sdChatGpt.reusedPrimaryId === 'ai-chatgpt', 'sd-chatgpt must map to ai-chatgpt')
  assert(!dedup.some(d => d.name === 'Seedance' || d.name === 'CapCut' || d.name === 'Google Flow / Veo'), 'Forbidden entity merge detected')

  // Verify all 34 brand markdown pages exist and all 23 evidence images exist
  for (const b of brands) {
    const mdPath = path.join(ROOT, 'docs', 'brands', b.slug, 'index.md')
    assert(fs.existsSync(mdPath), `Missing brand page: ${mdPath}`)
  }
  for (const ev of evidence) {
    const imgPath = path.join(ROOT, 'docs', 'public', ev.file.replace(/^\//, ''))
    assert(fs.existsSync(imgPath), `Missing evidence image: ${imgPath}`)
  }

  // Verify zero machine-local paths inside repo
  const leaks = scanMachinePaths(ROOT)
  assert(leaks.length === 0, `Machine-local /Users/ paths found in: ${leaks.join(', ')}`)

  console.log('verify-data PASS: 34 brands, 231 price rows, 195 entities, 23 evidence images, 0 path leaks.')
}

main()
