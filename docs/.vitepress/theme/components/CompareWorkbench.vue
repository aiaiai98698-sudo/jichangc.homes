<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import brandsData from '@data/brands.json'
import plansData from '@data/plans.json'
import evidenceData from '@data/evidence.json'
import CopyChip from './CopyChip.vue'
import { copyToClipboard } from '../utils/copy'

const selectedSlugs = ref<string[]>(['guangsuyun', 'twilight', 'xingdaomeng'])
const onlyDiffs = ref(false)
const copied = ref(false)
const savedNotice = ref(false)

function toggleBrand(slug: string) {
  const idx = selectedSlugs.value.indexOf(slug)
  if (idx >= 0) {
    if (selectedSlugs.value.length > 2) {
      selectedSlugs.value.splice(idx, 1)
    }
  } else if (selectedSlugs.value.length < 4) {
    selectedSlugs.value.push(slug)
  }
}

const comparedBrands = computed(() =>
  selectedSlugs.value.map(s => brandsData.find(b => b.slug === s)).filter(Boolean) as any[]
)

function getPlanSnippet(slug: string, cycle: string) {
  const ps = plansData.filter(p => p.brandId === slug && p.billingCycle === cycle)
  if (!ps.length) return '未知 / 未提供'
  return ps.map(p => `${p.name}: ${p.priceRaw} (${p.trafficRaw || '未知'})`).slice(0, 2).join('；')
}

function getOneTimeSnippet(slug: string) {
  return getPlanSnippet(slug, 'one-time')
}

function getEvidenceCount(slug: string) {
  const cnt = evidenceData.filter(e => e.brandId === slug).length
  return cnt > 0 ? `${cnt} 张截图证据` : '无独立原始截图'
}

const rows = computed(() => {
  const raw = [
    { key: 'archiveStatus', label: '档案与时间状态', fn: (b: any) => b.isHistorical ? '历史档案 (2026-08-09)' : '用户/公开资料 (2026-12-09)' },
    { key: 'founded', label: '资料记载运营时间', fn: (b: any) => b.foundedYear ? `${b.foundedYear} 年` : '未明示' },
    { key: 'monthly', label: '月付代表套餐', fn: (b: any) => getPlanSnippet(b.slug, 'monthly') },
    { key: 'yearly', label: '年付代表套餐', fn: (b: any) => {
      const y = getPlanSnippet(b.slug, 'yearly')
      if (y !== '未知 / 未提供') return y
      return getPlanSnippet(b.slug, 'yearly_monthly_equivalent_only')
    }},
    { key: 'onetime', label: '一次性不限时套餐', fn: (b: any) => getOneTimeSnippet(b.slug) },
    { key: 'routes', label: '线路资料', fn: (b: any) => b.routesReported.join(' / ') || '未明示' },
    { key: 'protocols', label: '协议资料', fn: (b: any) => b.protocolsReported.join(' / ') || '未明示' },
    { key: 'clients', label: '客户端与订阅条件', fn: (b: any) => b.clientSummary || '资料未提供' },
    { key: 'promo', label: '优惠码资料', fn: (b: any) => b.promoCode || '未提供' },
    { key: 'evidence', label: '原始实测截图', fn: (b: any) => getEvidenceCount(b.slug) },
    { key: 'limits', label: '核查限制与冲突', fn: (b: any) => b.limitsNote || '详见品牌档案' },
  ]
  if (!onlyDiffs.value) return raw
  return raw.filter(r => {
    const vals = comparedBrands.value.map(b => r.fn(b))
    return new Set(vals).size > 1
  })
})

async function copyMarkdown() {
  const headers = ['比较维度', ...comparedBrands.value.map(b => b.name)]
  const lines = [
    `| ${headers.join(' | ')} |`,
    `| ${headers.map(() => '---').join(' | ')} |`,
    ...rows.value.map(r => `| ${r.label} | ${comparedBrands.value.map(b => r.fn(b)).join(' | ')} |`),
  ]
  const ok = await copyToClipboard(lines.join('\n'))
  if (!ok) return
  copied.value = true
  setTimeout(() => { copied.value = false }, 2000)
}

function saveLocal() {
  try {
    localStorage.setItem('ci_compare_slugs', JSON.stringify(selectedSlugs.value))
    savedNotice.value = true
    setTimeout(() => { savedNotice.value = false }, 2000)
  } catch {}
}

onMounted(() => {
  try {
    const saved = localStorage.getItem('ci_compare_slugs')
    if (saved) {
      const arr = JSON.parse(saved)
      if (Array.isArray(arr) && arr.length >= 2 && arr.length <= 4) {
        selectedSlugs.value = arr
      }
    }
  } catch {}
})
</script>

<template>
  <div class="ci-workbench">
    <p style="font-size:13.5px;color:var(--ci-text-muted);margin-top:0;">
      主动选择 <strong>2–4 家</strong> 品牌进行客观事实对照。本工具不生成虚构综合评分；不同日期与测试条件的数据不混排为优劣排名。
    </p>

    <div class="ci-brand-pills" role="group" aria-label="选择 2 至 4 个品牌进行对比">
      <button
        v-for="b in brandsData"
        :key="b.slug"
        type="button"
        class="ci-pill-btn"
        :class="{ active: selectedSlugs.includes(b.slug) }"
        :disabled="!selectedSlugs.includes(b.slug) && selectedSlugs.length >= 4"
        @click="toggleBrand(b.slug)"
      >
        {{ b.name }}
      </button>
    </div>

    <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;margin:14px 0;">
      <label style="display:inline-flex;align-items:center;gap:6px;font-size:13.5px;cursor:pointer;">
        <input v-model="onlyDiffs" type="checkbox" />
        <span>仅显示存在差异的字段</span>
      </label>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button type="button" class="ci-btn ci-btn-outline" style="padding:6px 12px;font-size:13px;" @click="copyMarkdown">
          {{ copied ? '已复制 Markdown ✓' : '复制对比表格' }}
        </button>
        <button type="button" class="ci-btn ci-btn-outline" style="padding:6px 12px;font-size:13px;" @click="saveLocal">
          {{ savedNotice ? '已保存至本地 ✓' : '保存当前组合' }}
        </button>
      </div>
    </div>

    <div class="ci-table-wrap">
      <table class="ci-table">
        <thead>
          <tr>
            <th style="min-width:140px;">事实维度</th>
            <th v-for="b in comparedBrands" :key="b.slug" style="min-width:190px;">
              <a :href="b.canonicalUrl">{{ b.name }}</a>
            </th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="r in rows" :key="r.key">
            <td style="font-weight:700;color:var(--ci-primary);">{{ r.label }}</td>
            <td v-for="b in comparedBrands" :key="b.slug + r.key" style="font-size:13.5px;">
              <CopyChip v-if="r.key === 'promo' && b.promoCode" :text="b.promoCode" label="复制" />
              <template v-else>{{ r.fn(b) }}</template>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.ci-brand-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.ci-pill-btn {
  padding: 5px 10px;
  border-radius: 999px;
  border: 1px solid var(--ci-border);
  background: var(--ci-surface);
  color: var(--ci-text-muted);
  font-size: 12.5px;
  cursor: pointer;
}
.ci-pill-btn.active {
  background: var(--ci-primary);
  color: #FFFFFF;
  border-color: var(--ci-primary);
}
.ci-pill-btn:disabled {
  opacity: 0.45;
  cursor: not-allowed;
}
</style>
