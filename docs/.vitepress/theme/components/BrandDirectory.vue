<script setup lang="ts">
import { ref, computed } from 'vue'
import brandsData from '@data/brands.json'
import plansData from '@data/plans.json'
import CopyChip from './CopyChip.vue'

const search = ref('')
const tierFilter = ref<'all' | 'commercial' | 'listed' | 'historical'>('all')
const subFilter = ref<'all' | 'reported' | 'conditional' | 'unknown'>('all')
const routeFilter = ref<string>('all')

const allRoutes = ['all', 'IEPL', 'IPLC', 'BGP', '中转', '直连']

const filteredBrands = computed(() => {
  const q = search.value.trim().toLowerCase()
  return brandsData.filter(b => {
    if (tierFilter.value === 'commercial' && b.commercialTier === 'listed') return false
    if (tierFilter.value === 'listed' && b.commercialTier !== 'listed') return false
    if (tierFilter.value === 'historical' && !b.isHistorical) return false
    if (subFilter.value !== 'all' && b.thirdPartySubStatus !== subFilter.value) return false
    if (routeFilter.value !== 'all' && !b.routesReported.includes(routeFilter.value)) return false
    if (q) {
      const hay = `${b.name} ${b.slug} ${b.researchFocus} ${b.promoCode || ''} ${b.protocolsReported.join(' ')}`.toLowerCase()
      if (!hay.includes(q)) return false
    }
    return true
  })
})

function firstPlanSummary(brandId: string) {
  const ps = plansData.filter(p => p.brandId === brandId)
  if (!ps.length) return '待核实'
  return `${ps[0].priceRaw} · ${ps[0].trafficRaw || '流量未知'}`
}

function resetFilters() {
  search.value = ''
  tierFilter.value = 'all'
  subFilter.value = 'all'
  routeFilter.value = 'all'
}
</script>

<template>
  <div class="ci-workbench">
    <div class="ci-filter-bar">
      <input
        v-model="search"
        type="search"
        class="ci-input"
        placeholder="按品牌名、英文 slug、协议（VLESS/Trojan）或优惠码检索…"
        aria-label="搜索机场品牌"
      />
      <select v-model="tierFilter" class="ci-select" aria-label="按收录层级筛选">
        <option value="all">全部收录（34 家）</option>
        <option value="commercial">商业推荐清单（15 家）</option>
        <option value="listed">其他收录（19 家）</option>
        <option value="historical">仅历史档案（4 家）</option>
      </select>
      <select v-model="subFilter" class="ci-select" aria-label="按第三方订阅状态筛选">
        <option value="all">第三方订阅：全部</option>
        <option value="reported">资料记载支持</option>
        <option value="conditional">有条件支持</option>
        <option value="unknown">资料不足 / 未知</option>
      </select>
      <select v-model="routeFilter" class="ci-select" aria-label="按线路资料筛选">
        <option v-for="rt in allRoutes" :key="rt" :value="rt">
          {{ rt === 'all' ? '线路资料：全部' : `含 ${rt} 记载` }}
        </option>
      </select>
    </div>

    <div class="ci-filter-meta">
      <span>当前匹配 <strong class="tnum">{{ filteredBrands.length }}</strong> / {{ brandsData.length }} 家品牌（筛选仅作客观检索，不改变固定商业推荐顺位）</span>
      <button v-if="search || tierFilter !== 'all' || subFilter !== 'all' || routeFilter !== 'all'" type="button" class="ci-link-btn" @click="resetFilters">
        重置筛选
      </button>
    </div>

    <div v-if="filteredBrands.length === 0" class="ci-empty-state">
      未检索到符合条件的品牌档案。请放宽关键词或<button type="button" class="ci-link-btn" @click="resetFilters">重置所有筛选条件</button>。
    </div>

    <div v-else class="ci-grid-3" style="margin-top:14px;">
      <article v-for="b in filteredBrands" :key="b.slug" class="ci-card ci-brand-card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px;">
          <span class="mono" style="font-size:12px;color:var(--ci-text-weak);">C-ARC-{{ String(b.order).padStart(2, '0') }}</span>
          <span v-if="b.order === 1" class="ci-badge ci-badge-ok">第一主推</span>
          <span v-else-if="b.isHistorical" class="ci-badge ci-badge-warn">历史档案</span>
          <span v-else-if="b.commercialTier === 'featured'" class="ci-badge ci-badge-code">商业推荐</span>
          <span v-else class="ci-badge ci-badge-neutral">普通收录</span>
        </div>

        <h3 style="margin:0 0 6px;font-size:1.1rem;">
          <a :href="b.canonicalUrl">{{ b.name }}</a>
        </h3>
        <p style="margin:0 0 10px;font-size:13px;color:var(--ci-text-muted);min-height:42px;">
          {{ b.researchFocus }}
        </p>

        <div class="ci-kv-list">
          <div><span>首档记录</span><strong class="tnum">{{ firstPlanSummary(b.brandId) }}</strong></div>
          <div><span>归档套餐</span><strong class="tnum">{{ b.planCount }} 档</strong></div>
          <div><span>线路资料</span><strong>{{ b.routesReported.join(' / ') || '未明示' }}</strong></div>
          <div><span>协议记载</span><strong>{{ b.protocolsReported.join(' / ') || '未明示' }}</strong></div>
          <div><span>第三方订阅</span><strong>{{ b.thirdPartySubStatus === 'reported' ? '资料支持' : (b.thirdPartySubStatus === 'conditional' ? '有条件' : '未知') }}</strong></div>
          <div>
            <span>优惠码</span>
            <CopyChip v-if="b.promoCode" :text="b.promoCode" label="复制" />
            <strong v-else>未提供</strong>
          </div>
        </div>

        <div style="display:flex;gap:8px;margin-top:14px;">
          <a :href="b.canonicalUrl" class="ci-btn ci-btn-outline" style="flex:1;padding:7px 10px;font-size:13px;">查看档案评测</a>
          <a
            v-if="b.ctaEnabled"
            :href="b.affiliateUrl"
            target="_blank"
            rel="nofollow sponsored noopener"
            class="ci-btn ci-btn-primary"
            style="padding:7px 10px;font-size:13px;"
          >入口 ↗</a>
        </div>
      </article>
    </div>
  </div>
</template>

<style scoped>
.ci-filter-bar {
  display: grid;
  grid-template-columns: 1.6fr 1fr 1fr 1fr;
  gap: 10px;
}
@media (max-width: 900px) {
  .ci-filter-bar {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 520px) {
  .ci-filter-bar {
    grid-template-columns: minmax(0, 1fr);
  }
}
.ci-input, .ci-select {
  width: 100%;
  padding: 9px 12px;
  border: 1px solid var(--ci-border-strong);
  border-radius: var(--ci-radius-sm);
  background: var(--ci-surface);
  color: var(--ci-text);
  font-size: 13.5px;
}
.ci-filter-meta {
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 10px;
  font-size: 13px;
  color: var(--ci-text-muted);
}
.ci-link-btn {
  border: 0;
  background: transparent;
  color: var(--ci-primary);
  text-decoration: underline;
  cursor: pointer;
  font-size: 13px;
  padding: 0;
}
.ci-empty-state {
  margin-top: 16px;
  padding: 24px;
  text-align: center;
  border: 1px dashed var(--ci-border-strong);
  border-radius: var(--ci-radius-md);
  color: var(--ci-text-muted);
}
.ci-brand-card {
  display: flex;
  flex-direction: column;
}
.ci-kv-list {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12.5px;
  background: var(--ci-surface-subtle);
  padding: 10px;
  border-radius: var(--ci-radius-sm);
}
.ci-kv-list > div {
  display: flex;
  justify-content: space-between;
  gap: 8px;
}
.ci-kv-list span {
  color: var(--ci-text-weak);
}
</style>
