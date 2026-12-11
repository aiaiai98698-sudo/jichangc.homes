<script setup lang="ts">
import summaryData from '@data/site-summary.json'

const props = defineProps<{
  chart: 'pricing-monthly' | 'guangsuyun-perf' | 'network-path' | 'evidence-coverage'
}>()

const monthlySample = [
  { name: '快狸·入门', price: 15, gb: 100, slug: 'kuaili' },
  { name: '极连云·基础', price: 18, gb: 100, slug: 'jilianyun' },
  { name: '光年梯·基础', price: 18, gb: 110, slug: 'guangnianti' },
  { name: '无忧链接·基础', price: 19, gb: 100, slug: 'worryfree' },
  { name: '唯兔云·基础', price: 19.9, gb: 100, slug: 'weitu' },
  { name: '暮光加速·基础', price: 20, gb: 120, slug: 'twilight' },
  { name: 'U1S1·基础', price: 20, gb: 120, slug: 'u1s1' },
  { name: '二猫云·基础', price: 20, gb: 130, slug: 'ermaoyun' },
  { name: '一翻云·基础', price: 20, gb: 150, slug: 'yifanyun' },
  { name: '飞猫云·基础', price: 21, gb: 150, slug: 'flycat' },
  { name: '隐形人·基础', price: 24, gb: 144, slug: 'invisible' },
  { name: '光速云·极速版', price: 25, gb: 168, slug: 'guangsuyun' },
]

const gsyPerfText = [
  { region: '香港', rtt: 22, speed: 529 },
  { region: '新加坡', rtt: 46, speed: 387 },
  { region: '日本', rtt: 57, speed: 135 },
  { region: '台湾', rtt: 41, speed: 114 },
  { region: '美国', rtt: 143, speed: 18 },
]
</script>

<template>
  <!-- 1. 月付入门价格零基线条形图 -->
  <div v-if="chart === 'pricing-monthly'" class="dno-frame">
    <div class="dno-header">
      <div>
        <span class="ci-badge ci-badge-code">DNO-05 · 同周期价格对照</span>
        <h3 class="dno-title" style="margin-top:6px;">部分非历史品牌月付入门档实付金额与名义流量对照</h3>
      </div>
      <div class="dno-meta">来源：V2.2 原始档案（2026-12-09）· 仅同为月付周期 · 不含历史4家与仅年付品牌</div>
    </div>

    <svg viewBox="0 0 720 330" width="720" height="330" role="img" aria-label="12家机场月付入门实付价格零基线条形图" style="width:100%;height:auto;display:block;">
      <rect width="720" height="330" fill="#172235" rx="8" />
      <g v-for="(item, idx) in monthlySample" :key="item.slug" :transform="`translate(16, ${16 + idx * 25})`">
        <text x="0" y="15" fill="#F1F5F9" font-size="12" font-family="system-ui, sans-serif">{{ item.name }}</text>
        <line x1="130" y1="0" x2="130" y2="20" stroke="#334155" stroke-width="1" />
        <rect x="132" y="4" :width="item.price * 14" height="13" rx="3" :fill="item.slug === 'guangsuyun' ? '#6EE7B7' : '#8CA9D6'" />
        <text :x="138 + item.price * 14" y="15" fill="#B3C0D1" font-size="11.5" font-family="ui-monospace, monospace">
          ¥{{ item.price }}/月 · {{ item.gb }}GB (约 ¥{{ (item.price / item.gb).toFixed(3) }}/GB)
        </text>
      </g>
    </svg>

    <div class="dno-footer">
      <span>说明：本图仅反映 2026-12-09 档案记录的月付入门标价（零基线比例），不代表现行在售或速度优劣。</span>
      <span class="dno-watermark">查机场 ChaJichang · jichangc.homes</span>
    </div>
  </div>

  <!-- 2. 光速云历史性能文字记录（明确非本站实测） -->
  <div v-else-if="chart === 'guangsuyun-perf'" class="dno-frame">
    <div class="dno-header">
      <div>
        <span class="ci-badge ci-badge-warn">DNO-09 · 历史文字资料（非本站实测）</span>
        <h3 class="dno-title" style="margin-top:6px;">光速云 2026-10-19 非晚高峰历史文字记录吞吐与延迟分布</h3>
      </div>
      <div class="dno-meta">来源：user_supplied 文字记录 · 原始截图与完整测试环境未提供 · 不可用于跨品牌排名</div>
    </div>

    <svg viewBox="0 0 720 190" width="720" height="190" role="img" aria-label="光速云2026-10-19非晚高峰历史文字记录吞吐图" style="width:100%;height:auto;display:block;">
      <rect width="720" height="190" fill="#172235" rx="8" />
      <g v-for="(row, idx) in gsyPerfText" :key="row.region" :transform="`translate(18, ${20 + idx * 32})`">
        <text x="0" y="16" fill="#F1F5F9" font-size="13">{{ row.region }}</text>
        <line x1="70" y1="0" x2="70" y2="24" stroke="#334155" stroke-width="1" />
        <rect x="74" y="4" :width="Math.max(4, row.speed * 0.8)" height="16" rx="3" fill="#54C6A0" />
        <text :x="82 + Math.max(4, row.speed * 0.8)" y="16" fill="#B3C0D1" font-size="12" font-family="ui-monospace, monospace">
          {{ row.speed }} Mbps · 延迟 {{ row.rtt }} ms
        </text>
      </g>
    </svg>

    <div class="ci-table-wrap" style="margin-top:12px;border-color:#334155;">
      <table class="ci-table" style="color:#F1F5F9;">
        <thead>
          <tr>
            <th style="background:#1E2B40;color:#8FE3C8;">地区</th>
            <th style="background:#1E2B40;color:#8FE3C8;">记录延迟</th>
            <th style="background:#1E2B40;color:#8FE3C8;">记录下载</th>
            <th style="background:#1E2B40;color:#8FE3C8;">属性与局限</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="row in gsyPerfText" :key="row.region" style="border-color:#334155;">
            <td>{{ row.region }}</td>
            <td class="tnum">{{ row.rtt }} ms</td>
            <td class="tnum">{{ row.speed }} Mbps</td>
            <td>2026-10-19 非晚高峰历史文字记录，无原图</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="dno-footer">
      <span>整理/制图：查机场 · 原始文字来源保留，不代表晚高峰表现或长期稳定性。</span>
      <span class="dno-watermark">查机场 ChaJichang · jichangc.homes</span>
    </div>
  </div>

  <!-- 3. 通用线路与协议原理示意图 -->
  <div v-else-if="chart === 'network-path'" class="dno-frame">
    <div class="dno-header">
      <div>
        <span class="ci-badge ci-badge-neutral">DNO-03 · 通用技术原理示意（非任何品牌物理拓扑）</span>
        <h3 class="dno-title" style="margin-top:6px;">代理客户端、接入调度、中转/专线与落地出口原理示意</h3>
      </div>
      <div class="dno-meta">属性：illustration · 仅作网络架构科普，不代表某品牌实际机房或物理路由</div>
    </div>

    <svg viewBox="0 0 760 150" width="760" height="150" role="img" aria-label="代理网络连接通用技术原理示意图" style="width:100%;height:auto;display:block;">
      <rect width="760" height="150" fill="#172235" rx="8" />
      <g font-family="system-ui, sans-serif" font-size="12" text-anchor="middle">
        <rect x="20" y="45" width="120" height="58" rx="8" fill="#1E2B40" stroke="#54C6A0" />
        <text x="80" y="70" fill="#F1F5F9" font-weight="700">用户设备与客户端</text>
        <text x="80" y="88" fill="#B3C0D1" font-size="10.5">Clash / sing-box / Xray</text>

        <line x1="140" y1="74" x2="185" y2="74" stroke="#8CA9D6" stroke-width="2" stroke-dasharray="4 3" />

        <rect x="185" y="45" width="130" height="58" rx="8" fill="#1E2B40" stroke="#8CA9D6" />
        <text x="250" y="70" fill="#F1F5F9" font-weight="700">本地接入与境内入口</text>
        <text x="250" y="88" fill="#B3C0D1" font-size="10.5">BGP 多线 / 运营商接入</text>

        <line x1="315" y1="74" x2="365" y2="74" stroke="#6EE7B7" stroke-width="2.5" />

        <rect x="365" y="45" width="160" height="58" rx="8" fill="#1E2B40" stroke="#E7B96B" />
        <text x="445" y="70" fill="#F1F5F9" font-weight="700">跨境传输链路</text>
        <text x="445" y="88" fill="#B3C0D1" font-size="10.5">公网直连 / 中转 / IEPL / IPLC</text>

        <line x1="525" y1="74" x2="575" y2="74" stroke="#8CA9D6" stroke-width="2" stroke-dasharray="4 3" />

        <rect x="575" y="45" width="160" height="58" rx="8" fill="#1E2B40" stroke="#8CA9D6" />
        <text x="655" y="70" fill="#F1F5F9" font-weight="700">境外落地节点与目标</text>
        <text x="655" y="88" fill="#B3C0D1" font-size="10.5">机房IP / 原生IP → 目标服务</text>
      </g>
    </svg>

    <div class="dno-footer">
      <span>图例：虚线表示普通公网或未核实路径，实线示意资料宣称跨境段；真实物理路径须凭独立测试确认。</span>
      <span class="dno-watermark">查机场 ChaJichang · jichangc.homes</span>
    </div>
  </div>

  <!-- 4. 事实证据覆盖度报告 -->
  <div v-else class="dno-frame">
    <div class="dno-header">
      <div>
        <span class="ci-badge ci-badge-code">DNO-12 · 档案数据完整度统计（非品牌质量评分）</span>
        <h3 class="dno-title" style="margin-top:6px;">全库 34 家机场事实覆盖、测速证据与历史归档分布</h3>
      </div>
      <div class="dno-meta">分母：34 家机场品牌 / 374 条事实字段 · 来源：site-summary.json</div>
    </div>

    <div class="ci-grid-4">
      <div style="background:#172235;padding:14px;border-radius:8px;border:1px solid #334155;">
        <div style="font-size:12px;color:#B3C0D1;">已收录品牌总分母</div>
        <div class="tnum" style="font-size:1.6rem;font-weight:800;color:#F1F5F9;">{{ summaryData.brandsCount }} 家</div>
      </div>
      <div style="background:#172235;padding:14px;border-radius:8px;border:1px solid #334155;">
        <div style="font-size:12px;color:#B3C0D1;">含原始测速截图品牌</div>
        <div class="tnum" style="font-size:1.6rem;font-weight:800;color:#54C6A0;">17 家</div>
      </div>
      <div style="background:#172235;padding:14px;border-radius:8px;border:1px solid #334155;">
        <div style="font-size:12px;color:#B3C0D1;">历史归档品牌（待复核）</div>
        <div class="tnum" style="font-size:1.6rem;font-weight:800;color:#E7B96B;">4 家</div>
      </div>
      <div style="background:#172235;padding:14px;border-radius:8px;border:1px solid #334155;">
        <div style="font-size:12px;color:#B3C0D1;">已登记事实冲突项</div>
        <div class="tnum" style="font-size:1.6rem;font-weight:800;color:#F08B94;">{{ summaryData.conflictsCount }} 项</div>
      </div>
    </div>

    <div class="dno-footer">
      <span>说明：17 家含截图 = 2026-08-11 批次 16 家 + 无忧链接 2026-07-18 独立批次。覆盖率仅衡量资料完备程度，不表示安全或稳定性。</span>
      <span class="dno-watermark">查机场 ChaJichang · jichangc.homes</span>
    </div>
  </div>
</template>
