<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, watch, nextTick, defineAsyncComponent } from 'vue'
import { useData, useRoute } from 'vitepress'
import SiteHeader from './components/SiteHeader.vue'
import SiteFooter from './components/SiteFooter.vue'
import HomeView from './components/HomeView.vue'
const SearchBar = defineAsyncComponent(() => import('./components/SearchBar.vue'))
import { SEGMENT_LABELS } from './nav'
import { copyToClipboard } from './utils/copy'

const { page, frontmatter, theme } = useData()
const route = useRoute()
const searchOpen = ref(false)
const scrollProgress = ref(0)

const isHome = computed(() => frontmatter.value.layout === 'home' || route.path === '/')
const is404 = computed(() => page.value.isNotFound || page.value.relativePath === '404.md')
const isSearchPage = computed(() => route.path === '/search/' || page.value.relativePath === 'search/index.md')

const breadcrumbs = computed(() => {
  const parts = route.path.split('/').filter(Boolean)
  const items = [{ label: '首页', href: '/' }]
  let acc = ''
  parts.forEach((seg, idx) => {
    acc += `/${seg}`
    const isLast = idx === parts.length - 1
    const label = isLast && frontmatter.value.breadcrumbTitle
      ? frontmatter.value.breadcrumbTitle
      : (SEGMENT_LABELS[seg] || seg)
    const href = !isLast && seg === 'brands' ? '/archive/' : `${acc}/`
    items.push({ label, href })
  })
  return items
})

const headers = computed(() => (page.value.headers || []).filter((h: any) => h.level === 2))

function handleScroll() {
  if (typeof window === 'undefined' || typeof document === 'undefined') return
  const docEl = document.documentElement
  const total = docEl.scrollHeight - window.innerHeight
  scrollProgress.value = total > 0 ? Math.min(100, Math.round((window.scrollY / total) * 100)) : 0
}

function enhancePromoCopyButtons() {
  if (typeof document === 'undefined') return
  const tables = document.querySelectorAll('.ci-doc-content table')
  tables.forEach((table) => {
    const ths = Array.from(table.querySelectorAll('thead th'))
    const promoColIdx = ths.findIndex((th) => /优惠码|邀请码/.test(th.textContent || ''))
    if (promoColIdx < 0) return
    table.querySelectorAll('tbody tr').forEach((tr) => {
      const td = tr.children[promoColIdx] as HTMLElement | undefined
      if (!td || td.querySelector('.ci-copy-btn')) return
      const codeEl = td.querySelector('code')
      const val = (codeEl?.textContent || td.textContent || '').trim()
      if (!val || /^(未提供|无|—|-|暂无|待核实)$/.test(val)) return
      const btn = document.createElement('button')
      btn.type = 'button'
      btn.className = 'ci-copy-btn'
      btn.style.marginLeft = '6px'
      btn.textContent = '复制'
      btn.setAttribute('aria-label', `复制优惠码 ${val}`)
      btn.addEventListener('click', async () => {
        const ok = await copyToClipboard(val)
        if (!ok) return
        btn.textContent = '已复制 ✓'
        btn.classList.add('is-copied')
        setTimeout(() => {
          btn.textContent = '复制'
          btn.classList.remove('is-copied')
        }, 2000)
      })
      td.appendChild(btn)
    })
  })
}

watch(
  () => route.path,
  async () => {
    await nextTick()
    enhancePromoCopyButtons()
  },
)

onMounted(() => {
  if (typeof window !== 'undefined') {
    window.addEventListener('scroll', handleScroll, { passive: true })
  }
  enhancePromoCopyButtons()
})
onUnmounted(() => {
  if (typeof window !== 'undefined') {
    window.removeEventListener('scroll', handleScroll)
  }
})
</script>

<template>
  <div class="ci-app">
    <div v-if="!theme.indexable" class="ci-dev-banner">
      <div class="ci-container ci-dev-banner-inner">
        <span>
          <strong style="color:#FFFFFF;">开发预览模式（indexable: false）</strong> — 当前全站强制输出 <code class="mono">noindex, nofollow</code> 与抓取限制，未经授权不部署上线。
        </span>
        <span class="ci-dev-pill">LOCAL PREVIEW · NOINDEX</span>
      </div>
    </div>

    <SiteHeader @open-search="searchOpen = true" />
    <div v-if="!isHome && !is404" class="ci-read-progress" :style="{ width: scrollProgress + '%' }" aria-hidden="true"></div>

    <main v-if="isHome" data-pagefind-body>
      <HomeView />
    </main>

    <main v-else-if="is404" class="ci-main">
      <div class="ci-container">
        <div class="ci-card" style="max-width:680px;margin:40px auto;text-align:center;padding:40px 24px;">
          <span class="ci-badge ci-badge-warn">HTTP 404 · 页面未找到</span>
          <h1 style="margin:14px 0 10px;color:var(--ci-primary);">未找到请求的档案或页面</h1>
          <p style="color:var(--ci-text-muted);margin:0 0 20px;">
            请求的 URL 在查机场当前静态站点中不存在。你可以返回首页、检索 34 家品牌档案，或使用全站搜索查找对应实体。
          </p>
          <div style="display:flex;justify-content:center;gap:10px;flex-wrap:wrap;">
            <a href="/" class="ci-btn ci-btn-primary">返回首页</a>
            <a href="/archive/" class="ci-btn ci-btn-outline">浏览品牌档案</a>
            <a href="/search/" class="ci-btn ci-btn-outline">全站搜索</a>
          </div>
        </div>
      </div>
    </main>

    <main v-else class="ci-main">
      <div class="ci-container">
        <nav class="ci-breadcrumb" aria-label="面包屑导航">
          <template v-for="(bc, idx) in breadcrumbs" :key="bc.href">
            <span v-if="idx > 0" aria-hidden="true">/</span>
            <a v-if="idx < breadcrumbs.length - 1" :href="bc.href">{{ bc.label }}</a>
            <span v-else aria-current="page" style="color:var(--ci-primary);font-weight:600;">{{ bc.label }}</span>
          </template>
        </nav>

        <div :class="frontmatter.wide ? '' : 'ci-article-layout'">
          <article class="ci-doc-content" :data-pagefind-body="!isSearchPage ? '' : null">
            <Content />
          </article>

          <aside v-if="!frontmatter.wide" class="ci-aside-col">
            <div class="ci-aside-card">
              <div class="ci-aside-title">档案章节导航</div>
              <ul v-if="headers.length" class="ci-toc-list">
                <li v-for="h in headers" :key="h.slug">
                  <a :href="'#' + h.slug">{{ h.title }}</a>
                </li>
              </ul>
              <p v-else style="margin:0;font-size:13px;color:var(--ci-text-weak);">
                当前页面为交互工具或索引视图，可直接使用主区域功能。
              </p>

              <hr style="border:0;border-top:1px solid var(--ci-border);margin:16px 0;" />
              <div class="ci-aside-title">快捷工作台</div>
              <div style="display:flex;flex-direction:column;gap:6px;font-size:13px;">
                <a href="/facts/">C-Trace 事实溯源 →</a>
                <a href="/compare/">C-Compare 品牌对比 →</a>
                <a href="/check/">C-Check 兼容核查 →</a>
                <a href="/tools/">预算与单GB计算 →</a>
              </div>
            </div>
          </aside>
        </div>
      </div>
    </main>

    <SiteFooter />
    <SearchBar :open="searchOpen" @close="searchOpen = false" />
  </div>
</template>
