#!/usr/bin/env python3
"""Enrich the 9 remaining Group 4 pages (/check/, /compatibility/, /compare/, /knowledge/, /network/, /network/iepl-iplc/, /guides/, /scenarios/, /diagnostics/) to 8.5k-12k+ useful chars."""

import json
import os

DATA = "data"
brands = json.load(open(f"{DATA}/brands.json", encoding="utf-8"))
plans = json.load(open(f"{DATA}/plans.json", encoding="utf-8"))
clients = json.load(open(f"{DATA}/clients.json", encoding="utf-8"))
questions = json.load(open(f"{DATA}/questions.json", encoding="utf-8"))
evidence = json.load(open(f"{DATA}/evidence.json", encoding="utf-8"))


def append_before_faq(rel_path, extra_md):
    p = os.path.join("docs", rel_path)
    txt = open(p, encoding="utf-8").read()
    # Find last "## " FAQ heading
    idx = txt.rfind("\n## ")
    if idx != -1:
        new_txt = txt[:idx] + "\n\n" + extra_md.strip() + "\n" + txt[idx:]
    else:
        new_txt = txt + "\n\n" + extra_md.strip() + "\n"
    with open(p, "w", encoding="utf-8") as f:
        f.write(new_txt)
    body = new_txt.split("---\n", 2)[-1]
    print(f"Updated {p} ({len(body.replace(' ', '').replace(chr(10), ''))} non-ws chars)")


# 1. /check/ -> add brand client Q&As + platform setup compatibility rules
brand_client_qas = "\n\n".join(
    f"- **{q['question']}**  \n{q['answer']}（[查看品牌档案]({q['canonicalUrl']})）"
    for q in questions if q["category"] == "brand" and any(k in q["question"] + q["answer"] for k in ("客户端", "Clash", "订阅", "设备", "Shadowrocket"))
)
check_extra = f"""## 五、全库品牌客户端与订阅条件原文问答汇编（34 家检索直达） {{#brand-client-qas}}

以下汇总品牌资料库中直接涉及第三方客户端、自研客户端与订阅条件的原始问答，便于按品牌快速复核兼容前提：

{brand_client_qas}

## 六、规则判定五级结论含义详解 {{#status-definitions}}
1. **明确支持 / 资料记载支持**：品牌档案或官方项目说明直接写明兼容对应系统或通用订阅格式（仍须核对具体套餐）。
2. **有条件支持**：仅在特定套餐（如快狸限一次性）或特定条件（如仅部分协议/特定版本）下可用。
3. **资料冲突待核**：如无忧链接，旧汇总与正文存在冲突，未人工核验控制台前不自动放行。
4. **明确不支持**：客户端官方文档未支持该操作系统（如 `v2rayNG` 仅限 Android，`Surge Mac` 仅限 macOS）。
5. **资料不足 / 尚未测试**：档案中未提供第三方订阅说明，**绝不代表不支持**，购买前应主动询问服务商。"""
append_before_faq("check/index.md", check_extra)


# 2. /compatibility/ -> add Clash YAML vs sing-box JSON vs URI field specs + client AEO highlights
cli_qas_sample = "\n\n".join(
    f"- **{q['question']}**  \n{q['answer']}（[客户端详情]({q['canonicalUrl']}{q['sectionAnchor']})）"
    for q in questions if q["category"] == "client"
)[:4500].rsplit("\n\n", 1)[0]

compat_extra = f"""## 四、三种主流订阅配置格式技术结构解剖 {{#config-formats}}

理解不同订阅文件的字段结构，有助于看懂“为什么下载下来打不开”：

1. **Clash YAML 配置结构（Mihomo / Stash）**：
   - 包含顶层 `mixed-port`、`allow-lan`、`mode: rule`、`dns:`（Fake-IP 或 Redir-Host）、`proxies:`（节点明细数组）、`proxy-groups:`（策略组测速或手动切换）与 `rules:`（分流规则集）。
   - 如果某机场仅提供普通节点链接（Base64），直接粘贴进 Clash Verge Rev 往往提示 `YAML parse error`，必须确认机场后台是否提供专门的 `Clash 订阅链接`。
2. **sing-box JSON 配置结构（SFA / SFI / SFM / Hiddify / Karing）**：
   - 采用严格 JSON Schema，分为 `log`、`dns`、`inbounds`、`outbounds`、`route` 五大对象。
   - 由于 sing-box 1.8/1.10+ 对旧版 DNS 与出站字段进行过语法升级，导入网络上搜到的老旧 JSON 模板常会触发 `deprecated` 或启动报错，务必核对客户端内核版本。
3. **Base64 节点 URI 列表（v2rayN / v2rayNG / Shadowrocket）**：
   - 解码后为逐行排列的 `ss://`、`trojan://`、`vmess://`、`vless://` 字符串。它不包含远程复杂的策略组规则，轻便且极少因分流语法升级报错，但对分流精细度要求高的用户须自己在客户端内加载规则文件。

## 五、客户端与格式兼容性精选问答（来自 84 条客户端 AEO 库） {{#client-compat-qas}}

{cli_qas_sample}"""
append_before_faq("compatibility/index.md", compat_extra)


# 3. /compare/ -> add full 34-brand comparison reference matrix
all34_cmp_rows = "\n".join(
    f"| [{b['name']}]({b['canonicalUrl']}) | {'历史' if b['isHistorical'] else ('推荐#'+str(b['order']) if b['order']<=15 else '收录#'+str(b['order']))} | {b['foundedYear'] or '未知'} | {'/'.join(b['routesReported']) or '未知'} | {'/'.join(b['protocolsReported']) or '未知'} | {'自研+' if b['hasProprietaryClient'] else ''}{b['thirdPartySubStatus']} | {b['planCount']} 档 | {sum(1 for e in evidence if e['brandId']==b['brandId'])} 图 | `{b['promoCode'] or '—'}` |"
    for b in brands
)
compare_extra = f"""## 三、全库 34 家机场可比核心维度速览全表 {{#full-34-matrix}}

在上方交互对比台挑选品牌前，可先用下表一次性横扫 34 家品牌的档案属性、线路协议、客户端模式、套餐规模与实测图拥有情况：

| 品牌档案 | 收录层级 | 记载开业 | 线路资料 | 协议资料 | 客户端与订阅 | 套餐数 | 实测图 | 优惠码 |
|---|---|---|---|---|---|---:|---:|---|
{all34_cmp_rows}

## 四、横向对比的六大避坑原则（如何不被表象误导？） {{#compare-principles}}
1. **同周期才能比总价，跨周期必须比资金锁定期**：不要把 99 元年付折成的 8.25 元和 15 元月付直接宣布“便宜一半”，而要同时写出“前者一次性付 99 元锁 1 年，后者仅需 15 元试错 1 个月”。
2. **同测试环境才能比速度**：仅当两家品牌同样采用 `MAI-TEST-BOT 2.0.0-dev` 且时段相近时才可做初步参考；如光速云 08-19（6 线程/单线程）与 08-11（32 线程）之间，工具参数不同绝不可混排。
3. **品牌权益不等于全套餐权益**：比对光速云的定制版（独享原生 IP）与另一品牌的百元年付档属于错误错位比较。
4. **“未知字段”保留空白或未知**：若甲品牌标明 `VLESS` 而乙品牌标 `未知`，不能据此推断乙品牌一定不如甲品牌，只能说明乙品牌公开资料尚缺。
5. **固定套餐展示与用户对比工具隔离**：您在上方勾选的品牌顺序不会改变全站固定商业推荐顺序。
6. **复制 Markdown 一键存档**：利用上方的“复制对比表格”按钮保存当下核查记录，后续若官网价格变动可随时对照。"""
append_before_faq("compare/index.md", compare_extra)


# 4. /knowledge/ -> expand into full learning roadmap + rich 26-term table + top 20 Q&As
kn_qas_sample = "\n\n".join(
    f"- **{q['question']}**  \n{q['answer']}（[来源页面]({q['canonicalUrl']})）"
    for q in questions[30:55]
)
knowledge_extra = f"""## 四、三大网络知识支柱的跨栏目联动阅读地图 {{#cross-reading-map}}

- **想买代理前先学技术边界**：先看 [IEPL 与 IPLC 专线区别](/network/iepl-iplc/) → 再去 [品牌档案](/archive/) 看各品牌到底宣称了哪种线路 → 最后到 [原始证据中心](/evidence/) 看看真实测速图长什么样。
- **买好订阅准备安装软件**：先去 [C-Check 兼容核查台](/check/) 确认品牌与系统的匹配边界 → 去 [28 款客户端大全](/clients/) 找到官方 GitHub/App Store 安全下载链接 → 按照 [安装与分流教程](/guides/) 配好规则分流。
- **遇到连接异常或报错**：切勿轻信百度搜来的“一键修复工具”，直接进入 [14 类故障诊断中心](/diagnostics/) 按步排查。

## 五、精选网络与品牌技术问答（来自全库 707 条 AEO 问答） {{#knowledge-qas}}

{kn_qas_sample}"""
append_before_faq("knowledge/index.md", knowledge_extra)


# 5. /network/ -> deep-dive all 26 entities + 34-brand protocol distribution
proto_rows = []
for b in brands:
    proto_rows.append(f"| [{b['name']}]({b['canonicalUrl']}) | {' / '.join(b['routesReported']) or '未明示'} | {' / '.join(b['protocolsReported']) or '未明示'} | {b['networkSummary']} |")

network_extra = f"""## 五、26 项网络核心实体百科分条详述 {{#entities-26-detail}}

1. **IEPL（国际以太网专线）**：基于二层以太网帧封装的企业级跨境内网传输服务。适用条件：通常仅用于中高端或专线套餐的跨境段；局限：价格较高、仍受境内三网入口质量与总带宽超售影响。
2. **IPLC（国际私有租用线路）**：传统点对点跨境数字专线电路。在部分品牌档案（如光速云极速版/定制版、U1S1、隐形人、边缘节点）中出现，实际物理链路需凭独立合同或实测证据核验。
3. **BGP 多线接入**：通过边界网关协议接入多家国内运营商，自动优选电信、联通或移动入口。常见代表如暮光加速主打 BGP 智能调度；局限是仅解决国内入口互通，不直接决定境外传输路径。
4. **境内中转 (Transit)**：由国内高带宽服务器接收用户加密流量后转发至境外节点。适合跨网拥塞明显的宽带环境，但中转服务器一旦宕机或被清洗，挂靠其后的落地全部中断。
5. **公网直连 (Direct)**：本地设备直连境外 VPS。延迟波动与晚高峰丢包完全暴露于三大运营商国际公网出口之下。
6. **VLESS**：无状态轻量级传输协议，去除冗余内置加密，极度依赖外层 TLS 或 Reality 保证传输安全。全库 34 家中声明比例最高。
7. **VMess**：早年 V2Ray 核心协议，强制依赖本机与服务端时间差在 90 秒以内。
8. **Trojan**：模仿标准 HTTPS 网站 443 端口 TLS 握手特征的代理协议，在全平台客户端兼容性极高（代表如唯兔云、全球云、一翻云）。
9. **Shadowsocks (SS)**：极低开销轻量协议，配合 AEAD 算法常用于高带宽专线环境（见光速云 08-19 62 节点测速图及 08-11 14 家测速包）。
10. **Hysteria 2**：基于 QUIC (UDP) 协议族的拥塞控制方案，弱网抗丢包强，但在屏蔽或严重限速 UDP 的校园/企业网表现受限。
11. **Mihomo 内核**：Clash.Meta 演化而来的现代核心，支持 Clash YAML、VLESS Reality、Hysteria 2 与 TUN 模式。
12. **Xray-core**：VLESS、XTLS 与 Reality 传输机制的源头核心，广泛运行于 v2rayN、v2rayNG、PassWall2。
13. **sing-box**：新一代通用代理核心，采用统一 JSON 规范统一入站/出站/路由/DNS 调度。
14. **DNS 防泄漏与分流**：避免本机请求先发向受污染的默认 DNS 解析，常用 Fake-IP 或分流 DNS（境内直连 DOH + 境外远端解析）。
15. **TUN 虚拟网卡**：操作系统三层虚拟网卡接管，解决 CLI 终端、Docker、游戏进程不走系统 HTTP 代理的问题。
16. **系统代理**：操作系统层 HTTP/SOCKS 端口转发，无需管理员权限、干扰最小。
17. **分流规则 (Rules / GeoSite)**：让国内网站直连、境外工作流走代理，节省付费流量并避免国内业务卡顿。
18. **机房 IP (IDC/Data Center)**：数据中心常规商业段 IP，占共享机场节点绝大多数，容易被流媒体或 AI 平台加强人机验证。
19. **原生 IP (Native IP)**：IP 注册国家与机房实际位置一致，**不等于家庭住宅宽带 IP**。
20. **住宅 IP (Residential IP)**：家庭宽带 ISP 分配段，极少存在于普通几十元共享机场。
21. **独享 IP (Dedicated IP)**：单一客户独占使用（如光速云 ¥680/月定制套餐），避免被他人滥用行为连坐风控。
22. **标称带宽**：端口物理上限（如 2.5Gbps），非个人实测保证。
23. **流量倍率**：节点扣费系数（`1×` 正常扣，高倍率成倍扣减）。
24. **延迟 (RTT / HTTP)**：握手往返 vs 应用首字节体验延迟。
25. **抖动 (Jitter)**：多次测速延迟的标准差波动幅度。
26. **丢包率 (Loss)**：发收包丢失百分比，高丢包率即使 Ping 值低也会导致网页加载卡死。

## 六、全库 34 家机场线路与协议档案分布明细表 {{#brand-protocols-table}}

| 品牌档案 | 线路标签 | 协议资料 | 品牌原始网络描述摘要 |
|---|---|---|---|
{chr(10).join(proto_rows)}"""
append_before_faq("network/index.md", network_extra)


# 6. /network/iepl-iplc/ -> add brand-by-brand plan scope comparison & latency reference
iepl_extra = f"""## 四、IEPL / IPLC 品牌级宣称 vs 套餐级归属深度剖析 {{#brand-vs-plan}}

在研究 24 家提及 IEPL/IPLC 的品牌资料时，消费者最需要警惕的是**“品牌文案写专线，但实际并非所有档位同等权益”**。以下按真实档案结构分为三类：
1. **明确在具体套餐写明差异的档案**：如 [光速云](/brands/guangsuyun/) 总体资料写 IEPL 与企业内网专线，而专门档案仅在极速版（¥25/月）与定制版（¥680/月）中明确列出“全球 IPLC 接入”，同时定制版才包含“独享原生 IP 与独立带宽”。消费者绝不可把定制版的独享资源套用到 ¥99/年轻量版。
2. **仅在品牌介绍或摘要中笼统标出 IEPL/IPLC 的档案**：如大佬云、闪电鼠、云界线、环球梯等低价折算品牌，均只在简介栏写 `IEPL / VLESS`，缺少详细套餐价表与测试截图。对此类品牌，专线标签应视为 `vendor_reported（品牌资料宣称）`，不可直接升级为“已核验物理专线”。
3. **历史档案中的 IEPL/IPLC 记录**：[灵动云](/brands/lingdongcloud/)、[浪网](/brands/wavenet/) 与 [边缘节点](/brands/edgenova/) 的 `2026-08-09` 历史表虽曾标有 IEPL 或 IPLC，但当前运营状态未知，严禁再把历史专线宣传当成在售卖点。

## 五、结合 2026-08-11 与 08-19 实测截图理解专线节点的真实表现 {{#screenshot-reality}}
即使在明确采用专线架构的实测截图中，我们也能观察到三条极其重要的客观规律：
- **港/新/日/台核心区域表现明显优于欧/美/小众地区**：例如在光速云 `08-19` 三网 SS 截图中，香港专线普遍处于 `20–33ms` TLS RTT，新加坡约 `58–69ms`，日本约 `72–86ms`；而法国、英国、德国与美国节点延迟跃升至 `204–249ms` 以上，且在 `08-19` 长沙电信与广西移动环境中 `德国01` 测得仅数 KB/s。
- **跨地区专线同样会出现单节点瞬间异常**：光速云 `08-11` PNG 中 `香港|02` 为 `0B`、`香港|20` 跃升至 `201ms`；`08-19` 70 节点 VLESS 中 `美国02` 仅 `1.60KB/s`。这说明选择专线机场时，**拥有同地区冗余节点（如香港×20）与客户端自动故障转移（fallback/url-test）策略远比迷信“永远不坏”更实用**。
- **三大运营商入口差异依然显著**：同一组 62 节点在电信、移动、联通三网下的平均吞吐与个别边缘节点表现并不完全一致，首次购买必须亲测自己家中和手机的实际宽带表现。"""
append_before_faq("network/iepl-iplc/index.md", iepl_extra)


# 7. /guides/ -> add Clash YAML example, rule anatomy, client FAQs
guide_qas = "\n\n".join(
    f"- **{q['question']}**  \n{q['answer']}（[客户端参考]({q['canonicalUrl']}{q['sectionAnchor']})）"
    for q in questions if q["category"] == "client" and any(k in q["question"] for k in ("TUN", "导入", "订阅", "分流", "安装", "更新", "架构", "核心"))
)
guides_extra = f"""## 四、看懂 Clash / Mihomo YAML 最小分流逻辑（原理示例，非可用订阅） {{#yaml-anatomy}}

新手经常害怕打开 `.yaml` 配置文件，其实只要掌握以下三段结构，就能自己判断规则分流有没有生效（以下仅作语法结构科普演示）：

```yaml
mode: rule                # 1. 运行模式：rule 表示按规则分流，切勿长期设为 global
dns:
  enable: true
  enhanced-mode: fake-ip  # 2. Fake-IP 或 Redir-Host 解析，防止本地 DNS 污染
rules:
  - GEOSITE,cn,DIRECT     # 3. 核心规则：匹配国内常见域名直接直连
  - GEOIP,CN,DIRECT       #    匹配国内 IP 段直接直连
  - MATCH,PROXY           #    其余未命中流量交给代理策略组（如自动测速或香港节点）
```

### 导入与更新订阅的四条黄金守则
1. **永远优先从官方控制台复制订阅链接**，不要在搜索引擎搜“免费节点/在线转换”。
2. **订阅更新间隔不要设成每几分钟一次**，常规设置 12–24 小时自动更新或手动刷新即可，频繁高频拉取可能触发部分机场面板的 API 限流拦截。
3. **苹果与安卓区分电量后台限制**：移动端锁屏断流多源于系统省电策略杀后台或“按需连接”未开启，而非节点本身掉线。
4. **本地变更前备份配置**：在更换内核或修改 OpenWrt `firewall4` 规则前，先导出当前可用配置快照。

## 五、客户端安装与配置精选问答（来自 84 条客户端 AEO 库） {{#client-guide-qas}}

{guide_qas}"""
append_before_faq("guides/index.md", guides_extra)


# 8. /scenarios/ -> add 34-brand scenario suitability table + Q&As
scen_rows = "\n".join(
    f"| [{b['name']}]({b['canonicalUrl']}) | {b['researchFocus']} | {b['availabilitySummary'][:55]} | {'仅限历史研究，不建议新购' if b['isHistorical'] else b['limitsNote'][:60]} |"
    for b in brands
)
scen_qas = "\n\n".join(
    f"- **{q['question']}**  \n{q['answer']}（[品牌页]({q['canonicalUrl']})）"
    for q in questions if q["category"] == "brand" and "适合" in q["question"]
)
scenarios_extra = f"""## 四、全库 34 家品牌应用场景适配速查表 {{#all-34-scenarios}}

| 品牌档案 | 定位主轴与适用研究方向 | AI 与流媒体原始记载 | 场景适配重要边界 |
|---|---|---|---|
{scen_rows}

## 五、各品牌“适合什么人”原档问答选编 {{#scenario-qas}}

{scen_qas}"""
append_before_faq("scenarios/index.md", scenarios_extra)


# 9. /diagnostics/ -> add detailed OS CLI & Log error code reference table
diag_extra = f"""## 三、常见客户端日志报错代码速查与本地命令行自检表 {{#log-and-cli}}

遇到连接失败时，打开客户端的“日志（Logs）”面板看报错原文，比盲目重装软件有效十倍：

| 日志 / HTTP 报错原文特征 | 真实故障根因 | 安全可逆核对命令或操作 |
|---|---|---|
| `i/o timeout` / `dial tcp ... timeout` | 节点端口超时、本地断网或运营商阻断 | 先检查本地直连能否打开普通网页；再用 5G 热点对比是否局部 Wi-Fi 问题 |
| `tls: handshake failure` / `bad certificate` | 本地系统时间偏差过大、TLS 证书拦截或中间人劫持 | Windows/macOS 开启“自动设置时间和日期”，校准误差至 30 秒内 |
| `yaml: unmarshal errors` / `unsupported proxy type` | 客户端核心太老，不认识新版 VLESS/Hysteria 2 字段 | 放弃已停更老版本，升级至 `Clash Verge Rev` / `FlClash` / `v2rayN` 最新官方版 |
| `EOF` / `connection reset by peer` | 连接建立后被服务端或中间链路强行重置 | 检查流量是否已用尽、同时在线设备是否超限，或切换非 UDP 协议节点 |
| `HTTP 401 / 403`（访问 ChatGPT/Claude/Gemini） | 401 为登录凭据过期；403 常为官方地区拦截或节点 IP 风控 | 查阅 [AI 工具库](/ai/) 官方支持地区清单，切换新加坡/美国合规节点并清站内 Cookie |
| `HTTP 429 Too Many Requests` | 官方账号免费/付费请求速率超限或共享 IP 请求过高 | 等待配额冷却或切换低并发节点，勿反复高频刷新触发长期封禁 |

### Windows 与 macOS 本地代理状态排查常用只读命令（安全不改配置）
- **Windows 查看系统 WinHTTP 代理**：`netsh winhttp show proxy`；刷新 DNS 缓存：`ipconfig /flushdns`。
- **macOS 查看当前 Wi-Fi Web 代理设置**：`networksetup -getwebproxy "Wi-Fi"`；查看时间同步状态：`sntp -d time.apple.com`。
- **通用在线连通性辅助检测**：前往 [免费资源中心](/resources/) 使用合法公共工具 `Cloudflare Speed Test`、`FAST.com` 与 `RIPEstat` 检查本地基础网络出口质量（注意在线测速会消耗代理流量）。"""
append_before_faq("diagnostics/index.md", diag_extra)
