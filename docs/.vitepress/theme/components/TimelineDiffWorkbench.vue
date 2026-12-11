<script setup lang="ts">
import { ref, computed } from 'vue'
import brandsData from '@data/brands.json'
import priceHistoryData from '@data/price-history.json'
import changeRecords from '@data/change-records.json'
import snapshotsData from '@data/snapshots.json'

const selectedBrand = ref('guangsuyun')
const compareSnapA = ref('guangsuyun')
const compareSnapB = ref('twilight')

const brandPriceSnapshots = computed(() =>
  priceHistoryData.filter(p => p.entityId === selectedBrand.value)
)

const snapA = computed(() => snapshotsData.find(s => s.entityId === compareSnapA.value))
const snapB = computed(() => snapshotsData.find(s => s.entityId === compareSnapB.value))
</script>

<template>
  <div class="ci-workbench">
    <h3 style="margin-top:0;">1. 真实档案变更记录（多来源修订时间轴）</h3>
    <p style="font-size:13.5px;color:var(--ci-text-muted);">
      以下仅列示原始资料核对中存在前后两条真实记录的变更事项；仅有单个时间点记录时，绝不绘制虚假涨跌趋势曲线。
    </p>
    <div class="ci-timeline-list">
      <div v-for="c in changeRecords" :key="c.changeId" class="ci-card" style="padding:14px 16px;">
        <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;">
          <strong>{{ c.brandName }} · {{ c.attribute }}</strong>
          <span class="ci-badge ci-badge-code">{{ c.observedAt }}</span>
        </div>
        <div style="margin:8px 0;font-size:13.5px;">
          <span style="color:var(--ci-status-fail-text);text-decoration:line-through;margin-right:10px;">旧值：{{ c.previousValue }}</span>
          <span style="color:var(--ci-status-ok-text);font-weight:600;">新值：{{ c.newValue }}</span>
        </div>
        <div style="font-size:12.5px;color:var(--ci-text-weak);">说明：{{ c.changeReason }}（来源 {{ c.sourceId }}）</div>
      </div>
    </div>

    <h3 style="margin-top:28px;">2. 单品牌价格快照检查（严格区分单点记录与多点变更）</h3>
    <div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:12px;">
      <label for="tl-brand" style="font-size:13.5px;font-weight:600;">选择品牌：</label>
      <select id="tl-brand" v-model="selectedBrand" class="ci-select" style="max-width:280px;">
        <option v-for="b in brandsData" :key="b.slug" :value="b.slug">{{ b.name }}（{{ b.isHistorical ? '历史档案' : '现行资料' }}）</option>
      </select>
    </div>

    <div class="ci-table-wrap">
      <table class="ci-table">
        <thead>
          <tr>
            <th>套餐名称</th>
            <th>周期</th>
            <th>记录报价</th>
            <th>流量口径</th>
            <th>采集日期</th>
            <th>时间对比状态</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="ph in brandPriceSnapshots" :key="ph.recordId">
            <td>{{ ph.planName }}</td>
            <td>{{ ph.billingCycle }}</td>
            <td class="tnum">{{ ph.observedValue }}</td>
            <td>{{ ph.trafficRaw || '未知 (null)' }} / {{ ph.trafficCycleRaw || '—' }}</td>
            <td class="mono">{{ ph.observedAt }}</td>
            <td>
              <span class="ci-badge" :class="ph.evidenceStatus === 'historical' ? 'ci-badge-warn' : 'ci-badge-neutral'">
                {{ ph.evidenceStatus === 'historical' ? '历史快照' : '单时间点记录（无趋势线）' }}
              </span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <h3 style="margin-top:28px;">3. 资料快照结构对照（V2.2 归档差异检查）</h3>
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:12px;">
      <select v-model="compareSnapA" class="ci-select" style="max-width:240px;" aria-label="快照 A">
        <option v-for="s in snapshotsData" :key="s.entityId" :value="s.entityId">版本 A：{{ s.brandName }}</option>
      </select>
      <select v-model="compareSnapB" class="ci-select" style="max-width:240px;" aria-label="快照 B">
        <option v-for="s in snapshotsData" :key="s.entityId" :value="s.entityId">版本 B：{{ s.brandName }}</option>
      </select>
    </div>
    <div v-if="snapA && snapB" class="ci-table-wrap">
      <table class="ci-table">
        <thead>
          <tr>
            <th>字段</th>
            <th>{{ snapA.brandName }} ({{ snapA.version }})</th>
            <th>{{ snapB.brandName }} ({{ snapB.version }})</th>
            <th>字段差异</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>归档日期</td>
            <td class="mono">{{ snapA.observedAt }}</td>
            <td class="mono">{{ snapB.observedAt }}</td>
            <td>{{ snapA.observedAt === snapB.observedAt ? '同批次' : '日期不同' }}</td>
          </tr>
          <tr>
            <td>归档套餐数</td>
            <td class="tnum">{{ snapA.planCount }}</td>
            <td class="tnum">{{ snapB.planCount }}</td>
            <td>{{ snapA.planCount === snapB.planCount ? '一致' : '存在差异' }}</td>
          </tr>
          <tr>
            <td>线路资料</td>
            <td>{{ snapA.routes.join(' / ') || '未知' }}</td>
            <td>{{ snapB.routes.join(' / ') || '未知' }}</td>
            <td>{{ snapA.routes.join(',') === snapB.routes.join(',') ? '一致' : '不同' }}</td>
          </tr>
          <tr>
            <td>协议资料</td>
            <td>{{ snapA.protocols.join(' / ') || '未知' }}</td>
            <td>{{ snapB.protocols.join(' / ') || '未知' }}</td>
            <td>{{ snapA.protocols.join(',') === snapB.protocols.join(',') ? '一致' : '不同' }}</td>
          </tr>
          <tr>
            <td>第三方订阅支持</td>
            <td>{{ snapA.thirdPartySubStatus }}</td>
            <td>{{ snapB.thirdPartySubStatus }}</td>
            <td>{{ snapA.thirdPartySubStatus === snapB.thirdPartySubStatus ? '一致' : '不同' }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.ci-timeline-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.ci-select {
  width: 100%;
  padding: 9px 12px;
  border: 1px solid var(--ci-border-strong);
  border-radius: var(--ci-radius-sm);
  background: var(--ci-surface);
  color: var(--ci-text);
  font-size: 13.5px;
}
</style>
