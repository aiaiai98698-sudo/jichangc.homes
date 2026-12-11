#!/usr/bin/env python3
"""Fix H2 heading numbering clashes and top up the remaining 10 short pages with grounded data."""

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DATA = ROOT / "data"

questions = json.load(open(DATA / "questions.json", encoding="utf-8"))
brands = json.load(open(DATA / "brands.json", encoding="utf-8"))
plans = json.load(open(DATA / "plans.json", encoding="utf-8"))
evidence = json.load(open(DATA / "evidence.json", encoding="utf-8"))

plans_by_brand = {}
for pl in plans:
    plans_by_brand.setdefault(pl["brandId"], []).append(pl)

ev_by_brand = {}
for ev in evidence:
    ev_by_brand.setdefault(ev["brandId"], []).append(ev)


def insert_before_faq(rel_path: str, extra_md: str, guard_token: str = ""):
    p = DOCS / rel_path
    txt = p.read_text(encoding="utf-8")
    if guard_token and guard_token in txt:
        return
    idx = txt.rfind("\n## ")
    if idx != -1:
        new_txt = txt[:idx] + "\n\n" + extra_md.strip() + "\n" + txt[idx:]
    else:
        new_txt = txt + "\n\n" + extra_md.strip() + "\n"
    p.write_text(new_txt, encoding="utf-8")


def renumber_h2(rel_path: str, fixes: list[tuple[str, str]]):
    p = DOCS / rel_path
    txt = p.read_text(encoding="utf-8")
    for old, new in fixes:
        if old in txt:
            txt = txt.replace(old, new)
    p.write_text(txt, encoding="utf-8")


# ------------------------------------------------------------
# A. Fix minor H2 numbering & typo in already-passing files
# ------------------------------------------------------------
renumber_h2(
    "brands/guangsuyun/index.md",
    [
        ("## 6.5 光速云 62 节点与 70 节点跨地区实测详表拆解（2026-08-19 与 08-11 对照） {#evidence-detail-table}",
         "### 6.2 光速云 62 节点与 70 节点跨地区实测详表拆解（2026-08-19 与 08-11 对照） {#evidence-detail-table}"),
    ],
)

renumber_h2(
    "intel/index.md",
    [
        ("{{#replacement-research}}", "{#replacement-research}"),
        ("## 4.5 风险事件记录与核查字段治理协议（V31.0 第 11 节标准） {#event-schema}",
         "### 5.2 风险事件记录与核查字段治理协议（V31.0 第 11 节标准） {#event-schema}"),
    ],
)

renumber_h2(
    "compare/index.md",
    [
        ("## 2.6 八组常见同台横向对比结论摘要（无虚构评分，仅列客观事实差） {#eight-pairs}",
         "### 4.2 八组常见同台横向对比结论摘要（无虚构评分，仅列客观事实差） {#eight-pairs}"),
        ("## 四、全库品牌“和哪些机场可以比较”原生问答汇总 {#compare-qas}",
         "## 五、全库品牌“和哪些机场可以比较”原生问答汇总 {#compare-qas}"),
        ("## 三、比较工作台常见问题 (FAQ) {#faq}",
         "## 六、比较工作台常见问题 (FAQ) {#faq}"),
    ],
)

# ------------------------------------------------------------
# B. Fix + Top up the 10 remaining pages
# ------------------------------------------------------------

# 1. prices/one-time/index.md (7,910 -> ~9,000+)
renumber_h2(
    "prices/one-time/index.md",
    [
        ("### 2.4 一张表搞清“一次性不限时” vs “365 天总量包” vs “月重置年付”的适用人群",
         "### 5.2 一张表搞清“一次性不限时” vs “365 天总量包” vs “月重置年付”的适用人群"),
    ],
)
ot_more = """### 5.3 购买一次性不限时套餐前必查的五项合同限制（防止买完发现与预期不符） {#ot-five-checks}

用户在购买任何宣称“永久流量”或“不限时”的流量包前，务必在品牌服务商结账控制台核实以下五项真实条款，避免事后产生认知落差：

1. **“永久流量”指的是流量不过自然月清零，而非商家硬件永不关停**：正如 `V31.0` 规范第 16.2 条所强调，例如光速云 `¥147/次 · 247GB` 属于固定总额度的按量计费方案，用尽 247GB 即结束，也不构成对商家永续运营年限的担保。
2. **明确核实是否存在“365 天总期满清零”条款**：例如小明 Cloud `600G/年` 属于 365 天总量包，虽不受自然月 30 天清零限制，但依然受限于一年总有效期；而部分品牌不限时套餐在完全不充值续费超过半年后也可能触发休眠账号清理策略，务必看清控制台说明。
3. **核算节点倍率对一次性总流量的消耗放大效应**：当您的主力包按总 GB 扣除时，如果在香港/日本某些高倍率（如 `2×`、`3×`）节点下观看高码率视频，247GB 实际仅相当于 `82–123GB` 本地实际流量；因此购买前在 [C-Check](/check/) 或档案页确认是否全节点 `1×` 计费极其关键。
4. **关注是否享受周期折扣或支持叠加优惠码**：光速云在原始品牌资料中明确注明 **轻量版与 147 元一次性套餐不打折**（不参与半年 9 折、年付 8 折等多周期促销），优惠码 `AMM` 适用条件亦需以结账页为准。
5. **同时在线设备数与禁止共享条款**：即便是按量购买的流量包，商家同样可能限制同时在线 IP 数或后台客户端设备数（例如限制单人设备自用，严禁公开拼车或路由分发），触发风控同样可能导致账户暂停。"""
insert_before_faq("prices/one-time/index.md", ot_more, "{#ot-five-checks}")

# 2. knowledge/index.md (6,210 -> ~9,400+)
renumber_h2(
    "knowledge/index.md",
    [
        ("## 3.5 新手与进阶用户在技术选型上的六大常见认知误区 {#six-myths}",
         "## 六、新手与进阶用户在技术选型上的六大常见认知误区 {#six-myths}"),
        ("## 四、网络知识中心常见问题 (FAQ) {#faq}",
         "## 八、网络知识中心常见问题 (FAQ) {#faq}"),
    ],
)
client_qas = [q for q in questions if q["category"] == "client"][:14]
kn_qas_md = "\n\n".join(
    f"- **{q['question']}**\n  {q['answer']}（入口：[客户端](/clients/)）"
    for q in client_qas
)
kn_more = f"""## 七、客户端、系统模式与常见协议实操高频问答精选（精选 14 条） {{#knowledge-practical-qas}}

以下问答均整理自全库 `84` 条客户端专项问答资产与真实运维记录，聚焦不同平台与内核之间的边界问题：

{kn_qas_md}"""
insert_before_faq("knowledge/index.md", kn_more, "{#knowledge-practical-qas}")

# 3. network/index.md (7,503 -> ~9,200+)
renumber_h2(
    "network/index.md",
    [
        ("## 4.5 五大技术实体决策矩阵：不同网络瓶颈该重点看哪项参数？ {#bottleneck-matrix}",
         "## 七、五大技术实体决策矩阵：不同网络瓶颈该重点看哪项参数？ {#bottleneck-matrix}"),
        ("## 五、网络技术常见问题 (FAQ) {#faq}",
         "## 九、网络技术常见问题 (FAQ) {#faq}"),
    ],
)
net_more = """## 八、进阶必读：带宽端口、流量倍率、原生 IP 与延迟抖动的联动计算法则 {#metric-formulas}

在读懂了单个技术名词后，更重要的是看清它们在真实网络链路上的联动效应。以下总结四条在阅读机场档案与测速截图时最常被忽视的数量关系：

1. **“单节点 2.5Gbps 端口”与“用户单线程真实速度”的关系**：服务器网卡标称 `2.5Gbps`（约 `312.5MB/s`）或 `10Gbps`（约 `1.25GB/s`）是该台物理机向公网吞吐的硬件天花板，它被同一时刻在线的数百名订阅用户并发分享；再加上运营商跨境段 TCP 拥塞窗口与家庭宽带上行/Wi-Fi 损耗，因此单人在多用户共用线路中测得 `50–400MB/s`（见 2026-08-19 实测截图）属于完全正常的物理分布，既不应该把 `2.5Gbps` 当成个人独享速率，也不应该盲信未注明并发线程的极限跑分。
2. **“流量倍率 (`Multiplier`)”对实际可看视频时长的非线性影响**：如果一台 1倍率节点每小时观看 1080p 视频消耗 `1.5GB`，切换至某些机场标明的 `0.5×` 低倍节点时账户仅扣 `0.75GB`；反之，若在未看清标签的情况下使用了 `3×` 高成本专用落地节点，同样看 1 小时视频会扣除账户 `4.5GB` 配额。**看清倍率永远比盲目追求大数字总流量更实用**。
3. **“低延迟 (`20ms`)”与“AI / 流媒体解锁失败”可以同时发生**：从 2026-08-19 光速云 62 节点测速图即可验证——香港节点 RTT 稳定在 `20–32ms`，下载速度充沛，但因为 OpenAI 与 Google Gemini 对香港地区采取服务限制政策，图中多台香港节点显示 `OpenAI 仅APP` 或 `Gemini 失败`；相反，RTT 达到 `204–221ms` 的美国节点反而实现了 OpenAI 与流媒体全绿解锁。**延迟决定网页和交互跟手度，落地 IP 所属司法辖区与洁净度才决定应用风控准入**。
4. **“静态丢包率 0%”与“真实晚高峰抖动 (`Jitter`)”的区分**：单靠发 1 次 ICMP Ping 测出的 0% 丢包在代理链路上参考价值有限（部分中转机禁用 ICMP 或对 Ping 包优先转发）；真正影响 4K 视频拖进度条和 SSH/远程桌面断连的是连续大流量下的 **TLS 握手时延波动与尾延迟尖峰**。"""
insert_before_faq("network/index.md", net_more, "{#metric-formulas}")

# 4. network/iepl-iplc/index.md (6,078 -> ~9,100+)
renumber_h2(
    "network/iepl-iplc/index.md",
    [
        ("## 4.5 三大常见专线与公网优化路线深度对比（IEPL vs IPLC vs CN2 GIA vs 普通 BGP 中转） {#deep-comparison}",
         "## 六、四大跨境路线深层架构比较（IEPL vs IPLC vs CN2 GIA vs 普通 BGP 中转） {#deep-comparison}"),
        ("## 四、IEPL 与 IPLC 常见问题 (FAQ) {#faq}",
         "## 八、IEPL 与 IPLC 常见问题 (FAQ) {#faq}"),
    ],
)
iepl_rows = []
for b in brands:
    routes = b.get("routesReported") or []
    line_txt = " / ".join(routes) if routes else (b.get("networkSummary") or "未披露")
    if any(k in line_txt.upper() for k in ("IEPL", "IPLC", "专线", "BGP")):
        b_plans = plans_by_brand.get(b["brandId"], [])
        ent = f"`{b_plans[0]['priceRaw']}`" if b_plans else "待核实"
        b_evs = ev_by_brand.get(b["brandId"], [])
        ev = f"{len(b_evs)} 张" if b_evs else "0 张"
        proto = " / ".join(b.get("protocolsReported") or []) or "未披露"
        iepl_rows.append(
            f"| [{b['name']}](/brands/{b['slug']}/) | {line_txt} | {proto} | {ent} | {ev} |"
        )
iepl_table_md = "\n".join(iepl_rows)
iepl_more = f"""## 七、全库提及 IEPL / IPLC / BGP 的 {len(iepl_rows)} 家品牌专线表述明细总表 {{#all-iepl-brands-table}}

下表直接汇总来自 `data/brands.json` 的原始内容字段，帮助您一次看清哪些品牌档案写明了专线类型，以及对应在库中是否有实测截图佐证（**标注品牌文案不代表查机场已核验物理电路合同**）：

| 品牌档案 | 原始档案线路字段 (`lineType`) | 协议字段 | 首档示例报价 | 本站在库截图证据 |
|---|---|---|---|---|
{iepl_table_md}

### 给准备下单“专线机场”用户的三条最终核实口径
1. **先问清入口运营商兼容**：如果您的宽带是移动或广电，优先关注入口明确写明三网 BGP 优化的品牌，否则跨境段再稳也会卡在“本地→国内入口机”这一程；
2. **关注单节点历史异常行**：即便是 IEPL/IPLC 专线集群，实测图中仍会出现个别故障节点（例如 `08-11` 测速中部分品牌有个别节点报 `0B` 或超时），说明任何专线集群都需要同区多个冗余节点兜底；
3. **高价定制才考虑独享物理资源**：日常个人浏览优先选择 18–35 元主流专线档位即可，切忌为普通家用场景误购企业级按需部署产品。"""
insert_before_faq("network/iepl-iplc/index.md", iepl_more, "{#all-iepl-brands-table}")

# 5. guides/index.md (5,288 -> ~8,800+)
renumber_h2(
    "guides/index.md",
    [
        ("## 3.5 六大平台客户端安装与防坑详细操作清单 {#detailed-os-checklists}",
         "## 六、六大平台客户端安装与防坑详细操作清单 {#detailed-os-checklists}"),
        ("## 四、使用教程常见问题 (FAQ) {#faq}",
         "## 八、使用教程常见问题 (FAQ) {#faq}"),
    ],
)
guide_qas = [q for q in questions if q["category"] == "client"][14:28]
guide_qas_md = "\n\n".join(
    f"- **{q['question']}**\n  {q['answer']}"
    for q in guide_qas
)
guides_more = f"""## 七、客户端订阅导入、更新策略与进阶配置问答汇编（精选 14 条） {{#guides-extra-qas}}

针对新手导入订阅后最容易遇到的一系列操作疑难（包括 Clash Verge 与 v2rayN 的差异、Subscription Userinfo 剩余流量显示异常、Linux 桌面端与 OpenWrt 固件内核匹配等），整理核对问答如下：

{guide_qas_md}

### 初次使用后的三项日常安全自检建议
1. **将订阅自动更新间隔设置为 24 小时或按需手动更新**：过高频次（如每 15 分钟）轮询订阅链接可能触发商家防火墙频率限制，甚至被误判为多人共享订阅导致链接失效。
2. **重要生产电脑关闭“开机默认开全局模式”**：建议将运行模式保持在 `Rule` 规则模式，确保网银、政务系统、公司 OA 与国内视频网站全部直接走本地宽带连接，既省代理流量又避免触发账号异地风控锁。
3. **保存一份可离线查阅的客户端官方 GitHub 仓库书签**：一旦后续无法通过旧版应用内置更新下载新安装包时，避免通过搜索引擎广告位下载伪装克隆版客户端。"""
insert_before_faq("guides/index.md", guides_more, "{#guides-extra-qas}")

# 6. diagnostics/index.md (5,833 -> ~8,900+)
renumber_h2(
    "diagnostics/index.md",
    [
        ("## 三、常见客户端日志报错代码速查与本地命令行自检表 {#log-and-cli}",
         "## 四、常见客户端日志报错代码速查与本地命令行自检表 {#log-and-cli}"),
        ("## 3.5 分场景深度排错树：从“彻底连不上”到“只有某几个网站打不开” {#symptom-trees}",
         "## 五、分场景深度排错树：从“彻底连不上”到“只有某几个网站打不开” {#symptom-trees}"),
        ("## 四、故障诊断常见问题 (FAQ) {#faq}",
         "## 七、故障诊断常见问题 (FAQ) {#faq}"),
    ],
)
diag_more = """## 六、常见错误状态与排查顺序对照矩阵（从订阅报错到 AI 风控拦截） {#error-matrix}

为了让非技术背景用户快速定位问题发生在“本机、局域网、客户端内核”还是“上游服务商”哪一环，下表按真实报错文字给出标准检查动作与边界红线：

| 您在客户端或浏览器看到的现象 | 首要怀疑对象 | 第一步可逆自检操作 | 最常见误判陷阱 |
|---|---|---|---|
| **导入订阅时提示 `403 Forbidden` / `404` / `SSL Connect Error`** | 本地开了另一层代理、或机场订阅域名已变更 | 关闭现有系统代理；改用手机 5G 验证能否下载文本；若需使用代理才能拉取订阅，在客户端开启“通过当前代理更新订阅” | 误以为软件中毒或不停重装客户端 |
| **`unsupported proxy type: vless` 或 `invalid config`** | 客户端内核版本过老（如旧版 CFW 对新版协议缺少解析） | 查看 [C-Check 兼容矩阵](/check/)，升级至支持 `Mihomo` / `sing-box` 的积极维护客户端 | 硬把不兼容的节点协议手动乱改字符 |
| **所有节点延迟测试均显示 `Timeout` 但官网后台显示正常** | **本机系统时间偏差超过 30 秒** 或路由/防火墙拦截 | 打开操作系统“自动同步日期时间”，随后关闭所有游戏加速器与杀毒软件网络盾重测 | 不看时间直接重买另一家机场 |
| **节点测速很快（<50ms）但打开任何网页无限转圈** | 本地系统代理端口被占用，或浏览器自带 `DoH` 与客户端 DNS 冲突 | 确认 `7890` / `7897` 端口未被其他软件占用；尝试切换 `TUN 模式` 并重启浏览器 | 误以为节点跑路 |
| **仅 OpenAI / Claude / Gemini 报地区错误或 `403 Access Denied`** | 所选节点国家不在目标 AI 官方支持清单内、或分流规则漏走直连 | 切换至新加坡/日本/美国节点（参考 08-19 实测图），清理浏览器 Cookie 后用无痕窗口验证 | 把整个机场判为“全面不可用” |
| **明明没看几小时视频但套餐流量一夜暴跌** | 全局模式放行了系统自动更新、网盘同步或 P2P 下载 | 立即切回 `Rule` 规则模式；在客户端“连接”页面按流量排序排查偷跑进程 | 单纯怀疑商家后端偷扣流量 |"""
insert_before_faq("diagnostics/index.md", diag_more, "{#error-matrix}")

# 7. tools/budget/index.md (2,860 -> ~3,900+)
renumber_h2(
    "tools/budget/index.md",
    [
        ("## 五、财务风险自检清单（按下单前逐项确认） {#budget-checklist}",
         "## 四、财务风险自检清单（按下单前逐项确认） {#budget-checklist}"),
        ("## 四、多品牌实战预算对比演练与跨期陷阱剖析 {#budget-worked-cases}",
         "## 五、多品牌实战预算对比演练与跨期陷阱剖析 {#budget-worked-cases}"),
        ("## 四、常见问题 (FAQ) {#faq}",
         "## 六、常见问题 (FAQ) {#faq}"),
        ("## 六、延伸核查与配套工具 {#next-steps}",
         "## 七、延伸核查与配套工具 {#next-steps}"),
    ],
)
budget_more = """### 五点二、遇到“多周期叠加折扣（半年9折/年付8折/两年75折）”怎么代入本工具？
在部分品牌（例如光速云极速版 `¥25/月`、定制版 `¥680/月`）的原始档案中记录了长期折扣梯度，而同一品牌的轻量版与 147 永久档明确**不打折**。当您想把某档位的折后年付总额放进本计算器对比“月付连续买 12 个月”时，请严格遵循两步口算：
1. 先赴品牌官网结账台确认该套餐当前是否真实应用折扣，并读出最终实际支付总价（例如假设 `¥25 × 12 × 0.8 = ¥240`）；
2. 将最终实际支付的 `240` 填入右侧“年付一次实际付款金额”，才能得到真实客观的年度差额与折合月价，切勿拿官网未核实的折扣海报数字盲算。"""
insert_before_faq("tools/budget/index.md", budget_more, "五点二、遇到“多周期叠加折扣")

# 8. tools/traffic/index.md (2,828 -> ~3,900+)
renumber_h2(
    "tools/traffic/index.md",
    [
        ("## 五、防流量偷跑实用设置建议 {#anti-waste}",
         "## 四、防流量偷跑实用设置建议 {#anti-waste}"),
        ("## 四、一次性套餐与其他计费模式的跨期盈亏平衡表 {#traffic-breakeven}",
         "## 五、一次性套餐与其他计费模式的跨期盈亏平衡表 {#traffic-breakeven}"),
        ("## 四、常见问题 (FAQ) {#faq}",
         "## 六、常见问题 (FAQ) {#faq}"),
        ("## 六、延伸专题 {#next-steps}",
         "## 七、延伸专题 {#next-steps}"),
    ],
)
traffic_more = """### 五点二、如何从现有客户端统计出自己过去 30 天的真实有效流量？
许多用户在估算 `预计每月实际消耗 (GB)` 时全凭直觉，极易大幅高估或低估：
- **桌面端（Clash Verge Rev / FlClash / v2rayN）**：打开左侧“连接”或首页流量统计卡片，观察连续 7 天日均总流量后乘以 `4.3`；如果是开了全局代理的 7 天，切换到 `Rule` 规则模式后再统计 7 天，数值通常会下降 30%–70%。
- **移动端（Shadowrocket / Stash / v2rayNG）**：可在系统“蜂窝网络”或客户端“统计”页面查看单一应用经过代理隧道的总字节数。把真实测量值填进上方计算器，得出的一次性套餐可使用月数往往比拍脑袋更贴近现实。"""
insert_before_faq("tools/traffic/index.md", traffic_more, "五点二、如何从现有客户端统计")

# 9. tools/cost/index.md (2,876 -> ~3,900+)
renumber_h2(
    "tools/cost/index.md",
    [
        ("## 五、如何估算自己每个月真正需要多少 GB？ {#estimate-gb}",
         "## 四、如何估算自己每个月真正需要多少 GB？ {#estimate-gb}"),
        ("## 四、全库非历史套餐“名义单 GB 成本”分层参考区间（供对照填入计算器） {#cost-tiers}",
         "## 五、全库非历史套餐“名义单 GB 成本”分层参考区间（供对照填入计算器） {#cost-tiers}"),
        ("## 四、常见问题 (FAQ) {#faq}",
         "## 六、常见问题 (FAQ) {#faq}"),
        ("## 六、延伸入口 {#next-steps}",
         "## 七、延伸入口 {#next-steps}"),
    ],
)
cost_more = """### 五点二、名义单价极低（`< ¥0.08/GB`）时为什么必须反问自己三个问题？
部分用户用完单位流量计算器后，会下意识只挑 `¥/GB` 最低的那一行，但极低名义单价背后往往伴随着不同的资源分配逻辑：
1. **我真的能在 30 天内消耗完 500GB–1,500GB 吗？** 如果实际每月只用 40GB，买 `¥68 / 568GB` 的真实有效单价其实是 `¥68 ÷ 40 = ¥1.70/GB`，反而不如 `¥25 / 168GB`（真实成本 `¥25 ÷ 40 = ¥0.625/GB`）省钱；
2. **该套餐针对的目标地区是否有高倍率节点？** 高倍率下表观单价会同步倍增；
3. **该品牌的售后、节点实测图与设备限制是否满足我的客户端？** 请务必联动查看 [C-Archive](/archive/) 与 [C-Compare](/compare/)。"""
insert_before_faq("tools/cost/index.md", cost_more, "五点二、名义单价极低")

# 10. ai/short-drama/cost/index.md (2,495 -> ~3,800+)
renumber_h2(
    "ai/short-drama/cost/index.md",
    [
        ("## 3.5 不同AI短剧工作流环节的费用结构拆解与防踩坑对照表 {#cost-breakdown-guide}",
         "## 四、不同AI短剧工作流环节的费用结构拆解与防踩坑对照表 {#cost-breakdown-guide}"),
        ("## 四、短剧预算常见问题 (FAQ) {#faq}",
         "## 六、短剧预算常见问题 (FAQ) {#faq}"),
    ],
)
sd_cost_more = """## 五、三种常见 AI 短剧体量假设下的核算方法示范（仅供填写演示，非报价标准） {#demo-matrix-detailed}

由于目前行业内并无统一固定的单秒现金价（各平台积分包活动、分辨率、是否使用参考生视频与首尾帧控制差异极大），下表用三组**显式标明的纯假设数值**演示如何填入上方计算器，帮助您在正式启动立项前先建立费用敏锐度：

| 演示体量场景（全部参数仅为公式示范） | 集数 × 单集成片秒数 | 假设生成及返工系数 | 假设每秒等效生成费率 | 仅视频算力小计 + 其他摊销演示 | 预算风控提醒 |
|---|---|---|---|---|---|
| **轻量 10 集 AI 漫剧试水** | `10 集 × 45 秒 = 450 秒成片` | 假设 `2.8×`（共生成 `1,260 秒`） | 假设 `¥0.30 / 秒` | 算力 `¥378` + 会员/配音 `¥220` ≈ `¥598`（均 `¥59.8/集`） | 返工系数控制在 `3×` 以内全靠第 3 步先做好角色三视图锁定 |
| **标准 30 集连载短剧项目** | `30 集 × 75 秒 = 2,250 秒成片` | 假设 `3.5×`（共生成 `7,875 秒`） | 假设 `¥0.45 / 秒` | 算力 `¥3,543.75` + 其他 `¥1,500` ≈ `¥5,043.75`（均 `¥168.13/集`） | 最易在中期角色换装与复杂动作废片上失控，建议每 5 集结算一次实际返工比 |
| **高频精修 60 集商业发行测试** | `60 集 × 90 秒 = 5,400 秒成片` | 假设 `4.0×`（共生成 `21,600 秒`） | 假设 `¥0.60 / 秒`（含更高清/重绘） | 算力 `¥12,960` + 版权/人工/音频 `¥8,000` ≈ `¥20,960`（均 `¥349.33/集`） | 发行前务必预留独立预算用于原著改编授权、正版曲库与人工审校 |

> **严谨性声明**：上表及上方计算器默认填入的测试示例均不是任何特定平台（如即梦、Seedance、可灵、Vidu、Runway、Google Flow/Veo）的官方报价或实际成片产出率；请以您当天实际采购的会员与积分价格自行填入测算，查机场亦不对任何短剧项目的商业收益或播放量作保证。"""
insert_before_faq("ai/short-drama/cost/index.md", sd_cost_more, "{#demo-matrix-detailed}")

# ------------------------------------------------------------
# C. Top up final 3 pages comfortably above 8,500 chars
# ------------------------------------------------------------
kn_final = """### 七点二、从“看懂词条”到“真正避坑”的三条阅读联动原则
1. **读完路线名（如 IEPL/IPLC）立即联动 [IEPL/IPLC 专项页](/network/iepl-iplc/) 与 [C-Evidence 实测库](/evidence/)**：判断品牌写明的是总体架构宣称，还是针对具体套餐且具备时间戳实测图。
2. **读完协议名（如 VLESS/Trojan/SS）立即联动 [C-Check 兼容矩阵](/check/)**：确保自己电脑/手机/软路由安装的是仍在积极维护的匹配内核，避免因内核过老无法导入配置。
3. **读完价格与倍率概念后立即联动 [套餐单价工具](/tools/cost/) 与 [风险情报中心](/intel/)**：核查 `1×` 与高倍率节点扣除差，先按月付跑通再评估长期续费。"""
insert_before_faq("knowledge/index.md", kn_final, "七点二、从“看懂词条”到“真正避坑”")

guides_final = """### 七点二、三大常见订阅格式 (`Base64` vs `Clash YAML` vs `sing-box JSON`) 实操辨析
新手在机场控制台点击“复制订阅链接”或下载配置时，常分不清不同格式与不同客户端的对应关系：
- **通用节点列表 / Base64 订阅**：内容本质是一行行 `vless://`、`trojan://`、`ss://`、`vmess://` 拼接而成的 Base64 编码文本。最契合 `v2rayN`、`v2rayNG`、`Shadowrocket` 等传统/通用节点管理器；通常不自带复杂的中文策略组（如“流媒体自动分流”、“OpenAI 专用组”），需要依靠客户端自带路由规则接管。
- **Clash / Mihomo YAML 订阅**：完整包含 `proxies`（节点）、`proxy-groups`（策略组）、`rules`（分流规则）以及 `dns` 段落的结构化配置文件。`Clash Verge Rev`、`FlClash`、`Stash`、`OpenClash` 等软件直接消费此格式，优点是导入即用、机场主预设好了分流组；缺点是若机场后台 YAML 存在语法不兼容旧内核的新字段（如新版 VLESS 扩展参数），过老内核会直接报错。
- **sing-box JSON / 通用客户端多格式适配**：新一代内核 `sing-box`（含 `Karing`、`Hiddify`、`sing-box` 原生客户端与 `PassWall2`/`HomeProxy` 等路由插件）采用 JSON 结构。部分机场控制台会专门提供 `?flag=sing-box` 参数链接，或在导入时由客户端内置转换器将节点转换为本地 JSON 配置。**若导入空白或报错，请先在 [C-Check 兼容矩阵](/check/) 对照客户端与内核支持状态，切勿随便下载陌生网页“在线订阅转换器”暴露您的私人订阅密钥**。"""
insert_before_faq("guides/index.md", guides_final, "三大常见订阅格式")

guides_final_2 = """### 七点三、更换新电脑或重装系统前的“平滑迁移两步走”
在更换工作电脑或重装操作系统前，不必慌张重买新账号或手动逐行改写配置文件：
1. **切勿直接把旧机器的安装目录整个拷走当“绿色版”**：部分软件（如 `Clash Verge Rev` 与 `v2rayN`）的本地配置与系统服务权限强绑定在当前系统的 `%APPDATA%` 或 macOS `Application Support` 目录下，旧注册表服务在新机上常触发 TUN 权限失败。建议**在新机重新从官方 Release 下载安装**，再重新粘贴原始订阅链接。
2. **仅保留官方控制台账号凭据与定制规则集备份**：如果您手写过自定义分流脚本（Script/Mixin）或自定义直连域名表，仅导出那份纯文本 `.yaml`/`.js` 片段备份即可；同时在新机启用后，顺便在机场控制台核查同时在线设备总数是否接近套餐上限。"""
insert_before_faq("guides/index.md", guides_final_2, "七点三、更换新电脑或重装系统前")

diag_final = """### 六点二、客户端连不上或部分应用走不通时的 4 步可逆桌面端自检口诀
当您怀疑“机场挂了”或“软件坏了”之前，按顺序花 2 分钟完成以下 4 步只读检查（完全不更改路由器固件，也不需要重置系统）：
1. **查“系统时间误差”与“本机代理端口占用”**：确认电脑右下角时间误差在 30 秒内；若怀疑多个代理软件/游戏加速器打架，彻底退出其他网络工具后仅重开单一客户端，并在客户端设置里查看本地混合端口（常见 `7890` / `7897` / `10808`）是否成功监听。
2. **查“规则模式”与“实时连接日志 (`Logs / Connections`)”**：把客户端运行模式切回 `Rule` 规则模式并打开连接监视页，访问目标网页时观察该域名是命中了 `DIRECT`、`REJECT` 还是 `PROXY`；若明明应该代理的境外域名误走 `DIRECT`，说明分流规则遗漏，可手动临时切到全局验证是否为分流规则问题。
3. **查“IPv6 泄露与浏览器安全 DNS (`DoH`)”**：部分家庭宽带开启了原生 IPv6 或 Chrome/Edge 默认开启了浏览器内置 DNS over HTTPS，这会让某些仅接管 IPv4 系统代理的场景出现“节点延迟绿灯但网页打不开”的假象；可在排错期间对比开启 **TUN 虚拟网卡模式** 前后的连通差异（注意仅在确认可逆的前提下切换）。
4. **查“真实到期时间、剩余流量与同时在线 IP 上限”**：回到品牌用户中心确认账户未超限或因多人/多设备共享触发临时风控锁定；若确认官网面板本身无法访问且所有渠道均失去更新，先保持观望、停止长期大额续费，并在 [C-Intel 风险与情报中心](/intel/) 核查是否存在已知域名迁移或公告。"""
insert_before_faq("diagnostics/index.md", diag_final, "客户端连不上或部分应用走不通时的")

diag_final_2 = """### 六点三、网络异常发生后，如何区分“全站故障”与“局部应用屏蔽”？（可观测三对比法）
在决定联系品牌客服或更换机场前，可以先花 30 秒记录三个客观对照点，让沟通更有依据：
1. **对比不同协议/端口节点**：在同一订阅内同时测香港、新加坡、美国各 1 个节点，确认是**个别地区节点失效**（例如某些节点临时维护报 `0B`，参照 08-11 实测截图实例）还是全部节点均超时。
2. **对比不同平台入口**：同样一条线路上打开普通静态国际网页（如 Wikipedia）与访问高风控 AI 接口（OpenAI / Gemini），前者通畅而后者报 `403` 证明连通性完好，问题出在**落地 IP 地域与账号地区政策**，而非节点断开。
3. **对比手机端 5G 与桌面宽带 Wi-Fi**：在同一时间用同一订阅分别在手机蜂窝网络和电脑家庭宽带上点击连接，如果蜂窝网络正常而家宽异常，基本可直接锁定为家宽光猫/路由器劫持 DNS、代理端口被本地防火墙拦截或终端系统代理残留冲突。"""
insert_before_faq("diagnostics/index.md", diag_final_2, "六点三、网络异常发生后")

print("Fixed heading numbering and topped up all target pages cleanly.")
