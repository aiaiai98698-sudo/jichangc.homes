<script setup lang="ts">
import { ref, computed } from 'vue'
import summaryData from '@data/site-summary.json'
import brandsData from '@data/brands.json'
import plansData from '@data/plans.json'
import changeRecords from '@data/change-records.json'
import evidenceData from '@data/evidence.json'
import CopyChip from './CopyChip.vue'

const activeArchiveCard = ref<'dossier' | 'price' | 'trace'>('dossier')

const guangsuyun = computed(() => brandsData.find(b => b.slug === 'guangsuyun')!)
const guangsuyunFixedPlans = computed(() => {
  const ids = guangsuyun.value?.fixedShowcasePlanIds || []
  return ids.map(id => plansData.find(p => p.planId === id)).filter(Boolean) as any[]
})

const commercialBrands = computed(() =>
  brandsData.filter(b => b.commercialTier === 'primary' || b.commercialTier === 'featured')
)

const homeFaqs = [
  {
    q: '查机场是什么定位？数据来自哪里？',
    a: '查机场（ChaJichang · C-Insight）是独立中文机场品牌查询、套餐价格核对与事实研究门户。页面标注的每一项数据均来自可追溯的品牌公开资料、用户提供记录、第三方核对文档或保留时间戳的原始测速截图，并严格区分来源属性与核验状态。',
  },
  {
    q: '商业推荐顺序是否等于速度或稳定性排名？',
    a: '不是。首页与推荐页展示的 01–15 品牌顺序属于本站固定商业推广排序；客观价格对照、历史快照与单次实测证据各自独立展示，商业顺序不构成速度、稳定性或服务质量认证。',
  },
  {
    q: '光速云 99 元年付和 147 元一次性套餐有什么区别？',
    a: '根据光速云原始品牌资料：轻量版为 99 元/年（一次支付 99 元，每月重置 69GB 流量，按 12 个月折合 8.25 元/月）；致敬斯诺克 147 永久套餐为 147 元一次性付费，包含 247GB 总流量（原文注明不过期），属于流量总额口径，并非无限流量或品牌永久运营保证。',
  },
  {
    q: '为什么部分品牌注明“历史档案”且不进入现行价格榜？',
    a: '宇宙云、灵动云、浪网与边缘节点目前仅保留 2026-08-09 历史资料记录，当前运营与在售状态尚未独立核验。为防止过时价格误导决策，这 4 家品牌仅作为历史研究档案展示，不纳入现行价格榜。',
  },
]
</script>

<template>
  <div class="ci-home">
    <!-- 1. Archive Intelligence Hero -->
    <section class="ci-hero">
      <div class="ci-container ci-hero-grid">
        <div class="ci-hero-left">
          <div class="ci-hero-eyebrow">
            <span class="ci-badge ci-badge-code">C-INSIGHT · 查有所据</span>
            <span class="ci-badge ci-badge-neutral">Archive Intelligence 研究档案</span>
          </div>
          <p class="ci-hero-slogan">查清每一项，连接更明白。</p>
          <h1 class="ci-hero-h1">
            机场推荐与品牌查询：机场排行榜、套餐价格、线路协议及客户端指南
          </h1>
          <p class="ci-hero-desc">
            查机场提供 {{ summaryData.brandsCount }} 家机场品牌档案、{{ summaryData.rawPriceTableRows }} 条原始含价格记录、{{ summaryData.brandFactsCount }} 条事实溯源、{{ summaryData.clientsCount }} 款跨平台客户端核查及 {{ summaryData.evidenceImagesCount }} 张保留时间戳的原始测速/解锁证据，帮助你在核对真实条件后独立决策。
          </p>
          <div class="ci-hero-actions">
            <a href="/recommend/" class="ci-btn ci-btn-primary">查看机场推荐列表</a>
            <a href="/archive/" class="ci-btn ci-btn-outline">检索 34 家品牌档案</a>
            <a href="/facts/" class="ci-btn ci-btn-outline">C-Trace 事实溯源</a>
          </div>
        </div>

        <!-- 右侧原创层叠数字档案视觉（轻量交互，明确为数据模型示意） -->
        <div class="ci-hero-right" aria-label="数字档案三层结构交互预览">
          <div class="ci-stack-tabs" role="tablist">
            <button
              type="button"
              role="tab"
              :aria-selected="activeArchiveCard === 'dossier'"
              class="ci-stack-tab"
              :class="{ active: activeArchiveCard === 'dossier' }"
              @click="activeArchiveCard = 'dossier'"
            >
              01 品牌档案卡
            </button>
            <button
              type="button"
              role="tab"
              :aria-selected="activeArchiveCard === 'price'"
              class="ci-stack-tab"
              :class="{ active: activeArchiveCard === 'price' }"
              @click="activeArchiveCard = 'price'"
            >
              02 价格记录卡
            </button>
            <button
              type="button"
              role="tab"
              :aria-selected="activeArchiveCard === 'trace'"
              class="ci-stack-tab"
              :class="{ active: activeArchiveCard === 'trace' }"
              @click="activeArchiveCard = 'trace'"
            >
              03 事实来源卡
            </button>
          </div>

          <div class="ci-archive-stack">
            <svg class="ci-stack-lines" viewBox="0 0 380 280" width="380" height="280" aria-hidden="true">
              <path d="M 32 42 L 348 42 M 32 42 L 32 238 M 348 42 L 348 238" stroke="#C2D2CC" stroke-width="1" stroke-dasharray="4 4" fill="none" />
              <circle cx="32" cy="42" r="4" fill="#174C48" />
              <circle cx="348" cy="42" r="4" fill="#538B7B" />
              <line x1="60" y1="140" x2="320" y2="140" stroke="#DCE5E1" stroke-width="1" />
            </svg>

            <div class="ci-stack-card" :class="{ 'is-front': activeArchiveCard === 'dossier' }" @click="activeArchiveCard = 'dossier'">
              <div class="ci-stack-card-head">
                <span class="mono" style="font-size:12px;color:var(--ci-primary);font-weight:700;">C-ARC-01 · 品牌实体档案</span>
                <span class="ci-badge ci-badge-ok">第一主推</span>
              </div>
              <div class="ci-stack-card-body">
                <strong>光速云 · guangsuyun</strong>
                <p>资料记载 2020 年运营 · IEPL / 部分套餐 IPLC / VLESS · 7 档归档套餐 · 自研客户端及 Clash / Shadowrocket</p>
                <div class="ci-stack-meta">
                  <CopyChip text="AMM" prefix="优惠码：" label="复制" />
                  <span>资料状态：user_supplied</span>
                </div>
              </div>
            </div>

            <div class="ci-stack-card" :class="{ 'is-front': activeArchiveCard === 'price' }" @click="activeArchiveCard = 'price'">
              <div class="ci-stack-card-head">
                <span class="mono" style="font-size:12px;color:var(--ci-primary);font-weight:700;">C-PRC-01 · 固定口径价格卡</span>
                <span class="ci-badge ci-badge-neutral">月付 → 年付 → 一次</span>
              </div>
              <div class="ci-stack-card-body">
                <div class="ci-mini-price-row tnum"><span>极速版（月付）</span><strong>¥25 / 168GB</strong></div>
                <div class="ci-mini-price-row tnum"><span>量子版（月付）</span><strong>¥68 / 568GB</strong></div>
                <div class="ci-mini-price-row tnum"><span>轻量版（年付）</span><strong>¥99 / 69GB·月</strong></div>
                <div class="ci-mini-price-row tnum"><span>147永久（一次性）</span><strong>¥147 / 247GB总量</strong></div>
              </div>
            </div>

            <div class="ci-stack-card" :class="{ 'is-front': activeArchiveCard === 'trace' }" @click="activeArchiveCard = 'trace'">
              <div class="ci-stack-card-head">
                <span class="mono" style="font-size:12px;color:var(--ci-primary);font-weight:700;">C-TRC-01 · 事实证据溯源卡</span>
                <span class="ci-badge ci-badge-warn">review-required</span>
              </div>
              <div class="ci-stack-card-body">
                <p style="margin:0 0 6px;">证据批次：2026-08-11 测速截图（54节点 SS）+ 2026-08-19 三网/VLESS（62/70节点）</p>
                <div class="ci-stack-meta">
                  <span>局限：单次快照，不代表长期稳定性</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. 实时数据底座索引条（全部读取自 site-summary.json） -->
    <section class="ci-stats-strip">
      <div class="ci-container ci-grid-4">
        <a href="/archive/" class="ci-stat-box">
          <span class="ci-stat-num tnum">{{ summaryData.brandsCount }}</span>
          <span class="ci-stat-label">机场品牌数字档案</span>
          <span class="ci-stat-sub">{{ summaryData.commercialRecommendedCount }} 家商业推荐 + {{ summaryData.otherListedCount }} 家其他收录</span>
        </a>
        <a href="/prices/" class="ci-stat-box">
          <span class="ci-stat-num tnum">{{ summaryData.rawPriceTableRows }}</span>
          <span class="ci-stat-label">含价格原始表记录</span>
          <span class="ci-stat-sub">共 {{ summaryData.totalStructuredPlans }} 条结构化套餐条目</span>
        </a>
        <a href="/clients/" class="ci-stat-box">
          <span class="ci-stat-num tnum">{{ summaryData.clientsCount }}</span>
          <span class="ci-stat-label">全平台代理客户端</span>
          <span class="ci-stat-sub">覆盖 Windows / macOS / Android / iOS / Linux / OpenWrt</span>
        </a>
        <a href="/facts/" class="ci-stat-box">
          <span class="ci-stat-num tnum">{{ summaryData.rawTotalEntities }}</span>
          <span class="ci-stat-label">全库原始实体档案</span>
          <span class="ci-stat-sub">{{ summaryData.brandFactsCount }} 条事实 · {{ summaryData.questionsCount }} 条问答 · 12 大矩阵</span>
        </a>
      </div>
    </section>

    <!-- 3. 第一主推：光速云旗舰品牌研究 + 固定四档 -->
    <section class="ci-section">
      <div class="ci-container">
        <div class="ci-section-head">
          <div>
            <span class="ci-badge ci-badge-ok">第一商业主推 · C-ARC-01</span>
            <h2>光速云旗舰品牌研究与固定四档套餐</h2>
            <p class="ci-section-sub">
              资料记载 2020 年运营 · IEPL 专线与企业级内网专线 · 部分套餐支持 IPLC 与 VLESS · 优惠码 <code class="mono">AMM</code>（适用范围以官方结算为准）。
            </p>
          </div>
          <div style="display:flex;gap:10px;flex-wrap:wrap;">
            <a href="/brands/guangsuyun/" class="ci-btn ci-btn-outline">阅读万字旗舰档案</a>
            <a
              :href="guangsuyun.affiliateUrl"
              target="_blank"
              rel="nofollow sponsored noopener"
              class="ci-btn ci-btn-primary"
            >
              前往光速云注册入口 ↗
            </a>
          </div>
        </div>

        <p class="ci-disclosure-line">
          商业披露：含推广链接，通过链接注册可能为本站带来佣金。下方为首页固定四档代表套餐（固定顺序：月付 → 年付 → 一次性，不因用户画像动态排序）；完整七档与四批次实测截图请查看 <a href="/brands/guangsuyun/">光速云完整品牌档案</a>。
        </p>

        <div class="ci-grid-4">
          <div v-for="plan in guangsuyunFixedPlans" :key="plan.planId" class="ci-card ci-plan-card">
            <div class="ci-plan-top">
              <span class="ci-badge ci-badge-code">{{ plan.billingCycleRaw }}</span>
              <span class="ci-badge ci-badge-neutral">{{ plan.trafficCycleRaw }}</span>
            </div>
            <h3 class="ci-plan-name">{{ plan.name.replace('光速云·', '') }}</h3>
            <div class="ci-plan-price tnum">
              <span class="ci-price-val">{{ plan.priceRaw }}</span>
              <span v-if="plan.yearlyEquivalentMonthlyCny" class="ci-price-eq">折合 ¥{{ plan.yearlyEquivalentMonthlyCny }}/月（实付 ¥{{ plan.priceCny }}）</span>
            </div>
            <div class="ci-plan-traffic tnum">
              流量额度：<strong>{{ plan.trafficRaw }}</strong>
            </div>
            <p class="ci-plan-note">
              <template v-if="plan.billingCycle === 'one-time'">一次性总额 247GB，原文注明不过期，非无限流量保证。</template>
              <template v-else-if="plan.billingCycle === 'yearly'">按年实付 ¥99，不参与常规折上折。</template>
              <template v-else-if="plan.name.includes('极速版')">原资料列全球 IPLC、1 倍倍率、单节点最高 2.5Gbps 标称规格。</template>
              <template v-else>高流量月付档，支持半年 9 折 / 年付 8 折等阶梯规则待结算页核对。</template>
            </p>
            <a
              :href="guangsuyun.affiliateUrl"
              target="_blank"
              rel="nofollow sponsored noopener"
              class="ci-btn ci-btn-outline"
              style="width:100%;margin-top:auto;"
            >
              查看入口（优惠码 AMM）
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- 4. 固定商业推荐清单（01–15）与全库分隔说明 -->
    <section class="ci-section ci-section-alt">
      <div class="ci-container">
        <div class="ci-section-head">
          <div>
            <h2>商业推荐清单（01–15 固定展示顺序）</h2>
            <p class="ci-section-sub">
              严格按指定商业顺序展示，不构成速度、稳定性或服务质量排名；客观价格对比与 19 家普通收录请进入 <a href="/archive/">C-Archive 品牌检索库</a>。
            </p>
          </div>
          <a href="/recommend/" class="ci-btn ci-btn-outline">进入推荐与排序口径说明 →</a>
        </div>

        <div class="ci-table-wrap" style="background:var(--ci-surface);">
          <table class="ci-table">
            <thead>
              <tr>
                <th>序</th>
                <th>品牌</th>
                <th>研究重点</th>
                <th>线路 / 协议资料</th>
                <th>优惠码</th>
                <th>档案与入口</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="b in commercialBrands" :key="b.slug">
                <td class="mono tnum">{{ String(b.order).padStart(2, '0') }}</td>
                <td>
                  <a :href="b.canonicalUrl" style="font-weight:700;">{{ b.name }}</a>
                  <span v-if="b.order === 1" class="ci-badge ci-badge-ok" style="margin-left:6px;">主推</span>
                </td>
                <td style="font-size:13px;color:var(--ci-text-muted);">{{ b.researchFocus }}</td>
                <td style="font-size:13px;">
                  {{ b.routesReported.join(' / ') || '待核实' }} · {{ b.protocolsReported.join(' / ') || '待核实' }}
                </td>
                <td class="mono">
                  <CopyChip v-if="b.promoCode" :text="b.promoCode" label="复制" />
                  <span v-else>—</span>
                </td>
                <td style="white-space:nowrap;">
                  <a :href="b.canonicalUrl" style="margin-right:10px;">档案评测</a>
                  <a
                    v-if="b.ctaEnabled"
                    :href="b.affiliateUrl"
                    target="_blank"
                    rel="nofollow sponsored noopener"
                    style="font-size:12.5px;color:var(--ci-secondary);"
                  >推广入口 ↗</a>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
        <p style="font-size:12.5px;color:var(--ci-text-weak);margin:8px 0 0;">
          含推广链接，通过链接注册可能为本站带来佣金。所有条目当前状态均为原始资料归档待独立复核，详见每家品牌规范页。
        </p>
      </div>
    </section>

    <!-- 5. 查机场八大原创工程矩阵 -->
    <section class="ci-section">
      <div class="ci-container">
        <div class="ci-section-head">
          <div>
            <h2>查机场八大原创研究工程</h2>
            <p class="ci-section-sub">每个模块均对应真实静态页面、统一 JSON 数据底座与可复核工具。</p>
          </div>
        </div>
        <div class="ci-grid-4">
          <a href="/archive/" class="ci-card ci-eng-card">
            <span class="mono ci-eng-code">C-Archive</span>
            <h3>全品牌数字档案</h3>
            <p>34 家品牌档案、别名、固定套餐、历史状态与原创评测。</p>
          </a>
          <a href="/facts/" class="ci-card ci-eng-card">
            <span class="mono ci-eng-code">C-Trace</span>
            <h3>事实溯源工作台</h3>
            <p>374 条品牌事实、来源属性、核验状态与一键标准引用。</p>
          </a>
          <a href="/timeline/" class="ci-card ci-eng-card">
            <span class="mono ci-eng-code">C-Timeline</span>
            <h3>历史价格与版本轴</h3>
            <p>价格快照档案、修订变更记录与双版本差异字段对比。</p>
          </a>
          <a href="/check/" class="ci-card ci-eng-card">
            <span class="mono ci-eng-code">C-Check</span>
            <h3>客户端与条件核查</h3>
            <p>基于资料的平台、内核、协议、订阅格式兼容规则查询。</p>
          </a>
          <a href="/compare/" class="ci-card ci-eng-card">
            <span class="mono ci-eng-code">C-Compare</span>
            <h3>品牌横向对照台</h3>
            <p>支持 2–4 家品牌/套餐并列比对、高亮差异与本地导出。</p>
          </a>
          <a href="/intel/" class="ci-card ci-eng-card">
            <span class="mono ci-eng-code">C-Intel</span>
            <h3>公开情报与风险库</h3>
            <p>跑路预警边界、假测速识别、免费机场与长期订阅风险。</p>
          </a>
          <a href="/ai/short-drama/" class="ci-card ci-eng-card">
            <span class="mono ci-eng-code">C-Creator</span>
            <h3>AI 工具与短剧工坊</h3>
            <p>45 款 AI 工具 + 40 款短剧工具、9 步流程与成本计算器。</p>
          </a>
          <a href="/clients/" class="ci-card ci-eng-card">
            <span class="mono ci-eng-code">C-Library</span>
            <h3>客户端百科与资源</h3>
            <p>28 款代理客户端、线路协议百科、排错库与 48 项免费资源。</p>
          </a>
        </div>
      </div>
    </section>

    <!-- 6. 近期实际资料更新 & 实测证据快照 -->
    <section class="ci-section ci-section-alt">
      <div class="ci-container ci-grid-2">
        <div class="ci-card">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
            <h2 style="margin:0;font-size:1.2rem;">近期实际资料变更记录</h2>
            <a href="/timeline/" style="font-size:13px;">全部时间轴 →</a>
          </div>
          <p style="font-size:13px;color:var(--ci-text-muted);margin:0 0 12px;">
            仅展示原始档案核对中真实发生的资料修订与仓库迁移，不虚构每日更新日志。
          </p>
          <ul class="ci-change-list">
            <li v-for="c in changeRecords" :key="c.changeId">
              <div style="display:flex;justify-content:space-between;gap:8px;">
                <strong>{{ c.brandName }} · {{ c.attribute }}</strong>
                <span class="mono" style="font-size:12px;color:var(--ci-text-weak);">{{ c.observedAt }}</span>
              </div>
              <div style="font-size:13px;color:var(--ci-text-muted);margin-top:4px;">
                {{ c.previousValue }} → {{ c.newValue }}
              </div>
            </li>
          </ul>
        </div>

        <div class="ci-card">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
            <h2 style="margin:0;font-size:1.2rem;">实测截图证据与工具入口</h2>
            <a href="/evidence/" style="font-size:13px;">全部 {{ evidenceData.length }} 张截图 →</a>
          </div>
          <p style="font-size:13px;color:var(--ci-text-muted);margin:0 0 12px;">
            完整保留 2026-08-11（16 家节点测速 PNG）、2026-07-18（无忧链接 2 张）及 2026-08-19（光速云 5 张三网/VLESS 解锁图），统一标注测试时间、协议与局限。
          </p>
          <div class="ci-grid-2" style="gap:10px;">
            <a href="/prices/ranking/" class="ci-mini-tile">
              <strong>套餐价格对比</strong>
              <span>区分月付 / 年付 / 一次性口径</span>
            </a>
            <a href="/tools/" class="ci-mini-tile">
              <strong>预算与流量计算</strong>
              <span>名义单 GB 成本与可用月数估算</span>
            </a>
            <a href="/network/iepl-iplc/" class="ci-mini-tile">
              <strong>IEPL 与 IPLC 百科</strong>
              <span>线路原理示意与标称带宽边界</span>
            </a>
            <a href="/diagnostics/" class="ci-mini-tile">
              <strong>故障诊断排查</strong>
              <span>节点超时、订阅失败与 TUN 问题</span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- 7. 首页核心常见问题 (AEO) -->
    <section class="ci-section">
      <div class="ci-container">
        <h2 style="margin-bottom:16px;">常见问题与口径说明</h2>
        <div class="ci-grid-2">
          <div v-for="(faq, i) in homeFaqs" :key="i" class="ci-card">
            <h3 style="margin:0 0 8px;font-size:1rem;color:var(--ci-primary);">{{ faq.q }}</h3>
            <p style="margin:0;font-size:14px;color:var(--ci-text-muted);">{{ faq.a }}</p>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.ci-hero {
  background: linear-gradient(180deg, #E7F0ED 0%, #F7FAF9 100%);
  border-bottom: 1px solid var(--ci-border);
  padding: 44px 0 40px;
}
.ci-hero-grid {
  display: grid;
  grid-template-columns: 1.15fr 0.95fr;
  gap: 32px;
  align-items: center;
}
@media (max-width: 960px) {
  .ci-hero-grid {
    grid-template-columns: minmax(0, 1fr);
  }
}
.ci-hero-eyebrow {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 12px;
}
.ci-hero-slogan {
  margin: 0 0 8px;
  font-size: 16px;
  font-weight: 700;
  color: var(--ci-secondary);
}
.ci-hero-h1 {
  margin: 0 0 14px;
  font-size: clamp(1.65rem, 2.8vw, 2.35rem);
  line-height: 1.28;
  color: var(--ci-primary);
}
.ci-hero-desc {
  margin: 0 0 22px;
  font-size: 15.5px;
  color: var(--ci-text-muted);
  line-height: 1.7;
}
.ci-hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}
.ci-stack-tabs {
  display: flex;
  gap: 6px;
  margin-bottom: 10px;
  flex-wrap: wrap;
}
.ci-stack-tab {
  border: 1px solid var(--ci-border-strong);
  background: var(--ci-surface);
  color: var(--ci-text-muted);
  padding: 6px 12px;
  border-radius: var(--ci-radius-sm);
  font-size: 12.5px;
  font-weight: 600;
  cursor: pointer;
}
.ci-stack-tab.active {
  background: var(--ci-primary);
  color: #FFFFFF;
  border-color: var(--ci-primary);
}
.ci-archive-stack {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.ci-stack-lines {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 0;
}
.ci-stack-card {
  position: relative;
  z-index: 1;
  background: rgba(255, 255, 255, 0.88);
  border: 1px solid var(--ci-border);
  border-radius: var(--ci-radius-md);
  padding: 13px 16px;
  cursor: pointer;
  transition: transform 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease;
}
.ci-stack-card.is-front {
  background: var(--ci-surface);
  border-color: var(--ci-primary);
  box-shadow: var(--ci-shadow-md);
  transform: translateX(-4px);
}
.ci-stack-card-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin-bottom: 6px;
}
.ci-stack-card-body p {
  margin: 4px 0 6px;
  font-size: 13px;
  color: var(--ci-text-muted);
}
.ci-stack-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  font-size: 12px;
  color: var(--ci-text-weak);
  font-family: var(--ci-font-mono);
}
.ci-mini-price-row {
  display: flex;
  justify-content: space-between;
  font-size: 13px;
  padding: 2px 0;
  border-bottom: 1px dashed var(--ci-border);
}
.ci-mini-price-row:last-child {
  border-bottom: 0;
}
.ci-stats-strip {
  background: var(--ci-surface);
  border-bottom: 1px solid var(--ci-border);
  padding: 20px 0;
}
.ci-stat-box {
  display: flex;
  flex-direction: column;
  padding: 12px 14px;
  border: 1px solid var(--ci-border);
  border-radius: var(--ci-radius-md);
  background: var(--ci-bg);
  text-decoration: none !important;
}
.ci-stat-box:hover {
  border-color: var(--ci-primary);
}
.ci-stat-num {
  font-size: 1.85rem;
  font-weight: 800;
  color: var(--ci-primary);
  line-height: 1.15;
}
.ci-stat-label {
  font-size: 14px;
  font-weight: 700;
  color: var(--ci-text);
  margin-top: 4px;
}
.ci-stat-sub {
  font-size: 12px;
  color: var(--ci-text-weak);
  margin-top: 2px;
}
.ci-section {
  padding: 40px 0;
}
.ci-section-alt {
  background: var(--ci-surface-subtle);
  border-top: 1px solid var(--ci-border);
  border-bottom: 1px solid var(--ci-border);
}
.ci-section-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 14px;
  margin-bottom: 18px;
}
.ci-section-head h2 {
  margin: 6px 0 4px;
  font-size: 1.45rem;
  color: var(--ci-primary);
}
.ci-section-sub {
  margin: 0;
  font-size: 14.5px;
  color: var(--ci-text-muted);
}
.ci-disclosure-line {
  font-size: 13px;
  color: var(--ci-text-muted);
  background: var(--ci-surface-mist);
  border-left: 3px solid var(--ci-primary);
  padding: 9px 14px;
  border-radius: 0 var(--ci-radius-sm) var(--ci-radius-sm) 0;
  margin: 0 0 18px;
}
.ci-plan-card {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.ci-plan-top {
  display: flex;
  justify-content: space-between;
  gap: 6px;
}
.ci-plan-name {
  margin: 0;
  font-size: 1.1rem;
  color: var(--ci-text);
}
.ci-price-val {
  display: block;
  font-size: 1.5rem;
  font-weight: 800;
  color: var(--ci-primary);
}
.ci-price-eq {
  display: block;
  font-size: 12px;
  color: var(--ci-text-muted);
  margin-top: 2px;
}
.ci-plan-traffic {
  font-size: 14px;
  color: var(--ci-text);
  padding: 8px 10px;
  background: var(--ci-surface-subtle);
  border-radius: var(--ci-radius-sm);
}
.ci-plan-note {
  margin: 0;
  font-size: 12.5px;
  color: var(--ci-text-muted);
  line-height: 1.55;
}
.ci-eng-card {
  display: flex;
  flex-direction: column;
  gap: 6px;
  text-decoration: none !important;
  transition: border-color 0.15s ease;
}
.ci-eng-card:hover {
  border-color: var(--ci-primary);
}
.ci-eng-code {
  font-size: 12px;
  font-weight: 700;
  color: var(--ci-secondary);
}
.ci-eng-card h3 {
  margin: 0;
  font-size: 1.05rem;
  color: var(--ci-primary);
}
.ci-eng-card p {
  margin: 0;
  font-size: 13px;
  color: var(--ci-text-muted);
}
.ci-change-list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.ci-change-list li {
  padding-bottom: 10px;
  border-bottom: 1px dashed var(--ci-border);
}
.ci-change-list li:last-child {
  border-bottom: 0;
  padding-bottom: 0;
}
.ci-mini-tile {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding: 12px;
  border: 1px solid var(--ci-border);
  border-radius: var(--ci-radius-sm);
  background: var(--ci-bg);
  text-decoration: none !important;
}
.ci-mini-tile:hover {
  border-color: var(--ci-primary);
}
.ci-mini-tile strong {
  font-size: 14px;
  color: var(--ci-primary);
}
.ci-mini-tile span {
  font-size: 12px;
  color: var(--ci-text-muted);
}
</style>
