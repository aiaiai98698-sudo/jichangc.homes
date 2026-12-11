<script setup lang="ts">
import { ref, computed } from 'vue'
import plansData from '@data/plans.json'

const props = defineProps<{
  defaultCycle?: string
  excludeHistorical?: boolean
}>()

const cycleFilter = ref(props.defaultCycle || 'all')
const query = ref('')
const hideHistorical = ref(props.excludeHistorical ?? true)

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase()
  return plansData.filter((p: any) => {
    if (hideHistorical.value && p.isHistorical) return false
    if (cycleFilter.value !== 'all') {
      if (cycleFilter.value === 'yearly_group') {
        if (!['yearly', 'yearly_monthly_equivalent_only'].includes(p.billingCycle)) return false
      } else if (p.billingCycle !== cycleFilter.value) {
        return false
      }
    }
    if (q) {
      const hay = `${p.brandName} ${p.name} ${p.priceRaw} ${p.trafficRaw || ''}`.toLowerCase()
      if (!hay.includes(q)) return false
    }
    return true
  })
})
</script>

<template>
  <div class="ci-workbench">
    <div style="display:grid;grid-template-columns:1.5fr 1fr auto;gap:10px;align-items:center;margin-bottom:12px;" class="ci-plan-filters">
      <input v-model="query" type="search" class="ci-input" placeholder="搜索品牌或套餐名（如 光速云、轻量版、147、100GB）…" aria-label="检索套餐" />
      <select v-model="cycleFilter" class="ci-input" aria-label="按计费周期筛选">
        <option value="all">全部计费周期（{{ plansData.length }} 条记录）</option>
        <option value="monthly">仅月付套餐</option>
        <option value="quarterly">仅季付套餐</option>
        <option value="semiannual">仅半年付套餐</option>
        <option value="yearly_group">年付及年付折算摘要</option>
        <option value="one-time">一次性不限时流量</option>
      </select>
      <label style="display:inline-flex;align-items:center;gap:6px;font-size:13px;white-space:nowrap;cursor:pointer;">
        <input v-model="hideHistorical" type="checkbox" />
        <span>排除 4 家历史档案</span>
      </label>
    </div>

    <div style="font-size:13px;color:var(--ci-text-muted);margin-bottom:10px;">
      匹配显示 <strong class="tnum">{{ filtered.length }}</strong> 条记录（其中含原始表行 {{ filtered.filter((x: any) => x.isRawPriceTableRow).length }} 条）。
    </div>

    <div class="ci-table-wrap">
      <table class="ci-table">
        <thead>
          <tr>
            <th>品牌</th>
            <th>套餐名称</th>
            <th>付款周期</th>
            <th>记录报价</th>
            <th>折合 / 名义单GB</th>
            <th>流量与周期</th>
            <th>来源状态</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in filtered" :key="p.planId">
            <td><a :href="`/brands/${p.brandId}/`" style="font-weight:700;">{{ p.brandName }}</a></td>
            <td>{{ p.name }}</td>
            <td>{{ p.billingCycleRaw }}</td>
            <td class="tnum"><strong>{{ p.priceRaw }}</strong></td>
            <td class="tnum" style="font-size:12.5px;">
              <div v-if="p.yearlyEquivalentMonthlyCny">折合 ¥{{ p.yearlyEquivalentMonthlyCny }}/月</div>
              <div v-if="p.nominalPerGbCny">约 ¥{{ p.nominalPerGbCny }}/GB</div>
              <div v-if="!p.yearlyEquivalentMonthlyCny && !p.nominalPerGbCny">—</div>
            </td>
            <td>{{ p.trafficRaw || 'null' }} · {{ p.trafficCycleRaw || '未知' }}</td>
            <td>
              <span class="ci-badge" :class="p.isHistorical ? 'ci-badge-warn' : 'ci-badge-neutral'">
                {{ p.isHistorical ? '历史归档' : (p.isRawPriceTableRow ? '原始表行' : '摘要参考') }}
              </span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.ci-input { width: 100%; padding: 9px 12px; border: 1px solid var(--ci-border-strong); border-radius: var(--ci-radius-sm); background: var(--ci-surface); color: var(--ci-text); font-size: 13.5px; }
@media (max-width: 720px) {
  .ci-plan-filters { grid-template-columns: minmax(0, 1fr) !important; }
}
</style>
