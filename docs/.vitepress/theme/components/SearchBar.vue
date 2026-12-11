<script setup lang="ts">
import { ref, watch, onMounted, onUnmounted, computed } from 'vue'

const props = defineProps<{
  open?: boolean
  inline?: boolean
}>()
const emit = defineEmits<{ (e: 'close'): void }>()

const query = ref('')
const activeCategory = ref('all')
const loading = ref(false)
const results = ref<Array<{ url: string; title: string; excerpt: string; category: string }>>([])
const pagefindReady = ref(false)
const errorMsg = ref('')
const recentQueries = ref<string[]>([])

const CATEGORIES = [
  { id: 'all', label: '全部' },
  { id: 'brands', label: '品牌档案' },
  { id: 'prices', label: '套餐价格' },
  { id: 'facts', label: '事实与证据' },
  { id: 'clients', label: '客户端与协议' },
  { id: 'ai', label: 'AI与短剧' },
  { id: 'resources', label: '免费资源' },
  { id: 'intel', label: '故障与风险' },
]

let pfInstance: any = null

function classifyUrl(url: string): string {
  if (url.includes('/brands/') || url.includes('/archive/') || url.includes('/recommend/')) return 'brands'
  if (url.includes('/prices/')) return 'prices'
  if (url.includes('/facts/') || url.includes('/evidence/') || url.includes('/timeline/') || url.includes('/lab/')) return 'facts'
  if (url.includes('/clients/') || url.includes('/network/') || url.includes('/check/') || url.includes('/compatibility/')) return 'clients'
  if (url.includes('/ai/')) return 'ai'
  if (url.includes('/resources/')) return 'resources'
  if (url.includes('/diagnostics/') || url.includes('/intel/')) return 'intel'
  return 'brands'
}

async function initPagefind() {
  if (pfInstance || typeof window === 'undefined') return
  try {
    const pfUrl = '/pagefind/pagefind.js'
    const mod = await import(/* @vite-ignore */ pfUrl)
    await mod.init()
    pfInstance = mod
    pagefindReady.value = true
  } catch {
    pagefindReady.value = false
  }
}

async function runSearch() {
  const q = query.value.trim()
  if (!q) {
    results.value = []
    return
  }
  loading.value = true
  errorMsg.value = ''
  try {
    await initPagefind()
    if (!pfInstance) {
      errorMsg.value = 'Pagefind 静态全文索引需在执行构建 (npm run build) 后可用，当前可前往品牌档案或事实工作台浏览。'
      results.value = []
      return
    }
    const res = await pfInstance.search(q)
    const slice = res.results.slice(0, 24)
    const items = await Promise.all(slice.map((r: any) => r.data()))
    results.value = items.map((d: any) => ({
      url: d.url,
      title: d.meta?.title || d.url,
      excerpt: d.excerpt || '',
      category: classifyUrl(d.url),
    }))
    if (typeof window !== 'undefined' && !recentQueries.value.includes(q)) {
      recentQueries.value = [q, ...recentQueries.value].slice(0, 6)
      try { localStorage.setItem('ci_recent_searches', JSON.stringify(recentQueries.value)) } catch {}
    }
  } catch {
    errorMsg.value = '检索过程发生异常，请重试或缩短关键词。'
  } finally {
    loading.value = false
  }
}

const filteredResults = computed(() => {
  if (activeCategory.value === 'all') return results.value
  return results.value.filter(r => r.category === activeCategory.value)
})

function clearHistory() {
  recentQueries.value = []
  try { localStorage.removeItem('ci_recent_searches') } catch {}
}

function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape' && props.open && !props.inline) {
    emit('close')
  }
}

let timer: any = null
watch(query, () => {
  clearTimeout(timer)
  loading.value = Boolean(query.value.trim())
  timer = setTimeout(runSearch, 100)
})

onMounted(() => {
  if (typeof window !== 'undefined') {
    window.addEventListener('keydown', onKeydown)
    try {
      const saved = localStorage.getItem('ci_recent_searches')
      if (saved) recentQueries.value = JSON.parse(saved)
    } catch {}
    initPagefind()
  }
})

onUnmounted(() => {
  if (typeof window !== 'undefined') {
    window.removeEventListener('keydown', onKeydown)
  }
})
</script>

<template>
  <div v-if="inline || open" :class="inline ? 'ci-search-inline' : 'ci-search-backdrop'" @click.self="!inline && emit('close')">
    <div :class="inline ? 'ci-card' : 'ci-search-dialog'" role="dialog" aria-label="全站中文搜索" :data-searching="loading ? '1' : '0'">
      <div class="ci-search-head">
        <input
          v-model="query"
          type="search"
          class="ci-search-input"
          placeholder="检索品牌（光速云、Roxi）、价格（99元年付、147元）、协议（IEPL、VLESS）、客户端或AI短剧…"
          aria-label="输入搜索关键词"
          autofocus
        />
        <button v-if="!inline" type="button" class="ci-btn ci-btn-outline" @click="emit('close')">关闭</button>
      </div>

      <div class="ci-search-cats" role="tablist" aria-label="搜索结果分类筛选">
        <button
          v-for="cat in CATEGORIES"
          :key="cat.id"
          type="button"
          class="ci-cat-chip"
          :class="{ active: activeCategory === cat.id }"
          @click="activeCategory = cat.id"
        >
          {{ cat.label }}
        </button>
      </div>

      <div v-if="recentQueries.length && !query" class="ci-search-history">
        <span style="font-size:12.5px;color:var(--ci-text-weak);">本地搜索记录：</span>
        <button
          v-for="rq in recentQueries"
          :key="rq"
          type="button"
          class="ci-cat-chip"
          @click="query = rq"
        >
          {{ rq }}
        </button>
        <button type="button" class="ci-clear-btn" @click="clearHistory">清除本地记录</button>
      </div>

      <div v-if="loading" class="ci-search-state">正在检索全站静态档案…</div>
      <div v-else-if="errorMsg" class="ci-search-state">{{ errorMsg }}</div>
      <div v-else-if="query && filteredResults.length === 0" class="ci-search-state">
        未找到与 “{{ query }}” 匹配的已收录档案。可尝试更短的中文关键词，或直接进入 <a href="/archive/">品牌档案库</a> / <a href="/facts/">事实溯源台</a>。
      </div>
      <ul v-else-if="filteredResults.length" class="ci-search-results">
        <li v-for="item in filteredResults" :key="item.url" class="ci-search-item">
          <a :href="item.url" @click="!inline && emit('close')">
            <div class="ci-search-item-title">{{ item.title }}</div>
            <div class="ci-search-item-url mono">{{ item.url }}</div>
            <p v-if="item.excerpt" class="ci-search-item-excerpt" v-html="item.excerpt"></p>
          </a>
        </li>
      </ul>
      <div v-else class="ci-search-state">
        输入关键词检索 34 家机场档案、231 条价格记录、28 款代理客户端、45 款 AI 工具、40 款短剧工具及 48 项免费资源（本站静态全文索引，非实时互联网搜索）。
      </div>
    </div>
  </div>
</template>

<style scoped>
.ci-search-backdrop {
  position: fixed;
  inset: 0;
  z-index: 100;
  background: rgba(16, 24, 39, 0.58);
  display: flex;
  align-items: flex-start;
  justify-content: center;
  padding: 56px 16px 24px;
}
.ci-search-dialog {
  width: 100%;
  max-width: 760px;
  max-height: 82vh;
  overflow-y: auto;
  background: var(--ci-surface);
  border: 1px solid var(--ci-border);
  border-radius: var(--ci-radius-lg);
  padding: 20px;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.25);
}
.ci-search-head {
  display: flex;
  gap: 10px;
  align-items: center;
}
.ci-search-input {
  flex: 1;
  min-width: 0;
  padding: 11px 14px;
  border: 1px solid var(--ci-border-strong);
  border-radius: var(--ci-radius-sm);
  font-size: 15px;
  color: var(--ci-text);
  background: var(--ci-bg);
}
.ci-search-cats, .ci-search-history {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: center;
  margin-top: 12px;
}
.ci-cat-chip {
  border: 1px solid var(--ci-border);
  background: var(--ci-surface-subtle);
  color: var(--ci-text-muted);
  font-size: 12.5px;
  padding: 4px 10px;
  border-radius: 999px;
  cursor: pointer;
}
.ci-cat-chip.active {
  background: var(--ci-primary);
  color: #FFFFFF;
  border-color: var(--ci-primary);
}
.ci-clear-btn {
  border: 0;
  background: transparent;
  color: var(--ci-text-weak);
  font-size: 12px;
  text-decoration: underline;
  cursor: pointer;
}
.ci-search-state {
  margin-top: 16px;
  padding: 16px;
  border-radius: var(--ci-radius-sm);
  background: var(--ci-surface-subtle);
  color: var(--ci-text-muted);
  font-size: 14px;
}
.ci-search-results {
  list-style: none;
  margin: 14px 0 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.ci-search-item a {
  display: block;
  padding: 12px 14px;
  border: 1px solid var(--ci-border);
  border-radius: var(--ci-radius-sm);
  text-decoration: none;
}
.ci-search-item a:hover {
  background: var(--ci-surface-subtle);
  border-color: var(--ci-primary);
}
.ci-search-item-title {
  font-weight: 700;
  color: var(--ci-primary);
  font-size: 15px;
}
.ci-search-item-url {
  font-size: 12px;
  color: var(--ci-text-weak);
  margin: 2px 0 6px;
}
.ci-search-item-excerpt {
  margin: 0;
  font-size: 13.5px;
  color: var(--ci-text-muted);
}
</style>
