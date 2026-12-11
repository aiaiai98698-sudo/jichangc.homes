<script setup lang="ts">
import { ref, computed } from 'vue'
import factsData from '@data/facts.json'
import brandsData from '@data/brands.json'
import { copyToClipboard } from '../utils/copy'

const brandFilter = ref('all')
const attrFilter = ref('all')
const statusFilter = ref('all')
const query = ref('')
const copiedId = ref('')

const attrOptions = [
  'all',
  '品牌 → 提供 → 套餐',
  '品牌 → 线路 / 协议 / 地区',
  '品牌或套餐 → 客户端 / 订阅条件',
  '品牌 → 性能记录',
  '品牌或套餐 → AI / 流媒体资料',
  '事实 → 限制条件',
  '品牌 → 原始注册或推广入口',
  '品牌 → 优惠码 / 邀请码',
]

const filteredFacts = computed(() => {
  const q = query.value.trim().toLowerCase()
  return factsData.filter(f => {
    if (brandFilter.value !== 'all' && f.entityId !== brandFilter.value) return false
    if (attrFilter.value !== 'all' && f.attribute !== attrFilter.value) return false
    if (statusFilter.value !== 'all' && f.verificationStatus !== statusFilter.value) return false
    if (q) {
      const hay = `${f.factId} ${f.entityName} ${f.attribute} ${f.value} ${f.rawStatus}`.toLowerCase()
      if (!hay.includes(q)) return false
    }
    return true
  })
})

const stats = computed(() => {
  const total = factsData.length
  const pending = factsData.filter(f => f.verificationStatus === 'pending').length
  const historical = factsData.filter(f => f.verificationStatus === 'historical').length
  const conflict = factsData.filter(f => f.verificationStatus === 'conflict').length
  return { total, pending, historical, conflict }
})

async function copyCitation(f: any) {
  const text = `${f.entityName}｜${f.attribute}｜${f.value}｜来源:${f.sourceId}(${f.sourceType})｜记录时间:${f.sourceDate}｜限制:${f.limitations}｜https://jichangc.homes${f.canonicalUrl}`
  const ok = await copyToClipboard(text)
  if (ok) {
    copiedId.value = f.factId
    setTimeout(() => { copiedId.value = '' }, 2000)
  } else {
    copiedId.value = ''
  }
}
</script>

<template>
  <div class="ci-workbench">
    <div class="ci-grid-4" style="margin-bottom:16px;">
      <div class="ci-card" style="padding:14px;">
        <div style="font-size:12px;color:var(--ci-text-weak);">分母：已登记品牌事实字段</div>
        <div class="tnum" style="font-size:1.5rem;font-weight:800;color:var(--ci-primary);">{{ stats.total }}</div>
      </div>
      <div class="ci-card" style="padding:14px;">
        <div style="font-size:12px;color:var(--ci-text-weak);">待独立复核（pending）</div>
        <div class="tnum" style="font-size:1.5rem;font-weight:800;color:var(--ci-status-warn-text);">{{ stats.pending }}</div>
      </div>
      <div class="ci-card" style="padding:14px;">
        <div style="font-size:12px;color:var(--ci-text-weak);">历史档案字段（historical）</div>
        <div class="tnum" style="font-size:1.5rem;font-weight:800;color:var(--ci-text-muted);">{{ stats.historical }}</div>
      </div>
      <div class="ci-card" style="padding:14px;">
        <div style="font-size:12px;color:var(--ci-text-weak);">冲突标注（conflict）</div>
        <div class="tnum" style="font-size:1.5rem;font-weight:800;color:var(--ci-status-fail-text);">{{ stats.conflict }}</div>
      </div>
    </div>

    <p style="font-size:12.5px;color:var(--ci-text-muted);margin:0 0 14px;">
      口径声明：以上计数仅统计当前资料库（34 品牌 × 11 项核心字段 = 374 条）的资料覆盖状态，<strong>不构成品牌稳定性、安全性、速度或推荐度评分</strong>。
    </p>

    <div class="ci-trace-filters">
      <input v-model="query" type="search" class="ci-input" placeholder="检索 factId、值、节点、优惠码或限制…" aria-label="检索事实" />
      <select v-model="brandFilter" class="ci-select" aria-label="选择品牌">
        <option value="all">全部 34 家品牌</option>
        <option v-for="b in brandsData" :key="b.slug" :value="b.slug">{{ String(b.order).padStart(2, '0') }}. {{ b.name }}</option>
      </select>
      <select v-model="attrFilter" class="ci-select" aria-label="选择事实维度">
        <option v-for="a in attrOptions" :key="a" :value="a">{{ a === 'all' ? '全部事实类别' : a }}</option>
      </select>
      <select v-model="statusFilter" class="ci-select" aria-label="选择核验状态">
        <option value="all">全部核验状态</option>
        <option value="pending">待核实 (pending)</option>
        <option value="historical">历史档案 (historical)</option>
        <option value="conflict">存在冲突 (conflict)</option>
      </select>
    </div>

    <div style="font-size:13px;color:var(--ci-text-muted);margin:10px 0;">
      匹配结果：<strong class="tnum">{{ filteredFacts.length }}</strong> 条（展示前 60 条，可按品牌精准筛选）
    </div>

    <div v-if="filteredFacts.length === 0" class="ci-empty-state">
      没有匹配的事实记录，请调整筛选条件。
    </div>

    <div v-else class="ci-fact-list">
      <div v-for="f in filteredFacts.slice(0, 60)" :key="f.factId" class="ci-card ci-fact-item">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;">
          <div>
            <span class="mono" style="font-size:12px;color:var(--ci-secondary);font-weight:700;">{{ f.factId }}</span>
            <strong style="margin-left:8px;color:var(--ci-primary);">{{ f.entityName }}</strong>
            <span style="margin-left:8px;font-size:13px;color:var(--ci-text-muted);">{{ f.attribute }}</span>
          </div>
          <div style="display:flex;gap:6px;align-items:center;">
            <span class="ci-badge ci-badge-neutral">{{ f.sourceType }}</span>
            <span class="ci-badge" :class="f.verificationStatus === 'conflict' ? 'ci-badge-fail' : (f.verificationStatus === 'historical' ? 'ci-badge-warn' : 'ci-badge-code')">
              {{ f.verificationStatus }}
            </span>
          </div>
        </div>
        <p style="margin:8px 0;font-size:14px;color:var(--ci-text);">{{ f.value }}</p>
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;font-size:12px;color:var(--ci-text-weak);">
          <span>资料日期：{{ f.sourceDate }} · 原始标签：{{ f.rawStatus }} · 限制：{{ f.limitations }}</span>
          <div style="display:flex;gap:10px;align-items:center;">
            <a :href="f.canonicalUrl">规范档案 →</a>
            <button type="button" class="ci-btn ci-btn-outline" style="padding:4px 10px;font-size:12px;" @click="copyCitation(f)">
              {{ copiedId === f.factId ? '已复制引用 ✓' : '复制事实引用' }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.ci-trace-filters {
  display: grid;
  grid-template-columns: 1.5fr 1fr 1.2fr 0.9fr;
  gap: 10px;
}
@media (max-width: 900px) {
  .ci-trace-filters {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 520px) {
  .ci-trace-filters {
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
.ci-fact-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.ci-fact-item {
  padding: 14px 16px;
}
.ci-empty-state {
  padding: 24px;
  text-align: center;
  border: 1px dashed var(--ci-border-strong);
  border-radius: var(--ci-radius-md);
  color: var(--ci-text-muted);
}
</style>
