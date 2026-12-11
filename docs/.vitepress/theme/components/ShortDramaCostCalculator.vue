<script setup lang="ts">
import { ref, computed } from 'vue'

const episodes = ref<number | null>(10)
const secondsPerEp = ref<number | null>(60)
const reworkFactor = ref<number | null>(3)
const pricePerSec = ref<number | null>(0.5)
const membershipShare = ref<number | null>(150)
const audioCost = ref<number | null>(100)
const assetCost = ref<number | null>(50)
const laborCost = ref<number | null>(600)
const otherCost = ref<number | null>(0)

const isValidBase = computed(() =>
  episodes.value !== null && episodes.value > 0 &&
  secondsPerEp.value !== null && secondsPerEp.value > 0 &&
  reworkFactor.value !== null && reworkFactor.value >= 1 &&
  pricePerSec.value !== null && pricePerSec.value >= 0
)

const totalGenSeconds = computed(() => {
  if (!isValidBase.value) return null
  return (episodes.value! * secondsPerEp.value! * reworkFactor.value!).toFixed(1)
})

const genBudget = computed(() => {
  if (!isValidBase.value) return null
  return (Number(totalGenSeconds.value) * pricePerSec.value!).toFixed(2)
})

const extraTotal = computed(() => {
  const vals = [membershipShare.value, audioCost.value, assetCost.value, laborCost.value, otherCost.value]
  if (vals.some(v => v === null || isNaN(v) || v < 0)) return null
  return vals.reduce((a, b) => (a || 0) + (b || 0), 0)!.toFixed(2)
})

const totalBudget = computed(() => {
  if (genBudget.value === null || extraTotal.value === null) return null
  return (Number(genBudget.value) + Number(extraTotal.value)).toFixed(2)
})

const perEpisodeCost = computed(() => {
  if (totalBudget.value === null || !episodes.value || episodes.value <= 0) return null
  return (Number(totalBudget.value) / episodes.value).toFixed(2)
})
</script>

<template>
  <div class="ci-workbench">
    <div class="ci-disclosure-line">
      <strong>假设参数声明：</strong>以下默认输入（如每秒 0.5 元、返工系数 3）<strong>纯属计算器演示假设示例，不代表任何 AI 短剧平台的真实报价</strong>；不同币种、积分与会员额度不可直接混用，请填入您核实后的实际单价。本工具不预测播放量、商业回报或回本周期。
    </div>

    <div class="ci-card">
      <div class="ci-grid-3">
        <div>
          <label class="ci-label" for="sd-ep">计划集数（集）</label>
          <input id="sd-ep" v-model.number="episodes" type="number" min="1" step="1" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="sd-sec">每集成片目标秒数（秒）</label>
          <input id="sd-sec" v-model.number="secondsPerEp" type="number" min="1" step="1" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="sd-rw">生成及返工系数（≥1）</label>
          <input id="sd-rw" v-model.number="reworkFactor" type="number" min="1" step="0.1" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="sd-pps">单秒生成单价（同币种）</label>
          <input id="sd-pps" v-model.number="pricePerSec" type="number" min="0" step="0.05" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="sd-mem">会员订阅分摊费用</label>
          <input id="sd-mem" v-model.number="membershipShare" type="number" min="0" step="1" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="sd-aud">配音与音频授权费</label>
          <input id="sd-aud" v-model.number="audioCost" type="number" min="0" step="1" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="sd-ast">素材与字体许可费</label>
          <input id="sd-ast" v-model.number="assetCost" type="number" min="0" step="1" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="sd-lab">人工与后期审校费</label>
          <input id="sd-lab" v-model.number="laborCost" type="number" min="0" step="10" class="ci-input" />
        </div>
        <div>
          <label class="ci-label" for="sd-oth">其他未重复计入费用</label>
          <input id="sd-oth" v-model.number="otherCost" type="number" min="0" step="1" class="ci-input" />
        </div>
      </div>

      <div class="ci-grid-4" style="margin-top:18px;">
        <div class="ci-res-box">
          <span>预计总生成时长</span>
          <strong class="tnum">{{ totalGenSeconds ? `${totalGenSeconds} 秒` : '输入无效' }}</strong>
        </div>
        <div class="ci-res-box">
          <span>预计视频生成费用</span>
          <strong class="tnum">{{ genBudget ? `${genBudget} 元` : '输入无效' }}</strong>
        </div>
        <div class="ci-res-box">
          <span>项目估算总预算</span>
          <strong class="tnum" style="color:var(--ci-primary);">{{ totalBudget ? `${totalBudget} 元` : '输入无效' }}</strong>
        </div>
        <div class="ci-res-box">
          <span>平均每集估算费用</span>
          <strong class="tnum">{{ perEpisodeCost ? `${perEpisodeCost} 元/集` : '输入无效' }}</strong>
        </div>
      </div>
      <p style="font-size:12px;color:var(--ci-text-weak);margin:10px 0 0;">
        公式：预计生成时长 ＝ 集数 × 每集成片秒数 × 返工系数；总预算 ＝ 生成费用 ＋ 会员分摊 ＋ 配音 ＋ 素材 ＋ 人工 ＋ 其他费用。
      </p>
    </div>
  </div>
</template>

<style scoped>
.ci-label { display: block; font-size: 12.5px; font-weight: 700; color: var(--ci-text-muted); margin-bottom: 5px; }
.ci-input { width: 100%; padding: 8px 10px; border: 1px solid var(--ci-border-strong); border-radius: var(--ci-radius-sm); background: var(--ci-bg); color: var(--ci-text); font-size: 13.5px; }
.ci-res-box { padding: 12px; background: var(--ci-surface-subtle); border: 1px solid var(--ci-border); border-radius: var(--ci-radius-sm); display: flex; flex-direction: column; gap: 4px; }
.ci-res-box span { font-size: 12px; color: var(--ci-text-weak); }
.ci-res-box strong { font-size: 1.2rem; }
</style>
