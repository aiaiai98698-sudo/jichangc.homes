<script setup lang="ts">
import { ref, computed } from 'vue'

const symptom = ref('timeout')

const CASES: Record<string, { title: string; answerFirst: string; checks: string[]; reversible: string[]; warn: string }> = {
  timeout: {
    title: '节点全部超时 / 延迟显示 -1 或 Timeout',
    answerFirst: '优先检查本机系统时间偏差（TLS/VLESS 对时间误差通常要求 ≤ 30–60 秒）、订阅是否过期或流量耗尽，以及本地是否同时开启了多个代理软件或系统 VPN。',
    checks: ['核对电脑/手机系统时间是否与网络标准时间同步（自动校准时区）。', '确认当前套餐未超过设备同时在线上限，且账户仍有可用流量。', '检查是否同时开启了其他代理软件、浏览器插件代理或系统级 VPN。', '切换 Wi-Fi 与蜂窝移动网络对比，判断是否为局部运营商/路由器阻断。'],
    reversible: ['先执行一次“更新订阅”获取最新节点端口与域名配置。', '临时切换为系统代理模式测试基础网页连通性，排查后再决定是否开启 TUN。', '记录出现超时的具体节点名与时间点，勿轻信未经核实的一键重置脚本。'],
    warn: '单次或单节点超时不能直接推断整家机场停运或跑路。',
  },
  subfail: {
    title: '订阅导入失败 / 订阅更新报错',
    answerFirst: '常见原因为客户端与订阅格式不匹配（例如将仅支持 V2Ray URI 的链接当成 Clash YAML 导入）、机场仅提供自研客户端不支持第三方订阅，或订阅地址本身临时无法直连。',
    checks: ['在 C-Check 兼容核查台确认该品牌和对应套餐是否支持第三方订阅（例如快狸仅限一次性套餐）。', '核对复制订阅 URL 时是否夹带前后空格、换行符或缺失参数。', '检查客户端内核版本是否支持该协议（如 Hysteria 2 或 VLESS Reality 需较新 Mihomo/Xray/sing-box 内核）。'],
    reversible: ['不要将私人订阅地址粘贴到不明第三方在线转换网站。', '联系该品牌官方工单核对最新订阅域名或改用官方允许的客户端。'],
    warn: '切勿为了解决订阅问题而下载来历不明的修改版/破解版客户端。',
  },
  tun: {
    title: '开启 TUN 模式后断网或部分软件无法联网',
    answerFirst: 'TUN 模式通过创建虚拟网卡接管系统流量，需要管理员/Root 权限；常见故障来自网卡权限不足、DNS 接管冲突、路由回环或与其他安全软件冲突。',
    checks: ['确认 Windows/macOS 客户端是否以管理员权限或已安装服务模式（Service Mode）运行。', '检查是否启用了局域网共享或与企业内网 VPN 发生路由表冲突。', '查看客户端内置 DNS 设置是否被本地安全软件或系统 DoH 覆盖。'],
    reversible: ['先关闭 TUN 模式并退回“系统代理”恢复基础网络访问。', '在修改 DNS 或虚拟网卡前记录原始网络适配器配置，以便一键还原。'],
    warn: '本工具不自动修改您的系统网络配置，所有操作均应可逆。',
  },
  ai: {
    title: 'AI 工具（ChatGPT / Claude / Gemini）登录失败或提示地区限制',
    answerFirst: 'AI 平台返回 HTTP 401/403/429 或地区不支持提示时，应区分“官方支持地区资格”、“账号风控状态”与“当前出口节点 IP 地区/声誉”，不能全部归因于机场节点。',
    checks: ['先查阅 OpenAI、Anthropic、Google 官方支持国家/地区列表确认账户所在地合规性。', '核对 HTTP 状态码：401 为认证失效，403 常为地区/风控拦截，429 为配额或速率限制，5xx 为官方服务端波动。', '检查浏览器指纹、时区与当前节点出口地区是否一致，避免频繁跨洲切换节点登录同一账号。'],
    reversible: ['清理对应站点 Cookie 后使用纯净浏览器配置窗口重新核验官方错误提示。', '遵守平台服务条款，不使用来历不明的共享付费账号。'],
    warn: '本站不保证任何机场能解决官方地区限制、实名认证或账号风控问题。',
  },
}

const current = computed(() => CASES[symptom.value])
</script>

<template>
  <div class="ci-workbench">
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px;">
      <button v-for="(val, key) in CASES" :key="key" type="button" class="ci-btn" :class="symptom === key ? 'ci-btn-primary' : 'ci-btn-outline'" @click="symptom = key">
        {{ val.title.split(' / ')[0] }}
      </button>
    </div>

    <div class="ci-card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
        <h3 style="margin:0;color:var(--ci-primary);">{{ current.title }}</h3>
        <span class="ci-badge ci-badge-neutral">规则式排查指南 · 不扫描本机</span>
      </div>
      <div class="ci-disclosure-line" style="margin-bottom:14px;">
        <strong>直接答案（Answer-First）：</strong>{{ current.answerFirst }}
      </div>
      <div class="ci-grid-2">
        <div>
          <h4 style="margin:0 0 8px;font-size:14px;color:var(--ci-primary);">建议检查顺序</h4>
          <ol style="margin:0;padding-left:20px;font-size:13.5px;">
            <li v-for="(c, i) in current.checks" :key="i" style="margin-bottom:6px;">{{ c }}</li>
          </ol>
        </div>
        <div>
          <h4 style="margin:0 0 8px;font-size:14px;color:var(--ci-primary);">安全可逆处理步骤</h4>
          <ul style="margin:0;padding-left:20px;font-size:13.5px;">
            <li v-for="(r, i) in current.reversible" :key="i" style="margin-bottom:6px;">{{ r }}</li>
          </ul>
          <p style="margin:10px 0 0;font-size:12.5px;color:var(--ci-status-warn-text);">风险边界：{{ current.warn }}</p>
        </div>
      </div>
    </div>
  </div>
</template>
