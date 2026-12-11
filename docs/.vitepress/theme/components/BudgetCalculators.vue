<script setup lang="ts">
import { ref, computed } from 'vue'
import plansData from '@data/plans.json'

const props = defineProps<{ defaultTab?: 'budget' | 'traffic' | 'cost' }>()
const activeTab = ref<'budget' | 'traffic' | 'cost'>(props.defaultTab || 'budget')

// Tab 1: Budget
const monthlyPrice = ref<number | null>(25)
const yearlyPrice = ref<number | null>(99)

const annualFromMonthly = computed(() => {
  if (monthlyPrice.value === null || isNaN(monthlyPrice.value) || monthlyPrice.value <= 0) return null
  return (monthlyPrice.value * 12).toFixed(2)
})
const monthlyFromYearly = computed(() => {
  if (yearlyPrice.value === null || isNaN(yearlyPrice.value) || yearlyPrice.value <= 0) return null
  return (yearlyPrice.value / 12).toFixed(2)
})

// Tab 2: One-time traffic months
const oneTimeTotalGb = ref<number | null>(247)
const oneTimePrice = ref<number | null>(147)
const expectedMonthlyGb = ref<number | null>(30)

const estMonths = computed(() => {
  if (!oneTimeTotalGb.value || !expectedMonthlyGb.value || oneTimeTotalGb.value <= 0 || expectedMonthlyGb.value <= 0) return null
  return (oneTimeTotalGb.value / expectedMonthlyGb.value).toFixed(1)
})
const oneTimeUnitCost = computed(() => {
  if (!oneTimePrice.value || !oneTimeTotalGb.value || oneTimePrice.value <= 0 || oneTimeTotalGb.value <= 0) return null
  return (oneTimePrice.value / oneTimeTotalGb.value).toFixed(3)
})

// Tab 3: Nominal per-GB cost from real plan or custom input
const selectedPlanId = ref('guangsuyun-p01')
const selectedPlan = computed(() => plansData.find(p => p.planId === selectedPlanId.value))
const cycleActualPay = ref<number | null>(25)
const cycleNominalGb = ref<number | null>(168)

function syncPlan() {
  const p = selectedPlan.value
  if (!p) return
  cycleActualPay.value = p.priceCny ?? null
  if (p.trafficGb && p.billingCycle === 'yearly' && p.trafficCycleRaw?.includes('每月')) {
    cycleNominalGb.value = p.trafficGb * 12
  } else {
    cycleNominalGb.value = p.trafficGb ?? null
  }
}

const nominalCostPerGb = computed(() => {
  if (!cycleActualPay.value || !cycleNominalGb.value || cycleActualPay.value <= 0 || cycleNominalGb.value <= 0) return null
  return (cycleActualPay.value / cycleNominalGb.value).toFixed(3)
})

const validPlans = computed(() =>
  plansData.filter(p => p.priceCny && p.trafficGb && !p.isHistorical).slice(0, 60)
)
</script>

<template>
  <div class="ci-workbench">
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px;">
      <button type="button" class="ci-btn" :class="activeTab === 'budget' ? 'ci-btn-primary' : 'ci-btn-outline'" @click="activeTab = 'budget'">
        月付 vs 年付预算计算
      </button>
      <button type="button" class="ci-btn" :class="activeTab === 'traffic' ? 'ci-btn-primary' : 'ci-btn-outline'" @click="activeTab = 'traffic'">
        一次性流量可用月数估算
      </button>
      <button type="button" class="ci-btn" :class="activeTab === 'cost' ? 'ci-btn-primary' : 'ci-btn-outline'" @click="activeTab = 'cost'">
        名义单 GB 流量成本计算
      </button>
    </div>

    <div v-if="activeTab === 'budget'" class="ci-card">
      <h3 style="margin-top:0;">月付年度预算与年付折合月价计算</h3>
      <div class="ci-grid-2">
        <div>
          <label class="ci-label" for="calc-mo">输入月付实际价格（元/月）</label>
          <input id="calc-mo" v-model.number="monthlyPrice" type="number" min="0" step="0.1" class="ci-input" />
          <p class="ci-calc-result">
            月付年度总预算：<strong class="tnum">{{ annualFromMonthly ? `¥${annualFromMonthly}` : '参数不足或无效（须大于 0）' }}</strong>
            <br /><span class="ci-calc-note">公式：月付金额 × 12（假设连续 12 个月购买且价格不变）</span>
          </p>
        </div>
        <div>
          <label class="ci-label" for="calc-yr">输入年付实际一次支付金额（元/年）</label>
          <input id="calc-yr" v-model.number="yearlyPrice" type="number" min="0" step="0.1" class="ci-input" />
          <p class="ci-calc-result">
            年付折合月价：<strong class="tnum">{{ monthlyFromYearly ? `¥${monthlyFromYearly} / 月` : '参数不足或无效（须大于 0）' }}</strong>
            <br /><span class="ci-calc-note">公式：年付实付 ÷ 12（提示：仍需一次性支出全年款项）</span>
          </p>
        </div>
      </div>
    </div>

    <div v-else-if="activeTab === 'traffic'" class="ci-card">
      <h3 style="margin-top:0;">一次性不限时套餐可用月数估算</h3>
      <div class="ci-grid-3">
        <div>
          <label class="ci-label" for="ot-gb">一次性总流量（GB）</label>
          <input id="ot-gb" v-model.number="oneTimeTotalGb" type="number" min="0" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="ot-price">实际支付金额（元）</label>
          <input id="ot-price" v-model.number="oneTimePrice" type="number" min="0" step="0.1" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="ot-use">您的预计月度流量（GB/月）</label>
          <input id="ot-use" v-model.number="expectedMonthlyGb" type="number" min="0" class="ci-input" />
        </div>
      </div>
      <div class="ci-calc-result" style="margin-top:14px;">
        <div>预计可用月数：<strong class="tnum">{{ estMonths ? `约 ${estMonths} 个月` : '无法计算（总量与预计月用量须大于 0）' }}</strong></div>
        <div>名义一次性单价：<strong class="tnum">{{ oneTimeUnitCost ? `¥${oneTimeUnitCost} / GB` : '无法计算' }}</strong></div>
        <div class="ci-calc-note">局限：仅为按用户输入用量的数学估算，不代表对服务商运营期限或无倍率扣减的承诺。</div>
      </div>
    </div>

    <div v-else class="ci-card">
      <h3 style="margin-top:0;">周期名义每 GB 流量成本计算器</h3>
      <div style="margin-bottom:12px;">
        <label class="ci-label" for="sel-plan">快捷载入已收录非历史套餐（或下方手动输入）：</label>
        <select id="sel-plan" v-model="selectedPlanId" class="ci-input" @change="syncPlan">
          <option v-for="p in validPlans" :key="p.planId" :value="p.planId">
            {{ p.brandName }} · {{ p.name }}（{{ p.priceRaw }} / {{ p.trafficRaw }} {{ p.trafficCycleRaw || '' }}）
          </option>
        </select>
      </div>
      <div class="ci-grid-2">
        <div>
          <label class="ci-label" for="cp-pay">周期实际付款金额（元）</label>
          <input id="cp-pay" v-model.number="cycleActualPay" type="number" min="0" step="0.1" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="cp-gb">该付款周期内明确可用名义流量总和（GB）</label>
          <input id="cp-gb" v-model.number="cycleNominalGb" type="number" min="0" class="ci-input" />
        </div>
      </div>
      <div class="ci-calc-result" style="margin-top:14px;">
        名义每 GB 成本：<strong class="tnum">{{ nominalCostPerGb ? `¥${nominalCostPerGb} / GB` : '缺少有效参数（金额与流量须大于 0）' }}</strong>
        <div class="ci-calc-note">说明：月度重置未用完流量不跨月结转；节点存在高倍率时实际消耗成本会高于名义成本。</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.ci-label { display: block; font-size: 13px; font-weight: 700; color: var(--ci-text-muted); margin-bottom: 6px; }
.ci-input { width: 100%; padding: 9px 12px; border: 1px solid var(--ci-border-strong); border-radius: var(--ci-radius-sm); background: var(--ci-bg); color: var(--ci-text); font-size: 14px; }
.ci-calc-result { margin-top: 12px; padding: 12px; background: var(--ci-surface-subtle); border-radius: var(--ci-radius-sm); font-size: 14px; }
.ci-calc-note { font-size: 12px; color: var(--ci-text-weak); }
</style>
