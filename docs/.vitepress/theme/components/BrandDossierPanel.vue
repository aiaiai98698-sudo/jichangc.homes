<script setup lang="ts">
import { computed, ref } from 'vue'
import brandsData from '@data/brands.json'
import plansData from '@data/plans.json'
import factsData from '@data/facts.json'
import evidenceData from '@data/evidence.json'
import CopyChip from './CopyChip.vue'
import { copyToClipboard } from '../utils/copy'

const props = defineProps<{ slug: string }>()
const copiedFact = ref('')

const brand = computed(() => brandsData.find(b => b.slug === props.slug)!)
const plans = computed(() => plansData.filter(p => p.brandId === props.slug))
const facts = computed(() => factsData.filter(f => f.entityId === props.slug))
const evidences = computed(() => evidenceData.filter(e => e.brandId === props.slug))

async function copyFact(f: any) {
  const txt = `${f.entityName}｜${f.attribute}｜${f.value}｜来源:${f.sourceType}｜日期:${f.sourceDate}｜https://jichangc.homes${f.canonicalUrl}`
  const ok = await copyToClipboard(txt)
  if (!ok) return
  copiedFact.value = f.factId
  setTimeout(() => { copiedFact.value = '' }, 2000)
}
</script>

<template>
  <div v-if="brand" class="ci-dossier-panel">
    <!-- 状态与商业入口栏 -->
    <div class="ci-card" style="background:var(--ci-surface-subtle);margin-bottom:20px;">
      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;">
        <div>
          <div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:6px;">
            <span class="ci-badge ci-badge-code">C-ARC-{{ String(brand.order).padStart(2, '0') }}</span>
            <span v-if="brand.order === 1" class="ci-badge ci-badge-ok">第一主推品牌</span>
            <span v-else-if="brand.isHistorical" class="ci-badge ci-badge-warn">历史档案（不入现行榜）</span>
            <span v-else-if="brand.commercialTier === 'featured'" class="ci-badge ci-badge-code">重点商业推荐 #{{ brand.order }}</span>
            <span v-else class="ci-badge ci-badge-neutral">其他收录 #{{ brand.order }}</span>
            <span class="ci-badge ci-badge-neutral">核验状态：{{ brand.verificationStatus }}</span>
          </div>
          <div style="font-size:13.5px;color:var(--ci-text-muted);">
            资料记载运营：<strong>{{ brand.foundedYear ? `${brand.foundedYear} 年` : '未明示' }}</strong>
            · 优惠码：<CopyChip v-if="brand.promoCode" :text="brand.promoCode" label="复制" /><code v-else class="mono">无</code>
            · 支付方式：{{ brand.paymentMethods || '待核实' }}
          </div>
        </div>
        <div v-if="brand.ctaEnabled">
          <a
            :href="brand.affiliateUrl"
            target="_blank"
            rel="nofollow sponsored noopener"
            class="ci-btn ci-btn-primary"
          >
            前往 {{ brand.name }} 注册入口 ↗
          </a>
        </div>
        <div v-else class="ci-badge ci-badge-warn">
          历史或未核验入口已暂停直接购买 CTA
        </div>
      </div>
      <p style="margin:10px 0 0;font-size:12px;color:var(--ci-text-weak);">
        商业披露：含推广链接，通过链接注册可能为本站带来佣金。原始入口：<code>{{ brand.affiliateUrl || '未提供' }}</code>（归属与有效性待发布前人工核验）。
      </p>
    </div>

    <!-- 归档套餐结构化表 -->
    <h3 id="pricing">结构化套餐与价格归档（共 {{ plans.length }} 条记录）</h3>
    <div class="ci-table-wrap">
      <table class="ci-table">
        <thead>
          <tr>
            <th>套餐名称</th>
            <th>付款周期</th>
            <th>价格记录</th>
            <th>折合参考 / 单GB名义成本</th>
            <th>流量与重置周期</th>
            <th>数据口径</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in plans" :key="p.planId">
            <td><strong>{{ p.name }}</strong></td>
            <td>{{ p.billingCycleRaw }}</td>
            <td class="tnum"><strong>{{ p.priceRaw }}</strong></td>
            <td class="tnum" style="font-size:12.5px;">
              <div v-if="p.yearlyEquivalentMonthlyCny">折合 ¥{{ p.yearlyEquivalentMonthlyCny }}/月</div>
              <div v-if="p.nominalPerGbCny">约 ¥{{ p.nominalPerGbCny }}/GB</div>
              <div v-if="!p.yearlyEquivalentMonthlyCny && !p.nominalPerGbCny">—</div>
            </td>
            <td>{{ p.trafficRaw || '未知 (null)' }} / {{ p.trafficCycleRaw || '未知' }}</td>
            <td>
              <span class="ci-badge" :class="p.isHistorical ? 'ci-badge-warn' : 'ci-badge-neutral'">
                {{ p.isRawPriceTableRow ? (p.isHistorical ? '历史表行' : 'V2.2原始表行') : '仅摘要折算' }}
              </span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- C-Trace 11项事实表 -->
    <h3 id="evidence">C-Trace 品牌事实溯源表（{{ facts.length }} 项）</h3>
    <div class="ci-table-wrap">
      <table class="ci-table">
        <thead>
          <tr>
            <th>事实 ID</th>
            <th>维度</th>
            <th>档案记录值</th>
            <th>状态</th>
            <th>引用</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="f in facts" :key="f.factId">
            <td class="mono" style="font-size:12px;">{{ f.factId }}</td>
            <td style="font-size:13px;white-space:nowrap;">{{ f.attribute }}</td>
            <td style="font-size:13px;">{{ f.value }}</td>
            <td><span class="ci-badge ci-badge-neutral">{{ f.rawStatus }}</span></td>
            <td>
              <button type="button" class="ci-btn ci-btn-outline" style="padding:3px 8px;font-size:11.5px;" @click="copyFact(f)">
                {{ copiedFact === f.factId ? '已复制' : '引用' }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- 原始测试/解锁截图证据 -->
    <template v-if="evidences.length > 0">
      <h3>原始节点测速与解锁截图证据（{{ evidences.length }} 份）</h3>
      <p style="font-size:13px;color:var(--ci-text-muted);">
        所有截图均为保留时间戳的只读原始证据（当前审核状态：<code class="mono">review-required</code>），仅反映截图时刻与对应测试环境，不代表长期稳定性、全区解锁或严格横向排名。
      </p>
      <div class="ci-grid-2">
        <figure v-for="ev in evidences" :key="ev.evidenceId" class="ci-card" style="margin:0;padding:14px;min-width:0;">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:6px;margin-bottom:8px;">
            <span class="ci-badge ci-badge-code" style="white-space:normal;">{{ ev.displayDate }} · {{ ev.protocolDisplayed }}</span>
            <span class="ci-badge ci-badge-warn">{{ ev.reviewStatus }}</span>
          </div>
          <a :href="ev.file" target="_blank" rel="noopener noreferrer">
            <img
              :src="ev.file"
              :alt="ev.alt"
              loading="lazy"
              width="560"
              height="700"
              style="width:100%;height:auto;border-radius:6px;border:1px solid var(--ci-border);"
            />
          </a>
          <figcaption style="margin-top:8px;font-size:12.5px;color:var(--ci-text-muted);line-height:1.55;">
            {{ ev.caption }}
            <div v-if="ev.reviewNote" style="margin-top:4px;color:var(--ci-status-warn-text);">复核提示：{{ ev.reviewNote }}</div>
          </figcaption>
        </figure>
      </div>
    </template>
  </div>
</template>
