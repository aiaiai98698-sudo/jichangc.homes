<script setup lang="ts">
import { ref, computed } from 'vue'
import brandsData from '@data/brands.json'
import clientsData from '@data/clients.json'
import plansData from '@data/plans.json'

const brandId = ref('guangsuyun')
const planId = ref('all')
const platform = ref('Windows')
const clientId = ref('clash-verge-rev')
const protocol = ref('VLESS')

const brand = computed(() => brandsData.find(b => b.slug === brandId.value)!)
const brandPlans = computed(() => plansData.filter(p => p.brandId === brandId.value))
const client = computed(() => clientsData.find(c => c.clientId === clientId.value)!)

const platformClients = computed(() =>
  clientsData.filter(c => c.platforms.some(p => p.toLowerCase().includes(platform.value.toLowerCase())))
)

const evaluation = computed(() => {
  const b = brand.value
  const c = client.value
  if (!b || !c) return null

  const reasons: string[] = []
  let status: 'supported' | 'conditional' | 'unsupported' | 'unknown' = 'unknown'
  let label = '资料不足 / 未知'

  const clientOnPlatform = c.platforms.some(p => p.toLowerCase().includes(platform.value.toLowerCase()))
  if (!clientOnPlatform) {
    status = 'unsupported'
    label = '客户端不支持所选系统平台'
    reasons.push(`${c.name} 官方收录平台为 ${c.platforms.join('、')}，不包含 ${platform.value}。`)
  } else if (b.slug === 'kuaili') {
    status = 'conditional'
    label = '有条件支持（仅限一次性套餐）'
    reasons.push('快狸原始档案注明“第三方订阅仅限一次性套餐”，周期套餐需核对官方客户端政策。')
  } else if (b.slug === 'worryfree') {
    status = 'conditional'
    label = '资料存在冲突（待核实）'
    reasons.push('无忧链接历史汇总与专属客户端正文存在冲突，不能自动确认第三方 Clash/通用订阅兼容性。')
  } else if (b.thirdPartySubStatus === 'reported') {
    if (b.protocolsReported.length && !b.protocolsReported.some(p => p.toLowerCase() === protocol.value.toLowerCase())) {
      status = 'conditional'
      label = '品牌资料未列该协议'
      reasons.push(`${b.name} 当前资料记载协议为 ${b.protocolsReported.join(' / ')}，未明确记载 ${protocol.value}；但第三方订阅支持状况为“资料记载支持”。`)
    } else {
      status = 'supported'
      label = '品牌资料记载支持（需核对具体套餐）'
      reasons.push(`${b.name} 资料记载支持第三方订阅或 Clash/Shadowrocket；${c.name} 官方资料支持 ${platform.value}。`)
    }
  } else {
    status = 'unknown'
    label = '资料不足 / 尚未测试'
    reasons.push(`${b.name} 未在原始档案中明确说明第三方订阅格式兼容性（客户端字段：${b.clientSummary}）。未知不代表不支持。`)
  }

  return {
    status,
    label,
    reasons,
    clientUrl: c.officialUrl,
    brandUrl: b.canonicalUrl,
  }
})
</script>

<template>
  <div class="ci-workbench">
    <div class="ci-disclosure-line" style="margin-bottom:16px;">
      规则边界说明：本工具为<strong>基于档案资料的规则式核查工具</strong>，不连接用户设备、不扫描本地配置、不请求私人订阅地址，也不表示对实时节点或所有套餐兼容性的绝对保证。
    </div>

    <div class="ci-check-grid">
      <div>
        <label class="ci-label" for="ck-brand">1. 选择机场品牌</label>
        <select id="ck-brand" v-model="brandId" class="ci-select" @change="planId = 'all'">
          <option v-for="b in brandsData" :key="b.slug" :value="b.slug">{{ b.name }}</option>
        </select>
      </div>
      <div>
        <label class="ci-label" for="ck-plan">2. 选择套餐</label>
        <select id="ck-plan" v-model="planId" class="ci-select">
          <option value="all">品牌整体资料</option>
          <option v-for="p in brandPlans" :key="p.planId" :value="p.planId">{{ p.name }} ({{ p.priceRaw }})</option>
        </select>
      </div>
      <div>
        <label class="ci-label" for="ck-os">3. 操作系统</label>
        <select id="ck-os" v-model="platform" class="ci-select">
          <option value="Windows">Windows</option>
          <option value="macOS">macOS</option>
          <option value="Android">Android</option>
          <option value="iOS">iOS / iPadOS</option>
          <option value="Linux">Linux</option>
          <option value="OpenWrt">OpenWrt</option>
        </select>
      </div>
      <div>
        <label class="ci-label" for="ck-client">4. 目标客户端（28 款）</label>
        <select id="ck-client" v-model="clientId" class="ci-select">
          <option v-for="c in clientsData" :key="c.clientId" :value="c.clientId">
            {{ c.name }}（{{ c.platforms.join('/') }}）
          </option>
        </select>
      </div>
      <div>
        <label class="ci-label" for="ck-proto">5. 关注协议</label>
        <select id="ck-proto" v-model="protocol" class="ci-select">
          <option value="VLESS">VLESS</option>
          <option value="Shadowsocks">Shadowsocks</option>
          <option value="Trojan">Trojan</option>
          <option value="VMess">VMess</option>
          <option value="Hysteria 2">Hysteria 2</option>
        </select>
      </div>
    </div>

    <div v-if="evaluation" class="ci-card" style="margin-top:18px;border-left:4px solid var(--ci-primary);">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
        <h3 style="margin:0;font-size:1.1rem;">核查结论：{{ evaluation.label }}</h3>
        <span
          class="ci-badge"
          :class="evaluation.status === 'supported' ? 'ci-badge-ok' : (evaluation.status === 'conditional' ? 'ci-badge-warn' : (evaluation.status === 'unsupported' ? 'ci-badge-fail' : 'ci-badge-neutral'))"
        >
          {{ evaluation.status }}
        </span>
      </div>
      <ul style="margin:10px 0;padding-left:20px;">
        <li v-for="(r, idx) in evaluation.reasons" :key="idx" style="font-size:14px;">{{ r }}</li>
        <li style="font-size:13.5px;color:var(--ci-text-muted);">
          客户端资料日期：{{ client.checkedAt }} · 适用限制：{{ brand.limitsNote || '需结合具体套餐条件核对' }}
        </li>
      </ul>
      <div style="display:flex;gap:12px;flex-wrap:wrap;font-size:13.5px;">
        <a :href="evaluation.brandUrl">查看 {{ brand.name }} 完整档案 →</a>
        <a :href="`/clients/#${client.clientId}`">查看 {{ client.name }} 客户端档案 →</a>
        <a href="/network/">协议与内核区别百科 →</a>
      </div>
    </div>

    <div style="margin-top:20px;">
      <div style="font-size:13.5px;font-weight:700;margin-bottom:8px;">{{ platform }} 平台已收录客户端参考（{{ platformClients.length }} 款）：</div>
      <div style="display:flex;flex-wrap:wrap;gap:6px;">
        <button
          v-for="pc in platformClients"
          :key="pc.clientId"
          type="button"
          class="ci-cat-chip"
          :class="{ active: clientId === pc.clientId }"
          @click="clientId = pc.clientId"
        >
          {{ pc.name }}
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.ci-check-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
}
@media (max-width: 780px) {
  .ci-check-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 520px) {
  .ci-check-grid {
    grid-template-columns: minmax(0, 1fr);
  }
}
.ci-label {
  display: block;
  font-size: 12.5px;
  font-weight: 700;
  color: var(--ci-text-muted);
  margin-bottom: 5px;
}
.ci-select {
  width: 100%;
  padding: 9px 10px;
  border: 1px solid var(--ci-border-strong);
  border-radius: var(--ci-radius-sm);
  background: var(--ci-surface);
  color: var(--ci-text);
  font-size: 13.5px;
}
.ci-cat-chip {
  border: 1px solid var(--ci-border);
  background: var(--ci-surface-subtle);
  color: var(--ci-text-muted);
  font-size: 12.5px;
  padding: 4px 10px;
  border-radius: 999px;
  cursor: pointer;
}
.ci-cat-chip.active {
  background: var(--ci-primary);
  color: #FFFFFF;
  border-color: var(--ci-primary);
}
</style>
