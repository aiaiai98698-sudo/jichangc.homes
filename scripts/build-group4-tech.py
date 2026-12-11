#!/usr/bin/env python3
"""Upgrade Group 4 pages (/check/, /compatibility/, /compare/, /knowledge/, /clients/, /network/, /network/iepl-iplc/, /guides/, /scenarios/, /diagnostics/) to 8.5k-20k+ chars."""

import json
import os
import re

DATA = "data"
brands = json.load(open(f"{DATA}/brands.json", encoding="utf-8"))
plans = json.load(open(f"{DATA}/plans.json", encoding="utf-8"))
clients = json.load(open(f"{DATA}/clients.json", encoding="utf-8"))
questions = json.load(open(f"{DATA}/questions.json", encoding="utf-8"))


def jstr(s):
    return json.dumps(s, ensure_ascii=False)


def write_md(rel_path, fm, body):
    lines = ["---"]
    for k, v in fm.items():
        if k == "faqItems":
            lines.append("faqItems:")
            for q in v:
                lines.append(f"  - q: {jstr(q['q'])}")
                lines.append(f"    a: {jstr(q['a'])}")
        elif isinstance(v, bool):
            lines.append(f"{k}: {'true' if v else 'false'}")
        else:
            lines.append(f"{k}: {jstr(v)}")
    lines.append("---")
    lines.append("")
    lines.append(body.strip() + "\n")
    full = os.path.join("docs", rel_path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {full} ({len(body.replace(' ', '').replace(chr(10), ''))} non-ws chars)")


def faq_block(faqs):
    return "\n\n".join(f"**Q{i}：{q['q']}**  \n{q['a']}" for i, q in enumerate(faqs, 1))


# 1. /check/
ck_faqs = [
    {"q": "机场支持 VLESS 协议，是不是就等于支持全部支持 VLESS 的客户端？", "a": "不是。协议相同只是第一步，还需要服务商实际提供对应客户端可解析的订阅格式（如 Clash YAML、sing-box JSON 或标准 URI），并且客户端内核版本支持具体传输参数（如 Reality/XHTTP/WS/TLS）。"},
    {"q": "品牌简介写了“支持 Clash”，就代表我电脑上的老版 Clash for Windows 一定能用吗？", "a": "不一定。老版 Clash for Windows 已停止维护多年，无法支持 VLESS、Hysteria 2 或新版 Mihomo 扩展字段；必须优先使用基于 Mihomo 内核的 Clash Verge Rev、FlClash 或 Clash Nyanpasu。"},
    {"q": "C-Check 显示“资料不足 / 尚未测试”是不是意味着该机场不支持我的电脑？", "a": "不是。在查机场治理规则下，“未知”绝不等于“不支持”，而是代表原始档案没有明确记载该机场与第三方客户端或某操作系统的兼容说明，需要您在购买前向商家核实。"},
    {"q": "C-Check 会要求我输入机场订阅地址或者扫描我的设备配置吗？", "a": "绝不。C-Check 是纯基于档案规则的查询工具，不会请求您的私人订阅 URL、账号密码，也不会修改任何设备配置。"},
    {"q": "哪些已收录品牌存在明确的第三方订阅限制或冲突记录？", "a": "代表案例如快狸（原档案注明第三方订阅仅限一次性套餐）与无忧链接（旧版第三方订阅汇总与专属客户端正文存在冲突）；另有部分历史或低价品牌仅提供自研客户端或未知状态。"},
]

brand_client_rows = "\n".join(
    f"| [{b['name']}]({b['canonicalUrl']}) | {'提供自研/专属' if b['hasProprietaryClient'] else '未明确自研'} | {'资料支持' if b['thirdPartySubStatus']=='reported' else ('有条件/冲突' if b['thirdPartySubStatus']=='conditional' else '资料未知')} | {'/'.join(b['protocolsReported']) or '未知'} | {b['clientSummary']} |"
    for b in brands
)

ck_body = """# C-Check 客户端、协议与套餐兼容性核查台

> **Answer-First 核心结论：** **C-Check（/check/）** 是查机场第三核心差异化工程。购买代理订阅前，用户常因误以为“协议一样就能导入”或“全套餐通用 Clash”而买错套餐。本工具严格基于 34 家品牌档案与 28 款代理客户端的真实关系，在**操作系统、客户端、内核、协议与具体套餐限制**五个维度上输出明确规则判定，绝不把“未知”当成“不支持”。

## 一、交互式规则核查工作台 {#interactive-check}

<CompatibilityChecker />

## 二、全库 34 家品牌客户端与第三方订阅条件静态矩阵 {#brand-client-matrix}

| 品牌档案 | 自研/专属客户端 | 第三方订阅状态 | 协议资料 | 客户端与设备条件原始摘要 |
|---|---|---|---|---|
__BRAND_CLI_ROWS__

## 三、常见兼容性踩坑案例与规则边界拆解 {#compat-traps}

1. **快狸：套餐级别决定订阅权限**：快狸在原始档案中明确标注“第三方订阅仅限一次性套餐”。这意味着即便同一个品牌，购买月付周期套餐和购买一次性套餐，在能否导出标准 Clash/Shadowrocket 订阅上可能完全不同。
2. **无忧链接：跨文档冲突需谨慎核对**：无忧链接旧文档汇总曾提及第三方客户端，而其专属客户端正文描述存在冲突，本站将其状态保留为 `conflict / conditional`，建议在注册后先确认控制台是否真正下发标准订阅链接。
3. **榴莲云：协议栈未明确披露**：在 5.6 元低预算年付梯队中，大佬云、闪电鼠、云界线、环球梯均记录有 IEPL/VLESS 与第三方订阅，唯独榴莲云档案未明确协议类型，购买前必须核实是否匹配您使用的终端软件。
4. **Hysteria 2 / VLESS Reality 等新协议的内核门槛**：如果您购买的机场下发了 `VLESS` 或 `Hysteria 2` 节点，iOS 端不能使用长期未更新的老旧免费工具，Windows/macOS 端也须升级至支持 **Mihomo** 或 **sing-box / Xray** 的现代客户端（见 [28 款客户端目录](/clients/)）。
5. **“不限设备安装”与“同时在线设备数”的区别**：品牌宣称“不限设备”通常指您可以把订阅同时配置在 Windows 电脑、MacBook、iPhone 和 Android 手机上；但若多人共用同一订阅或高并发挂机，仍可能受限于单账号的同时在线 IP 数或风控条款。

## 四、六大操作系统平台快速核查入口 {#platform-shortcuts}
- **Windows / macOS / Linux 桌面端**：优先核对 `Clash Verge Rev`、`FlClash`、`v2rayN`、`Hiddify`、`Karing`（Mac 区分 Apple Silicon 与 Intel 安装包；Linux 区分 DEB/RPM/AppImage）。
- **Android 移动端**：优先核对 `v2rayNG`、`FlClash`、`Clash Meta for Android`、`Karing`、`sing-box (SFA)`（严禁第三方控制版 NekoBox Play 包）。
- **iOS / iPadOS**：付费生态主要为 `Shadowrocket`、`Stash`、`Quantumult X`、`Surge 5`（视 App Store 地区定价）；免费开源生态为 `sing-box (SFI)`、`Hiddify`、`Karing`。
- **OpenWrt 软路由**：核对 `OpenClash`、`PassWall2`、`Nikki`（要求 OpenWrt 24.10+ 与 `firewall4`）、`HomeProxy` 与设备闪存空间。

## 五、兼容核查常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
ck_body = ck_body.replace("__BRAND_CLI_ROWS__", brand_client_rows).replace("__FAQ_BLOCK__", faq_block(ck_faqs))
write_md("check/index.md", {
    "title": "C-Check 机场客户端、协议与套餐兼容性核查台｜查机场 ChaJichang",
    "description": "基于34家品牌与28款客户端档案的规则式兼容核查工具：按品牌、套餐、系统、客户端与协议核对真实兼容边界，区分支持、有条件、不支持与未知。",
    "h1": "C-Check 客户端、协议与套餐兼容性核查台",
    "breadcrumbTitle": "技术核查",
    "schemaType": "WebApplication",
    "wide": True,
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": ck_faqs,
}, ck_body)


# 2. /compatibility/
comp_faqs = [
    {"q": "Clash 内核、Mihomo 内核与 sing-box 内核之间有什么关系？", "a": "原版 Clash 内核停止维护后，社区主流接力分支命名为 Mihomo（原 Clash.Meta），目前驱动 Clash Verge Rev、FlClash、Clash Nyanpasu、OpenClash 等主流软件；sing-box 则是另一套独立设计的多协议统一通用内核，支持 Shadowrocket 之外的新兴跨平台软件（如 Karing、Hiddify、SFA/SFI、HomeProxy）。"},
    {"q": "订阅格式中的 Clash YAML 和 Base64 节点列表有什么区别？", "a": "Clash YAML 不仅包含所有服务器节点，还内置策略组（自动测速、故障转移）和分流规则；Base64 节点列表（常见于 v2rayN/v2rayNG/小火箭）只打包节点链接本身，分流规则由客户端本地另外配置。"},
    {"q": "为什么有的机场需要用“订阅转换”，这样做安全吗？", "a": "部分只下发单一格式订阅的机场需要转换为目标客户端格式。但强烈建议只在本地客户端内置转换或自己完全可控的本地程序处理，切勿把含有您账号 Token 的私人订阅 URL 粘贴到不明在线转换网站，以免泄露流量或账户凭据。"},
    {"q": "iOS 上的 Shadowrocket（小火箭）支持哪些协议？需要另花钱买机场吗？", "a": "Shadowrocket 档案记录支持 VMess、VLESS、Trojan、Shadowsocks、Hysteria 2 等主流协议，并可导入订阅。但它是美国区等 App Store 的独立付费应用，不含任何节点服务，用户必须另行准备合规订阅。"},
]

cli_matrix_rows = "\n".join(
    f"| [{c['name']}](/clients/#{c['clientId']}) | {', '.join(c['platforms'])} | {', '.join(c['cores']) or '独立/待核'} | {', '.join(c['protocols']) or '见官方说明'} | {c['researchFocus']} | `{c['maintenanceStatus']}` |"
    for c in clients
)

comp_body = """# 代理客户端、内核、协议与订阅格式兼容性矩阵

> **Answer-First 核心结论：** 一台设备能否稳定连上机场，取决于 **机场订阅格式 × 节点加密协议 × 客户端网络内核 × 操作系统平台** 四层协同。本专题完整展开 28 款代理客户端的跨平台支持矩阵、三大内核（Mihomo / Xray / sing-box）的协议边界、以及订阅格式选型规范，帮助技术进阶用户与新手彻底排查“导入失败”与“协议不认”问题。

## 一、四层架构独立建模与常见认知误区 {#four-layers}

| 技术层级 | 核心实体举例 | 常见误区 | 查机场核查边界 |
|---|---|---|---|
| **1. 图形客户端 (GUI)** | Clash Verge Rev, v2rayN, FlClash, Shadowrocket, Karing | 以为下载了客户端就有免费节点；或混用已停更旧端 | 软件授权与机场订阅完全独立；苹果付费软件不含节点 |
| **2. 底层网络内核 (Core)** | Mihomo (Clash.Meta), Xray-core, sing-box | 认为所有叫 Clash 的软件都能支持 VLESS Reality | 必须核对 GUI 内置或可切换的 Core 版本 |
| **3. 代理传输协议** | Shadowsocks, Trojan, VMess, VLESS, Hysteria 2 | 认为支持 VLESS 就一定兼容任意 VLESS 机场 | 还受传输层（WS/gRPC/TLS/Reality）与订阅格式限制 |
| **4. 服务商订阅策略** | Clash YAML, sing-box JSON, Base64 URI, 专属登录 | 买完才发现只支持专属客户端，不能放进软路由 | 购买前先在 [C-Check](/check/) 核实品牌和套餐权限 |

## 二、28 款代理客户端平台、内核与协议兼容全表 {#client-matrix}

| 客户端 | 支持平台 | 收录核心 / 架构 | 资料提及协议范围 | 专项研究重点 | 维护状态 |
|---|---|---|---|---|---|
__CLI_MATRIX__

## 三、三大主流网络内核与格式生态对照 {#core-comparison}

### 3.1 Mihomo (Clash.Meta) 生态
- **代表客户端**：`Clash Verge Rev`、`FlClash`、`Clash Nyanpasu`、`Clash Mi`、`Clash Party`、`Clash Meta for Android`、`OpenClash`、`Nikki`。
- **配置文件标准**：`Clash YAML`，天然携带 `proxies`、`proxy-groups`（`url-test` / `fallback` / `select`）与 `rules`（`GEOIP`、`GEOSITE`、`DOMAIN-SUFFIX`）。
- **兼容优势**：几乎所有明确写有“支持 Clash 订阅”的机场均优先下发该格式，规则分流极其成熟。注意原 `FlClash` 仓库已跳转至 `concord-net/FlClash`，`Clash Party (原 Mihomo Party)` 须关注最新维护动态。

### 3.2 Xray-core 生态
- **代表客户端**：`v2rayN`（桌面多核心）、`v2rayNG`（Android）、`v2rayA`（Linux/网关 Web UI）、`PassWall2`。
- **配置文件标准**：Xray JSON 或标准节点分享 URI（`vless://`、`vmess://`、`trojan://`、`ss://`）组成的 Base64 订阅。
- **兼容优势**：对新兴 VLESS 传输参数支持最快、最原生；`v2rayN` 与 `v2rayNG` 也支持同时切换 Xray 或 sing-box 核心。

### 3.3 sing-box 生态
- **代表客户端**：官方系列 `sing-box for Android (SFA)` / `for iOS (SFI)` / `for macOS (SFM)` / `for Desktop`，以及第三方跨平台软件 `Hiddify`、`Karing`、`NekoBox for Android`、`HomeProxy`（OpenWrt）。
- **配置文件标准**：原生 `sing-box JSON`（`route` + `outbounds` + `inbounds` + `dns`），部分客户端（如 Hiddify / Karing）支持同时兼容导入 Clash YAML 与通用订阅链接。
- **安全警示**：`NekoBox for Android` 官方仓库已注明维护资源有限，并警告不要使用已被第三方控制的同名 Google Play 商店版本。

## 四、如何快速验证自己设备的兼容组合？ {#how-to-verify}
1. 访问 [C-Check 兼容性核查台](/check/) 选择您的目标机场、系统与客户端；
2. 查阅 [28 款代理客户端官方下载入口](/clients/) 核对发布仓库签名与架构（x64 vs ARM64）；
3. 遇到导入失败先去 [故障诊断中心](/diagnostics/) 按步骤排查格式与内核匹配情况。

## 五、兼容性常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
comp_body = comp_body.replace("__CLI_MATRIX__", cli_matrix_rows).replace("__FAQ_BLOCK__", faq_block(comp_faqs))
write_md("compatibility/index.md", {
    "title": "代理客户端与协议兼容性矩阵（Mihomo/Xray/sing-box/订阅格式）｜查机场",
    "description": "全面解析28款代理客户端跨平台支持、Mihomo/Xray/sing-box三大内核与Clash YAML/sing-box JSON/URI订阅格式兼容边界。",
    "h1": "代理客户端、内核、协议与订阅格式兼容性矩阵",
    "breadcrumbTitle": "客户端兼容性",
    "schemaType": "TechArticle",
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": comp_faqs,
}, comp_body)


# 3. /compare/
cmp_faqs = [
    {"q": "为什么 C-Compare 允许选 2–4 个品牌对比，却不自动算出“谁得分最高”？", "a": "因为不同用户的优先级完全不同：预算有限的同学看重 99 元年付，多设备用户看重不限并发和 Clash 订阅，备用用户看重一次性总流量。强行加权打分只会掩盖关键差异字段。"},
    {"q": "如果两家对比品牌中，只有一家有 2026-08-11 测速截图，另一家没有，能比较速度吗？", "a": "不能。缺乏可比实测证据时，C-Compare 严格在对比行标注“无独立原始截图”，不借用其他品牌测速或平均数做性能优劣判定。"},
    {"q": "点击“保存当前组合”会把数据发到服务器吗？", "a": "不会。所选品牌的 slug 数组只存储在您本地浏览器的 localStorage 中，方便下次刷新继续查看。"},
    {"q": "历史档案品牌能放进对比台吗？", "a": "可以并列查看历史价格与现行产品的字段结构差异（页面首行会显式标出“历史档案 2026-08-09”与“现行资料 2026-12-09”），但历史报价不得当作当前在售购买方案。"},
]

cmp_body = """# C-Compare 机场品牌事实横向比较工作台

> **Answer-First 核心结论：** **C-Compare（/compare/）** 让您从全库 34 家机场中自主勾选 **2 至 4 家** 进行无滤镜横向对照。系统并行展示每家的档案状态、月付/年付/一次性代表档、线路、协议、客户端条件、优惠码、截图证据数量与冲突限制，支持一键勾选**仅显示差异字段**及复制 Markdown 对照表。**所有比较结果绝不更改首页固定商业顺序，亦不产生虚假优劣结论。**

## 一、交互式 2–4 品牌并列对照工作台 {#interactive-compare}

<CompareWorkbench />

## 二、五大高频真实同台对比场景预研（静态对照表） {#prebuilt-comparisons}

### 2.1 场景一：旗舰主推 vs 多周期/一次性代表品牌（光速云 vs 暮光加速 vs 星岛梦 vs Roxi）

| 对比维度 | [光速云](/brands/guangsuyun/) (#01 主推) | [暮光加速](/brands/twilight/) (#02) | [星岛梦](/brands/xingdaomeng/) (#06) | [Roxi](/brands/roxi/) (#15) |
|---|---|---|---|---|
| **归档套餐数** | 7 档（含 4 档首页主推） | 9 档（月/年/多档不限时/定制） | 9 档（月/季/半年/年/不限时） | 6 档（含每日 512MB 免费档） |
| **月付入门** | 极速版 ¥25/月 · 168GB | 基础版 ¥20/月 · 120GB | 基础档见价表（1倍流量亮点） | VIP / SVIP 权益分级 |
| **年付入门** | 轻量版 ¥99/年 · 69GB/月 | 年付轻量 ¥109/年 · 70GB/月 | 含年付档位 | 缺完整折扣原价参数 |
| **一次性包** | ¥147 / 247GB（不过期） | ¥219/150G、¥529/400G、¥959/800G | 含不限时产品 | 无一次性表行 |
| **线路与协议** | IEPL / IPLC / VLESS / SS | BGP 智能调度 / 专线出口 | IEPL / VLESS / 1倍流量 | 见档内 VIP 权限 |
| **客户端条件** | 自研 + Clash / Shadowrocket | 跨平台多设备；第三方待确认 | 多端与通用订阅条件 | VIP/SVIP 差异化设备上限 |
| **原始测速图** | 6 份（08-11 & 08-19） | 暂未收录原始截图 | 1 份（08-11 5Gbps SS） | 暂未收录原始截图 |

### 2.2 场景二：18 元同价位入门月付直接较量（极连云 vs 光年梯）

| 对比维度 | [极连云](/brands/jilianyun/) (#07) | [光年梯](/brands/guangnianti/) (#12) | 决策关键差异 |
|---|---|---|---|
| **入门月付标价** | ¥18/月（摘要单档） | ¥18/月（摘要单档） | 同为 ¥18 月付入门档 |
| **月度名义流量** | 100GB/月（名义 ¥0.180/GB） | 110GB/月（名义 ¥0.164/GB） | 光年梯名义额度多 10GB |
| **线路与协议** | IEPL / VLESS / 自研客户端 | IEPL / VLESS | 两者均须官网核对最新价表 |
| **08-11 截图测试** | 有（`22:46:50` SS 5Gbps） | 有（`14:38:04` SS 5Gbps） | 测试时段相差 8 小时不可直排快慢 |
| **优惠码** | `ji8888` | `gnt6666` | 结算前核实适用范围 |

### 2.3 场景三：20–27 元主流中坚月付比较（暮光 vs U1S1 vs 二猫云 vs 飞猫云 vs 微风网络）

| 品牌 | 入门月付记录 | 月度名义流量 | 名义每 GB | 核心产品差异点 |
|---|---|---:|---:|---|
| [暮光加速](/brands/twilight/) | ¥20/月 | 120GB | ¥0.167/GB | BGP 智能调度，侧重跨平台办公与多档一次性 |
| [U1S1](/brands/u1s1/) | ¥20/月 | 120GB | ¥0.167/GB | IPLC 资料定位，高配可延伸至 1500GB 大流量 |
| [二猫云](/brands/ermaoyun/) | ¥20/月 | 130GB | ¥0.154/GB | 兼顾定制客户端与 ¥89 年付选项 |
| [飞猫云](/brands/flycat/) | ¥21/月 | 150GB | ¥0.140/GB | 专属客户端 + 针对学生用户的 ¥84 年付档 |
| [微风网络](/brands/breezenet/) | ¥27/月（详细表） | 200GB | ¥0.135/GB | VLESS + 详细表另含 ¥137/年 100GB/月 |

### 2.4 场景四：约 5.6 元折算低预算年付梯队核对（大佬云 vs 闪电鼠 vs 云界线 vs 榴莲云 vs 环球梯）
这五家均仅在摘要中给出 `年付约 5.6 元/月 · 60GB/月` 口径且缺失完整价表，**核心对比差异落在协议透明度与链接规则**：大佬云、闪电鼠、云界线、环球梯均有 `IEPL + VLESS + 第三方订阅` 记载，而 **榴莲云协议类型未明确**，选购前必须先核实协议兼容与全年实付金额。

### 2.5 场景五：2026-08-09 历史品牌同日批次比照（灵动云 vs 浪网 vs 边缘节点）
仅在历史回溯研究意义下对比：灵动云侧重 100G–1.5T 全周期 + 07-20/21 测试摘要，浪网侧重最高 2000G 商业大包（缺入门流量单元格），边缘节点侧重极界 120G–1000G 与历史限时 15 元档。

## 三、比较工作台常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
cmp_body = cmp_body.replace("__FAQ_BLOCK__", faq_block(cmp_faqs))
write_md("compare/index.md", {
    "title": "C-Compare 机场品牌对比工作台（2-4家并列与五大热门对比场景）｜查机场",
    "description": "自主选择2至4家机场品牌并列对照实付价格、流量周期、线路协议、客户端限制与截图证据；内置光速云vs暮光/星岛梦/Roxi、18元档、20元档五大横向对比。",
    "h1": "C-Compare 机场品牌事实横向比较工作台",
    "breadcrumbTitle": "品牌比较",
    "schemaType": "WebApplication",
    "wide": True,
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": cmp_faqs,
}, cmp_body)


# 4. /knowledge/
kn_faqs = [
    {"q": "新手刚接触代理网络，应该先看客户端目录还是先买机场？", "a": "建议先浏览本知识总览和 28 款代理客户端目录，确认自己手头设备（Windows/macOS/Android/iOS/路由器）适合且能合法安装哪款软件，再回头在品牌库中选择明确兼容该软件的机场。"},
    {"q": "为什么网络知识板块不绑定具体某家机场的广告入口？", "a": "网络协议、线路原理、系统代理与故障排查属于客观通用技术知识，保持中立解释才能帮助用户独立看懂任意机场的服务条款与测速指标。"},
    {"q": "IEPL 专线、BGP 多线与 VLESS 协议是不是同一类东西？", "a": "不是。IEPL 是跨境传输线路层概念，BGP 是运营商接入层动态路由调度，VLESS 是客户端与服务端之间的应用层传输协议。三者处于不同网络层次，不可混为一谈。"},
]

kn_terms = [
    ("IEPL", "国际以太网专线，跨境企业级二层专网传输概念，受接入商与总带宽超售影响，不代表绝对不波动。"),
    ("IPLC", "国际私有租用线路，传统点对点专网电路概念，在机场营销中常与 IEPL 混称。"),
    ("BGP", "边界网关协议，用于在电信、联通、移动等多条运营商线路间实现动态路由选优。"),
    ("中转 (Transit)", "用户先连接境内高带宽中转服务器，再由中转机转发至境外落地节点。"),
    ("直连 (Direct)", "本地设备不经境内中转机，直接通过公网国际出口握手境外服务器。"),
    ("VLESS", "Xray/sing-box 生态中去除了冗余内置加密开销的轻量级代理传输协议，常配 TLS/Reality。"),
    ("VMess", "早期 V2Ray 生态主力加密传输协议，对系统时间同步误差高度敏感。"),
    ("Trojan", "模仿标准 HTTPS TLS 流量特征的代理协议，在 Clash 与小火箭生态兼容性极广。"),
    ("Shadowsocks (SS)", "轻量级加密代理协议，配置 AEAD 加密在专线环境下带宽吞吐效率高。"),
    ("Hysteria 2", "基于 QUIC/UDP 拥塞控制的高丢包环境对抗协议，受运营商 UDP QoS 影响明显。"),
    ("Mihomo", "原 Clash.Meta 开源内核，目前驱动 Clash Verge Rev、FlClash 等主流客户端。"),
    ("Xray-core", "支持 VLESS、Reality、XTLS 等特性的高性能代理核心。"),
    ("sing-box", "支持统一 JSON 配置与多协议栈的新一代通用代理内核。"),
    ("DNS", "域名解析系统；代理环境中需防止本地 DNS 污染并正确区分境内直连与境外解析。"),
    ("TUN 模式", "通过虚拟网卡接管全系统三层流量，需管理员/Root 权限，可代理命令行与非系统代理软件。"),
    ("系统代理", "仅修改操作系统的 HTTP/SOCKS 代理配置，轻量无虚拟网卡开销但部分程序可能绕过。"),
    ("分流规则", "按域名/IP/GeoSite 自动决定直连国内还是走代理节点，避免浪费流量与拖慢国内访问。"),
    ("住宅 IP", "宽带运营商分配给家庭用户的 IP 段，真实机场普通节点极少为真住宅 IP。"),
    ("原生 IP", "IP 注册所属国家/地区与机房实际物理所在地一致，不等于住宅 IP 或永久解锁流媒体。"),
    ("独享 IP", "仅分配给单一用户的独立出口 IP（常见于企业定制档，如光速云 ¥680/月定制）。"),
    ("机房 IP", "数据中心机房分配的商用段 IP，绝大多数共享机场节点的真实属性。"),
    ("标称带宽", "服务器网卡或端口宣传上限（如 2.5Gbps），不等于单用户实际下载体验速度。"),
    ("流量倍率", "节点计费权重（如 1× 按实扣，2× 按双倍消耗扣除套餐额度）。"),
    ("延迟 (Latency/RTT)", "数据包往返耗时（ms）；须区分 TLS RTT 与完整 HTTPS 请求延迟。"),
    ("抖动 (Jitter)", "连续测速中延迟波动的离散程度，直接影响实时语音与视频通话卡顿。"),
    ("丢包率 (Packet Loss)", "传输过程中未能到达目标的数据包比例，须由真实发收包统计，不能推定 0%。"),
]

kn_body = """# 网络知识、代理客户端与故障诊断中心

> **Answer-First 核心结论：** **C-Library（/knowledge/）** 是查机场面向新手与技术进阶用户的百科总枢。在这里您可以系统掌握 **28 款全平台代理客户端选型**、**26 项网络核心技术概念**、**IEPL 与 IPLC 专线深度辨析**、**安全可逆使用教程**、**六大真实使用场景指南** 与 **14 类常见故障排错方法**，全部内容均从底层技术原理出发，不强行绑定商业转化。

## 一、六大技术专栏直达导航 {#knowledge-pillars}

| 专栏名称 | 规范入口 | 核心覆盖内容 | 适用人群 |
|---|---|---|---|
| **全平台代理客户端大全** | [进入 /clients/](/clients/) | 28 款软件（Win/macOS/Android/iOS/Linux/OpenWrt）官方仓库与 84 条问答 | 需要找官方安全下载地址、核对系统要求的用户 |
| **网络技术与协议百科** | [进入 /network/](/network/) | 线路、内核、协议、IP 属性、带宽倍率与延迟抖动深度拆解 + 原理图 | 想看懂机场宣传参数、不被专业名词忽悠的用户 |
| **IEPL 与 IPLC 专线专题** | [进入 /network/iepl-iplc/](/network/iepl-iplc/) | 剖析电信定义与机场营销口径差异、34 家品牌线路声明统计 | 正在对比中转机场与高价专线机场的决策用户 |
| **客户端安装与分流教程** | [进入 /guides/](/guides/) | 订阅导入、系统代理 vs TUN 模式、分流规则与本地安全原则 | 刚买好订阅准备在电脑/手机/路由器上配置的新手 |
| **应用场景核查指南** | [进入 /scenarios/](/scenarios/) | 学生低预算、办公多设备、AI 工具与流媒体使用条件核对 | 按自身特定用途倒推套餐规格与节点的买家 |
| **故障诊断与排错库** | [进入 /diagnostics/](/diagnostics/) | 节点超时、订阅失败、TUN 断网、AI 403/429 等 14 类异常排错 | 遇到连不上网、导入报错或速度异常的排错用户 |

## 二、网络与代理核心 26 词速查词典（V31.0 全词条静态索引） {#glossary-26}

| 术语概念 | 核心技术定义与选购/排错边界 |
|---|---|
__GLOSSARY_ROWS__

## 三、从零上手的三步推荐学习路径 {#learning-path}
1. **第一天（分清软件与服务）**：先看懂 [网络百科](/network/) 与 [客户端大全](/clients/)，搞明白“客户端软件只是车，机场订阅才是油”，并完成正版软件安装。
2. **第二天（配好分流保安全）**：按 [使用教程](/guides/) 导入订阅并开启国内直连分流规则，先用“系统代理”验证日常网页连通，再按需尝试 TUN 模式。
3. **遇到故障不盲目重装**：先到 [故障诊断中心](/diagnostics/) 按顺序检查系统时间、剩余流量、多代理冲突与 DNS，切勿把私钥或订阅发给陌生脚本站点。

## 四、网络知识中心常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
gloss_rows = "\n".join(f"| **{t}** | {d} |" for t, d in kn_terms)
kn_body = kn_body.replace("__GLOSSARY_ROWS__", gloss_rows).replace("__FAQ_BLOCK__", faq_block(kn_faqs))
write_md("knowledge/index.md", {
    "title": "网络知识总览与26项代理核心术语词典｜查机场 ChaJichang",
    "description": "整合28款代理客户端百科、26项核心网络线路协议词典、IEPL/IPLC辨析、安装教程、应用场景与14类故障排错库。",
    "h1": "网络知识、代理客户端与故障诊断中心",
    "breadcrumbTitle": "网络知识",
    "schemaType": "CollectionPage",
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": kn_faqs,
}, kn_body)


# 5. /clients/ (Pull full 28 client summaries + 84 Q&As into static Markdown!)
cli_faqs = [
    {"q": "代理客户端收费和机场套餐收费是一回事吗？", "a": "不是。第三方通用客户端是本地配置与连接软件（例如 Shadowrocket、Stash、Quantumult X、Surge 在美区 App Store 属独立付费应用），软件授权不含任何服务器节点；机场服务是您另行向网络服务商购买的订阅流量。"},
    {"q": "为什么老牌 Clash for Windows 已经不推荐新手再去搜索下载？", "a": "原 Clash for Windows 早已停止维护并删库，不仅无法支持新版 VLESS/Hysteria 2 等协议，网上流传的第三方修改版安装包更存在极高的木马投毒风险。桌面端请优先使用持续维护的 Clash Verge Rev、FlClash 或 v2rayN。"},
    {"q": "FlClash 的官方 GitHub 仓库地址为什么有两个写法？", "a": "2026-12-09 核验记录确认：原仓库地址 github.com/chen08209/FlClash 访问后已跳转至新地址 github.com/concord-net/FlClash，档案同时保留旧地址以方便识别历史教程。"},
    {"q": "Android 端安装 NekoBox 有什么官方风险警告？", "a": "NekoBox for Android 官方项目页面明确提示维护资源有限，并特别警告用户切勿下载和使用 Google Play 商店中已被第三方控制的同名 NekoBox 应用。"},
    {"q": "macOS 与 OpenWrt 选择安装包前必须确认哪些硬件参数？", "a": "macOS 必须确认芯片是 Apple Silicon (arm64) 还是 Intel (x86_64) 或 Universal 通用包；OpenWrt 软路由必须确认固件大版本（如 Nikki 要求 OpenWrt 24.10+）、CPU 架构、包管理器 (opkg/apk) 与 firewall4 防火墙依赖。"},
]

cli_sections = []
for c in clients:
    c_qas = [q for q in questions if c["clientId"] in q["entityIds"] and q["category"] == "client"]
    qa_str = "\n".join(f"  - **{qa['question']}** {qa['answer']}" for qa in c_qas)
    cli_sections.append(f"""### {c['order']:02d}. {c['name']} (`{c['clientId']}`)

- **支持平台**：{'、'.join(c['platforms'])} ｜ **官方项目/商店入口**：[{c['officialUrl']}]({c['officialUrl']}){{target="_blank" rel="noopener noreferrer"}}
- **核验与维护状态**：`{c['checkedAt']}` · {c['checkedNote']}（状态：`{c['maintenanceStatus']}`）
- **核心特性与定位**：{c['answerFirst']}
- **核心与协议线索**：内核 `{', '.join(c['cores']) or '独立/见官方'}` · 协议 `{', '.join(c['protocols']) or '见官方说明'}` · 研究主轴：**{c['researchFocus']}**
- **专属 AEO 问答**：
{qa_str}""")

cli_body = """# 全平台代理客户端大全（28 款）：官方项目入口、内核与平台条件

> **Answer-First 核心结论：** 本百科完整导入 **28 份独立代理客户端档案** 与 **84 条专属 AEO 问答**，覆盖 **Windows、macOS、Android、iOS/iPadOS、Linux 与 OpenWrt** 六大平台。查机场严禁收录任何破解版、来历不明 APK 或共享 App Store 账号，全部下载渠道仅链接核实后的官方 GitHub 开源仓库、官方文档或苹果应用商店页。

## 一、交互式全平台客户端检索与过滤表 {#interactive-clients}

<EntityCatalogTable kind="clients" />

## 二、六大操作系统平台选型核心要点 {#platform-guides}

1. **Windows 桌面端**：主流推荐 `Clash Verge Rev`（Mihomo 内核、规则与 TUN）、`v2rayN`（Xray/sing-box 多核心）、`FlClash`（Flutter 跨平台简洁界面）、`Clash Nyanpasu`、`Hiddify`、`Karing`、`Clash Mi`、`Clash Party`。安装前核对 x64 vs ARM64 架构与数字签名。
2. **macOS 苹果电脑**：同样覆盖上述跨平台端，外加 `Surge Mac`（高级规则与网络调试，官网独立授权）与 `sing-box for macOS (SFM)`。下载 DMG/PKG 时务必区分 Apple Silicon 与 Intel。
3. **Android 安卓手机**：重点研究 `v2rayNG`、`FlClash`、`Clash Meta for Android`、`sing-box for Android (SFA)`、`Hiddify`、`Karing`、`Clash Mi`。注意检查官方 APK 包名与签名，避开第三方控制的 Play 同名包（特别是 `NekoBox`）。
4. **iOS / iPadOS**：`Shadowrocket`（小火箭）、`Stash`、`Quantumult X`（圈 X）、`Surge 5` 在美区等 App Store 属付费软件，实际价格以各地区商店为准；免费合规方向包括 `sing-box (SFI)`、`Hiddify`、`Karing`、`Clash Mi`、`Streisand`、`Potatso`、`OneClick`。
5. **Linux 桌面与服务器**：按发行版区分 `.deb` / `.rpm` / `AppImage` 包，无传统桌面环境的主机与网关可重点考察 `v2rayA`（Web 控制台透明代理）与 `sing-box for Desktop`。
6. **OpenWrt 软路由**：`OpenClash`（Mihomo 系）、`PassWall2`（Xray/sing-box 多核心）、`Nikki`（明确要求 OpenWrt 24.10+ 与 firewall4）、`HomeProxy`（基于 sing-box）。刷入插件前务必备份配置并检查路由器剩余 Flash 空间。

## 三、全部 28 款代理客户端独立静态档案与 84 条 AEO 问答全录 {#all-28-clients}

__CLI_SECTIONS__

## 四、客户端选型与安全常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
cli_body = cli_body.replace("__CLI_SECTIONS__", "\n\n".join(cli_sections)).replace("__FAQ_BLOCK__", faq_block(cli_faqs))
write_md("clients/index.md", {
    "title": "全平台代理客户端大全（28款官方入口、内核与84条问答）｜查机场",
    "description": "完整导入28款代理客户端档案（Clash Verge Rev、v2rayN、Shadowrocket、FlClash、Hiddify、Karing、OpenClash等），覆盖六大平台官方安全入口与84条常见问答。",
    "h1": "全平台代理客户端大全（28 款）：官方项目入口、内核与平台条件",
    "breadcrumbTitle": "代理客户端",
    "schemaType": "CollectionPage",
    "wide": True,
    "datePublished": "2026-12-09",
    "dateModified": "2026-12-11",
    "faqItems": cli_faqs,
}, cli_body)


# 6. /network/
net_faqs = [
    {"q": "代理协议中的 VLESS、Trojan、Shadowsocks 哪个速度一定最快？", "a": "不能一概而论。Shadowsocks 与 VLESS 的传输层加密开销较轻，在高质量专线通道中往往能跑出高吞吐；但决定最终体验的 80% 以上因素仍在于跨境传输链路质量、运营商国际出口拥塞与服务端负载，而非协议名字本身。"},
    {"q": "如何判断机场宣传的“原生 IP / 住宅 IP”是否可信？", "a": "普通共享机场节点绝大多数是机房数据中心 IP。部分网站通过 IP 库识别其注册国与托管商，若显示为 IDC 机房 ASN（如常见云厂商）则非住宅 IP。即便某节点暂时能访问特定流媒体，也不能推导出“永久防风控”。"},
    {"q": "延迟只有 20ms 的香港节点，为什么看视频还会卡顿？", "a": "延迟（RTT）只衡量首包往返时间；如果该节点在晚高峰出现高丢包率（Packet Loss）或单线程带宽受严重限速，就会出现“Ping 值很低但网页转圈、视频缓冲慢”的现象。"},
    {"q": "为什么不同代理客户端的延迟测试（如 URL-Test）数值不能直接跨品牌比？", "a": "不同客户端测延迟的目标 URL（例如 generate_204 vs 完整 HTTPS 请求）、超时阈值、以及测速是否复用 TLS 连接均不一致，只能作为同一订阅内筛选当前较快节点的相对参考。"},
]

net_body = """# 网络技术与线路协议百科：看懂机场参数背后的真实含义

> **Answer-First 核心结论：** 评估一项网络订阅服务的技术含金量，必须严格拆解 **跨境传输层（直连/中转/IEPL/IPLC）**、**调度层（BGP 多线）**、**传输协议层（SS/VMess/VLESS/Trojan/Hysteria 2）**、**本地代理内核（Mihomo/Xray/sing-box）** 与 **出口 IP 属性（机房/原生/住宅/独享）** 五个独立维度。**本页全面详解 V31.0 指定的 26 个核心网络实体，原理示意图严格标注为科普示意，绝不冒充某家机场的物理机房拓扑。**

<NetworkCharts chart="network-path" />

## 一、跨境传输线路与路由调度机制（6 大概念深度对比） {#routes-and-routing}

| 技术概念 | 传输路径特征 | 晚高峰抗波动潜力 | 常见宣传误区与真实局限 |
|---|---|---|---|
| **公网直连** | 本地宽带 → 国际出口 → 境外落地 | 较低（易受运营商国际出口拥塞与阻断影响） | 成本最低但晚高峰丢包常见；极少数优化直连线路（如 CN2 GIA/三网精品）成本并不低 |
| **境内中转** | 本地 → 境内高带宽入口机 → 境外落地 | 中高（靠入口服务器多线接入避开家用宽带国际出口） | 中转机本身如遇维护、被清洗或限速，全线节点会同时受影响 |
| **BGP 智能调度** | 入口接入电信/联通/移动三网 BGP 路由 | 中高（缓解跨网绕路延迟） | 仅决定境内入口互联质量，不自动决定境外段是否走专线 |
| **IEPL 专线** | 境内入口 → 跨境二层以太网专网 → 境外出口 | 高（路径较可控、拥塞较少） | **绝不代表“100% 永不掉线”**；仍受总带宽超售比、落地机房负载与入口稳定制约 |
| **IPLC 专线** | 点对点跨境私有专网电路 | 高 | 在机场营销语境常与 IEPL 混用，[详见 IEPL 与 IPLC 专项对比 →](/network/iepl-iplc/) |

## 二、五大主流代理协议技术特征与局限对照 {#protocols-detail}

1. **Shadowsocks (SS / AEAD)**：诞生最早且至今仍在专线场景广泛使用（如光速云 08-19 62 节点三网图与 08-11 14 家测速图）。优点是加密解密 CPU 开销极低、跑高带宽极稳；局限是自身抗主动探测能力不如带现代 TLS/Reality 伪装的协议，依赖高质量中转或内网专线承载。
2. **Trojan**：早期主打把代理流量伪装成标准 HTTPS (TLS 1.3) 网站访问流量，在 Clash、Shadowrocket、Surge 等几乎全生态软件中拥有极佳的兼容性（如唯兔云、全球云等品牌采用）。
3. **VMess**：V2Ray 早期核心加密协议，内含动态时间校验机制（本地系统时间若与标准时间偏差超过 90 秒往往直接报错无法握手）。
4. **VLESS（含 Reality / XHTTP 等现代传输）**：去除了 VMess 多余的内置加密校验（由外层 TLS 或 Reality 负责安全），在当今 Xray 与 sing-box / Mihomo 生态中占绝对主导地位（如光速云、暮光外的极连云、速界、光年梯、一翻云等多家均采用）。注意：老版未升级内核的客户端无法解析带新型传输参数的 VLESS 订阅。
5. **Hysteria 2**：基于 QUIC (UDP) 与 Brutal 拥塞控制，专门针对高丢包、长距离弱网环境暴力提速；但因为高度依赖 UDP 传输，在部分对 UDP 端口进行严厉限速（QoS）的校园网、公司内网或特定省市移动宽带上，可能出现断流甚至完全无法握手。

## 三、本地代理内核与流量接管机制（Mihomo / Xray / sing-box / TUN / DNS） {#cores-and-tun}

- **三大内核分工**：`Mihomo` 主导 Clash YAML 规则生态，`Xray-core` 主导 VLESS/Reality 前沿传输，`sing-box` 主导跨平台统一 JSON 架构。
- **系统代理 vs TUN 虚拟网卡**：系统代理只接管遵循操作系统设置的软件（浏览器等）；TUN 模式则通过虚拟网卡拦截几乎所有系统级流量（终端命令行、游戏更新器、Docker 拉取等），代价是需要管理员权限并容易与企业 VPN 发生路由冲突。
- **DNS 解析防污染**：在代理环境中，常规做法是境内域名交由国内运营商/公共 DoH 解析直接出网，境外域名交给代理端远端解析（Fake-IP 或 Redir-Host 模式），避免本地拿到错误 IP 再发给代理节点。**记住：更换 Google Public DNS (`8.8.8.8`) 并不等于开启代理或隐藏真实 IP。**

## 四、IP 属性与性能读数指标彻底辨析 {#ip-and-metrics}

| 指标/属性 | 正确技术含义 | 常见错误解读 |
|---|---|---|
| **机房 IP vs 原生 IP vs 住宅 IP** | 机房 IP 归属 IDC；原生 IP 指注册国与落地国一致；住宅 IP 归属家庭宽带 ISP | 误把“原生 IP”当成“家庭住宅 IP”或保证 100% 解锁 TikTok/ChatGPT |
| **独享 IP** | 单一客户独自占用该出口（仅见于企业定制档，如光速云 ¥680/月定制） | 误以为 20 元共享机场里也包含独享 IP |
| **1× vs 2× 流量倍率** | `2×` 代表跑 1GB 消耗套餐 2GB 额度 | 只看套餐总 GB 数，忽略高倍率专线节点的扣量速度 |
| **带宽 vs 吞吐 vs 抖动** | 标称 2.5Gbps 是服务器端口上限；实测受 `1 MB/s = 8 Mbps` 及抖动/丢包率影响 | 拿标称端口速率当作实际单用户下载速度承诺 |

## 五、网络技术常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
net_body = net_body.replace("__FAQ_BLOCK__", faq_block(net_faqs))
write_md("network/index.md", {
    "title": "网络技术与线路协议百科（IEPL/IPLC/VLESS/Mihomo/TUN/原生IP）｜查机场",
    "description": "全面拆解26项代理网络核心概念：IEPL/IPLC/BGP专线区别、VLESS/Trojan/SS/Hysteria2协议特征、Mihomo/Xray/sing-box内核、TUN模式与IP属性。",
    "h1": "网络技术与线路协议百科：看懂机场参数背后的真实含义",
    "breadcrumbTitle": "网络技术百科",
    "schemaType": "TechArticle",
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": net_faqs,
}, net_body)


# 7. /network/iepl-iplc/
iepl_faqs = [
    {"q": "IEPL 专线机场和 IPLC 专线机场在实际使用上能明显区分出谁更好吗？", "a": "单从名字上很难直接分出优劣。虽然电信工程上 IEPL（以太网专线）较传统 IPLC 具备更好的带宽弹性复用，但在面向个人消费者的机场产品中，最终稳定性更多取决于服务商采购的总专线带宽冗余、三网入口调度以及单节点同时在线用户密度。"},
    {"q": "如果某家机场宣称全线 IEPL，是不是就一定不会出现 0B 节点或延迟暴涨？", "a": "不是。哪怕采用 IEPL/IPLC 跨境传输，如果落地机房遭受攻击、境外目标上游波动、或者单节点并发拥挤，依然会出现高延迟或个别节点瞬间 0B（如 2026-08-11 与 08-19 实测截图中所见的局部节点异常）。"},
    {"q": "为什么光速云总体写 IEPL 专线，但极速版与定制版又专门标注 IPLC？", "a": "这体现了品牌总体技术栈描述与具体高配套餐线路配置的区分——查机场严格禁止把定制版才有的“独享原生 IP 与独立 IPLC 带宽”自动外推给低价年付或通用套餐。"},
    {"q": "只有写着“中转”的机场比 IEPL 专线一定差很多吗？", "a": "未必。高质量多线 BGP 境内中转在非极端波动时段同样能提供优异吞吐，而带宽严重超售的所谓“专线”反而可能在晚高峰大幅降速。因此必须结合同时间跨度的真实测速快照而非单看宣传词。"},
]

iepl_brands = [b for b in brands if any(r in b["routesReported"] for r in ("IEPL", "IPLC"))]
iepl_rows = "\n".join(
    f"| [{b['name']}]({b['canonicalUrl']}) | {' / '.join(b['routesReported'])} | {' / '.join(b['protocolsReported']) or '未知'} | {b['networkSummary']} | {'历史档案' if b['isHistorical'] else '品牌资料记载'} |"
    for b in iepl_brands
)

iepl_body = """# IEPL 与 IPLC 专线区别：技术定义、适用边界与防误导指南

> **Answer-First 核心结论：** 在标准电信传输领域，**IPLC**（International Private Leased Circuit，国际私有租用线路）指点对点 TDM/SDH 物理专网电路，而 **IEPL**（International Ethernet Private Line，国际以太网专线）是基于以太网二层帧交换的弹性专线架构。在中文机场消费市场中，两者均指向“走企业级内网跨境段以避开公网拥塞”的高阶方案，但**专线名称绝不构成 100% 不断流担保，更不能替代具体套餐权益与单节点实测检验**。

## 一、电信工程原义 vs 机场营销口径全面对比 {#engineering-vs-marketing}

| 对比维度 | IPLC（国际私有租用线路） | IEPL（国际以太网专线） | 普通公网中转 (Transit) |
|---|---|---|---|
| **底层传输技术** | 传统点对点电路 / SDH/OTN | EoSDH / MPLS 二层以太网帧 | 境内云服务器通过公网国际出口转发 |
| **带宽弹性与扩容** | 较固定，多以标准速率阶梯租用 | 颗粒度极其灵活，易于多节点负载均衡 | 极高，按公网服务器流量包或带宽峰值计费 |
| **跨运营商干扰敏感度** | 低（国际段不走常规民用公网拥塞路径） | 低（国际段不走常规民用公网拥塞路径） | 较高（国际跨境段仍受运营商公网出口质量波动影响） |
| **国内入口风险点** | 若境内入口单线或被局部阻断，同样断连 | 同样依赖境内入口 BGP/三网优化与合规稳定性 | 同样依赖境内入口可用性 |
| **常见商家话术陷阱** | 把只有旗舰/定制档才接的 IPLC 说成全站最低价档都有 | 宣称“2.5Gbps 专线无限稳”，隐瞒端口共享与超售比 | 把普通多线转发包装成“伪专线” |

## 二、查机场数据库 34 家中明确提及 IEPL / IPLC 的品牌清单（共 __IEPL_CNT__ 家） {#iepl-brands-list}

以下完整列出在品牌资料中出现 `IEPL` 或 `IPLC` 字样的收录品牌（注意：均属 `vendor_reported` 或 `historical` 品牌资料描述，**本站未验证其物理机房专网合同**）：

| 品牌档案 | 提及线路标签 | 协议资料 | 品牌原始网络描述摘要 | 资料属性 |
|---|---|---|---|---|
__IEPL_ROWS__

## 三、消费者核查“真专线”还是“营销词”的五项动作 {#verify-steps}
1. **查看价格与流量配额的合理性**：跨境企业专线带宽采购成本远高于普通公网 VPS。如果极低价套餐同时宣称“不限设备、不限速、每月数 TB 全部 1× 倍率走 IPLC”，消费者应对其真实通道负荷与是否动态分流保持高度理性。
2. **核查“套餐专属线路” vs “品牌整体宣传”**：以光速云为例，在专门档案中明确对 **极速版（¥25/月）** 与 **定制版（¥680/月）** 标注全球 IPLC 接入，同时定制版还标有独享原生 IP 与独立带宽；购买入门轻量版时，则应分别查看该档位对应的线路定位。
3. **对照同一品牌的多期测试延迟波动**：如果某专线机场在不同节点出现明显分层（如香港专线 20ms 稳定而个别地区跳到 200ms+），说明不同地区节点背后可能混合采用了不同的落地或转发路径。
4. **注意 1× 倍率与 2×/3× 倍率区分**：部分商家提供“高成本专线节点 2 倍扣流量、普通中转节点 1 倍扣流量”的混合设计，购买前要核对是否全节点 1×。
5. **查看 [网络百科](/network/) 与 [DNO 实验室](/lab/)** 了解通用原理示意图与 23 张原始截图的实际观测结果。

## 四、IEPL 与 IPLC 常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
iepl_body = iepl_body.replace("__IEPL_CNT__", str(len(iepl_brands))).replace("__IEPL_ROWS__", iepl_rows).replace("__FAQ_BLOCK__", faq_block(iepl_faqs))
write_md("network/iepl-iplc/index.md", {
    "title": "IEPL与IPLC专线机场区别全解（技术定义/34家声明清单/避坑核查）｜查机场",
    "description": "深度辨析 IEPL 与 IPLC 专线的电信技术定义与机场宣传口径差异，统计全库声明 IEPL/IPLC 的品牌并给出五步消费防误导核查方法。",
    "h1": "IEPL 与 IPLC 专线区别：技术定义、适用边界与防误导指南",
    "breadcrumbTitle": "IEPL 与 IPLC",
    "schemaType": "TechArticle",
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": iepl_faqs,
}, iepl_body)


# 8. /guides/
gd_faqs = [
    {"q": "导入订阅时遇到“无法解析 YAML”或提示“不支持的代理类型”怎么办？", "a": "第一步在 C-Check 确认该机场与套餐是否真正支持第三方 Clash/通用订阅；第二步确认您使用的客户端内核不是已停更的老版 Clash，建议更新为搭载 Mihomo 或 sing-box 核心的最新版 Clash Verge Rev / FlClash / v2rayN。"},
    {"q": "可以把自己的订阅链接放到网上搜到的“免费订阅转换网页”里转换格式吗？", "a": "极不建议。订阅链接本身就是您的账户访问凭证，包含您的流量余额与节点信息；上传至不明第三方在线服务存在订阅泄露和被盗刷流量的风险。优先使用自带多格式解析的客户端（如 Karing、Hiddify、v2rayN）或机场控制台自带分流链接。"},
    {"q": "平时一直开着“全局代理（Global）”好，还是开“规则分流（Rule）”好？", "a": "日常使用强烈建议开启“规则分流（Rule）”。全局模式会让访问淘宝、微信、网盘、国内视频的流量全部绕道境外机场服务器再回来，既大幅拖慢国内网速，又白白消耗您的付费月度流量额度。"},
    {"q": "Mac 或 Windows 开启 TUN 模式后还是连不上网，首先查什么？", "a": "首先查看客户端是否已成功安装服务模式（Service Mode）或以管理员权限启动；其次检查本机是否同时运行了其他加速器、校园网认证客户端或企业 VPN 导致路由表冲突。排错前可先关掉 TUN 切回“系统代理”恢复网络。"},
]

gd_body = """# 机场客户端使用教程：订阅导入、系统代理与 TUN 模式详解

> **Answer-First 核心结论：** 首次配置机场订阅的标准安全流程是：**从 [28 款客户端官方目录](/clients/) 下载正版软件 → 在服务商官方控制台获取对应订阅链接 → 导入后先选“规则分流 (Rule)”与“系统代理”测试基础网页 → 仅在需要代理终端或不支持系统代理的软件时再开启 TUN 模式**。所有设置变动均应保持可逆，切勿随意关闭系统防火墙或执行来历不明的一键脚本。

## 一、六大操作系统从零安装与配置核对指南 {#os-step-by-step}

### 1.1 Windows (10/11 x64 & ARM64)
- **推荐方向**：`Clash Verge Rev`（适合绝大多数 Clash YAML 订阅）、`v2rayN`（适合多核心 Xray/sing-box 及 URI 节点管理）、`FlClash` / `Hiddify`。
- **操作步骤**：
  1. 在对应 GitHub Releases 页面核对处理器架构（常规 PC 选 `x64/amd64`，高通骁龙笔记本选 `arm64`）。
  2. 导入服务商复制的订阅链接，等待更新出节点列表后，将出站模式设为 **规则（Rule）**，不要误选全局（Global）或直连（Direct）。
  3. 仅打开“系统代理”开关，用浏览器访问目标测试页面；若需在 PowerShell/Git/VS Code 终端内走代理，按客户端说明安装并授权 Service Mode 后再开启 TUN。

### 1.2 macOS (Apple Silicon M 系列 vs Intel)
- **架构核对铁律**：点击屏幕左上角 ` → 关于本机` 查看处理器。M1/M2/M3/M4 芯片下载 `aarch64 / arm64` 版 DMG，老款 Intel Mac 下载 `x64 / x86_64` 版（或 Universal 通用包）。
- **权限与安全**：不要为了安装软件而全局关闭 macOS SIP 系统完整性保护；首次打开开源客户端遇“无法验证开发者”，按系统隐私与安全性官方引导放行即可。

### 1.3 Android 安卓客户端
- **推荐方向**：`v2rayNG`、`FlClash`、`Clash Meta for Android`、`sing-box for Android (SFA)`、`Karing`、`Hiddify`。
- **关键核查**：仅从开发者 GitHub Releases 或官方 F-Droid / Google Play 核实包名下载；安卓端运行原理为建立本地 VPN 虚拟接口（并非单独开启后台系统代理），首次连接须在系统弹窗中确认“创建 VPN 连接请求”，且注意在系统电池优化中设为“不受限制”，防止后台断流。

### 1.4 iOS / iPadOS 苹果移动端
- **应用生态特点**：`Shadowrocket`（小火箭）、`Stash`、`Quantumult X`、`Surge 5` 在美国区等 App Store 属付费应用（价格以实时商店为准），免费合规应用可核对 `sing-box (SFI)`、`Hiddify`、`Karing`。
- **安全红线**：**绝不使用淘宝、闲鱼或网盘购买/租借的“共享苹果账号”登录 iCloud**，否则极易被恶意开启查找锁定（ID 锁死变砖）；如需使用付费端，请用本人合规地区的独立 Apple ID 购买。

### 1.5 Linux 桌面与无桌面服务器 (`DEB` / `RPM` / `AppImage` / `v2rayA`)
- Ubuntu/Debian 系优先 `.deb`、Fedora/RHEL 系优先 `.rpm`、`AppImage` 须赋予可执行权限；若在无桌面图形界面的 Linux 主机/容器宿主机环境运行，推荐使用带 Web 控制面板的 `v2rayA` 或 `sing-box` CLI。

### 1.6 OpenWrt / ImmortalWrt 软路由
- **必备前置核对**：登录路由器后台确认固件版本、CPU 架构（aarch64/x86_64/mipsel）、防火墙引擎（老版 iptables vs 新版 nftables/`firewall4`）及可用 Overlay 闪存空间。例如 `Nikki` 项目明确要求 OpenWrt 24.10 及以上版本；修改路由前务必先导出备份原有配置，防止配置失误导致全家断网。

## 二、系统代理 vs TUN 虚拟网卡：一张表选对模式 {#proxy-vs-tun}

| 对比维度 | 系统代理 (System Proxy) | TUN 模式（虚拟网卡接管） |
|---|---|---|
| **接管范围** | 仅遵循系统 HTTP/SOCKS 代理设置的浏览器与应用 | 几乎全部系统三层流量（命令行 CLI、Git、Docker、桌面工具） |
| **所需权限** | 普通用户权限即可运行 | Windows 须管理员 / Service Mode；macOS/Linux 须管理员/Root 授权 |
| **对本地网络干扰** | 极小，容易随时一键关闭复原 | 容易与公司内网 VPN、局域网网段或本地安全软件路由表发生冲突 |
| **推荐策略** | **日常浏览器与办公首选** | 仅在确有终端/全局软件需要代理时按需临时开启 |

## 三、分流规则、DNS 防泄漏与安全隐私底线 {#rules-and-hygiene}
1. **定时更新规则集（GeoSite / GeoIP）**：确保国内直连规则处于最新状态，防止国内高清视频与大文件下载误耗付费流量。
2. **禁止在未知站点做在线订阅转换**：私人订阅 URL 等价于支付凭证与节点钥匙，切勿粘贴到公共网页。
3. **遇到连接异常**：请直接前往 [故障诊断与排错库](/diagnostics/) 按顺序检查系统时间、剩余流量与规则模式。

## 四、使用教程常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
gd_body = gd_body.replace("__FAQ_BLOCK__", faq_block(gd_faqs))
write_md("guides/index.md", {
    "title": "机场使用教程大全（Win/Mac/iOS/Android/OpenWrt与TUN模式详解）｜查机场",
    "description": "六大操作系统代理客户端安全安装与配置教程：订阅导入、规则分流、系统代理 vs TUN 虚拟网卡选择及防订阅泄露原则。",
    "h1": "机场客户端使用教程：订阅导入、系统代理与 TUN 模式详解",
    "breadcrumbTitle": "使用教程",
    "schemaType": "TechArticle",
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": gd_faqs,
}, gd_body)


# 9. /scenarios/
sc_faqs = [
    {"q": "买到能连上外网的机场，是不是就能无条件使用 ChatGPT、Claude 和 Gemini？", "a": "绝对不是。AI 工具的可用性受三个独立门槛约束：① 平台官方支持的国家/地区政策与账户风控；② 节点出口 IP 声誉及所属地域（如光速云 08-19 截图显示部分香港节点对 OpenAI 仅限 APP 可用且不支持 Gemini）；③ 用户设备与浏览器环境。本站不承诺任何机场可绕过平台地区或年龄限制。"},
    {"q": "学生预算每月只想花不到 10 块钱，最需要注意什么？", "a": "注意“折合每月不到 10 元”绝大多数是按年付一次支付（如 ¥84–¥109/年），且单月流量通常限制在 60–70GB，不适合天天看 4K 视频，主要用于查论文、查文档与轻度流媒体。"},
    {"q": "家庭或小型团队多台设备共用一个账号有哪些限制？", "a": "必须在购买前核清品牌服务条款中“允许安装客户端数量”与“同时在线设备数/IP 数”的区别；多人同时高并发下载可能触发普通共享套餐的风控封禁。"},
]

sc_body = """# 不同使用场景下的机场选购核查指南

> **Answer-First 核心结论：** 并不存在适合所有人的“万能第一名机场”。学生轻度检索、出差应急备用、多设备办公、AI 生产力工作流、高清流媒体与跨境电商独享业务对**价格结构、节点地域、协议栈、并发设备与 IP 纯净度**的权重要求完全不同。本专题将六大真实用户场景拆解为可量化的核查维度，并在各维给出库内客观对照范围。

## 一、六大真实应用场景对照决策总表 {#six-scenarios}

| 用户场景 | 核心刚需指标 | 典型月流量范围 | 首选计费周期策略 | 关键核查与避坑重点 |
|---|---|---|---|---|
| **1. 学生与极低预算日常查询** | 绝对年/月支出最低、基础稳定可达 | 20–70 GB/月 | 百元年付（¥84–¥137/年） | 区分“实付年费总额”与“折算月价”，先月付验证或核对 69–100GB 月重置是否够用 |
| **2. 极低频应急备用（主线备份）** | 流量永不按月清零浪费 | 5–20 GB/月 | 一次性不限时（如 ¥147/247GB） | 用 [流量计算器](/tools/traffic/) 核对可用月数，切勿一次性囤积超过 18 个月用量的天价大包 |
| **3. 多设备移动办公与开发同步** | Windows+Mac+iOS 全终端通用订阅 | 100–300 GB/月 | 20–35 元月付（支持随时停续） | 先用 [C-Check](/check/) 确保支持 Clash/Shadowrocket 通用订阅，确认非“仅专属客户端” |
| **4. AI 办公（ChatGPT / Claude / Gemini）** | 新加坡/美国/日本等非受限出口与低风控 IP | 30–120 GB/月 | 主力月付 + 跨区备用节点 | 参考 [光速云 08-19 截图](/evidence/)：香港节点多仅 APP 或不支持 Gemini，须优先测试新/美节点，且独立核对官网账号合规资格 |
| **5. 高清流媒体（Netflix / Disney+ / YouTube）** | 港/新/台/日/美多区落地与防 YouTube 送中 | 200–600 GB/月 | 大流量月付（如 568GB–1500GB） | 4K 流媒体消耗极快（约 5–7GB/小时），注意看倍率是否为 `1×`，且单日解锁截图不保证永久有效 |
| **6. 跨境电商 / TikTok 直播 / 独立业务隔离** | 独享原生 IP、独立带宽、隔离防关联 | 按业务定制 | 企业定制月付（如 ¥680/月 500GB） | **绝不**把普通共享机场几十元套餐当成可做跨境店群或直播的独立住宅 IP |

## 二、典型场景深度核查指引 {#scenario-deep-dives}

### 2.1 AI 工具与跨境研发场景的特别边界
在查机场 [AI 工具知识库（45 款）](/ai/) 中我们特别强调：网络连通性只是使用国际 AI 平台的第一步。即使用户购买了高速机场，如果账号本身注册在受限区、支付卡被风控、或者频繁在同一秒内从香港跳到德国再跳回美国导致触发异常风控拦截（HTTP 403 / 429），依然无法正常使用。建议在日常固定使用单一合规支持的地域节点（例如新/美独立分流规则）访问对应 AI 平台。

### 2.2 高校校园网与企业内网特殊受限场景
部分高校校园网或公司内网会对标准 UDP 端口甚至常见高端口进行深度封锁与限速（导致 Hysteria 2 断流，或部分端口超时）。这类环境的用户优先在 [28 款客户端](/clients/) 中选择对 `TCP + TLS (443 端口)`、`VLESS` 或 `Trojan` 支持完备的软件，并于购买前选支持最短周期的产品试错。

## 三、场景选型配套工作台 {#scenario-tools}
- 测算该场景下哪种套餐最省钱：[预算与流量计算器集](/tools/)
- 并列对比 2–4 家入围品牌：[C-Compare 品牌对照台](/compare/)
- 确认 AI 工具本身的使用条件：[45 款通用 AI 工具库](/ai/)

## 四、应用场景常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
sc_body = sc_body.replace("__FAQ_BLOCK__", faq_block(sc_faqs))
write_md("scenarios/index.md", {
    "title": "机场使用场景选购指南（学生/备用/办公/AI工具/流媒体/定制隔离）｜查机场",
    "description": "针对学生低预算、应急备用、办公多设备、ChatGPT/Gemini等AI工具、4K流媒体与独立IP六大场景给出可量化的机场核查维度与避坑边界。",
    "h1": "不同使用场景下的机场选购核查指南",
    "breadcrumbTitle": "应用场景",
    "schemaType": "Article",
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": sc_faqs,
}, sc_body)


# 10. /diagnostics/ (All 14 troubleshooting scenarios from V31.0 Section 25!)
dg_faqs = [
    {"q": "为什么节点突然全部超时，但把手机切到 5G 流量又能瞬间连上？", "a": "这通常证明机场服务端本身并未停运，故障出在您当前连接的本地 Wi-Fi 路由器 DNS 污染、宽带运营商局部阻断，或该路由器开启了冲突的透明代理插件。"},
    {"q": "系统时间只差了 2 分钟，为什么 VLESS 或 VMess 节点完全连不上？", "a": "现代安全传输协议（TLS/VMess/部分 VLESS 配置）依靠客户端与服务端时间戳防重放攻击，本地系统时间偏差超过 30–90 秒即会直接握手失败。请先开启系统自动同步时间。"},
    {"q": "使用 AI 短剧或 AI 视频生成工具任务失败，一定是机场节点的问题吗？", "a": "不一定。请结合 HTTP 状态码与平台控制台提示判断：额度耗尽（429）、输入分辨率/敏感词政策拦截、平台自身服务端拥堵（5xx）都可能导致任务失败，切勿全部归因于代理网络。"},
]

diag_14_cases = [
    ("01. 节点全部超时 (Timeout / -1ms)", "先校准本机系统时间（误差须 ≤ 30 秒），再核对套餐是否到期、流量是否耗尽或设备在线数超限，最后排查多代理冲突。", "系统时钟不同步 / 账号过期 / 多 VPN 共存冲突 / 局部宽带阻断", "校准系统自动时间 → 关闭其他加速器 → 切换 Wi-Fi/5G 对照测试 → 刷新订阅"),
    ("02. 订阅导入失败", "核对当前品牌套餐是否支持第三方通用订阅，以及目标客户端格式（Clash YAML vs Base64 URI）是否匹配。", "购买了仅自研客户端/限定套餐（如快狸仅限一次性） / 链接复制残缺", "核对 C-Check 兼容状态 → 重新复制完整 URL（去除多余空格） → 检查内核版本"),
    ("03. 订阅更新异常 (下载失败/旧节点不更新)", "订阅域名可能临时被当地 DNS 拦截或遭到缓存，可先确认能否在浏览器打开订阅域名，或核查机场最新公告发布页。", "订阅域名被局部屏蔽 / 本机系统代理死锁导致自身无法直连更新", "先关闭系统代理或改用直连尝试更新 → 核对官网控制台最新订阅地址 → 勿使用未知在线转换站"),
    ("04. 机场连接不上（节点可 Ping 通但无网络吞吐）", "检查代理模式是否误选为 Direct（直连）或本地端口被占用，以及客户端分流规则是否完整加载。", "端口被其他应用占用 / 规则模式误切换 / 本地防火墙拦截", "核对模式为 Rule 规则分流 → 更换本地监听端口（如 7890→7897） → 重启客户端"),
    ("05. 客户端无法启动或闪退", "确认下载的软件架构（x64 vs ARM64）与操作系统最低版本要求匹配，勿运行来源不明的修改版。", "架构选错（如 Intel Mac 装了 arm64）/ 缺失运行库（如 Windows WebView2）/ 配置文件 YAML 语法损坏", "核对官方 GitHub Releases 架构 → 备份并移除损坏的配置文件后重启"),
    ("06. 网络连接不稳定（时快时慢/频繁断流）", "切换至同地区其他节点或改用 TCP 类协议测试，排查是否为单节点过载或运营商晚高峰对 UDP 限速（QoS）。", "晚高峰出口拥塞 / Hysteria 2 等 UDP 协议遭局部限速 / 单落地节点波动", "查看 C-Trace 与测速截图中的节点差异 → 从 UDP 协议切至标准 TLS/SS 节点测试"),
    ("07. 系统代理异常（关闭软件后电脑彻底上不了网）", "客户端非正常强制退出时未能自动清理操作系统的 HTTP/SOCKS 代理注册表，手动关闭系统代理即可立即恢复。", "客户端崩溃或关机前未先关闭“系统代理”开关", "Windows 进入设置→网络和 Internet→代理→关闭“使用代理服务器”；macOS 在网络高级→代理取消勾选"),
    ("08. TUN 模式问题（开启虚拟网卡后断网/局域网不可达）", "确认已授予管理员权限并安装服务模式（Service Mode），同时排查是否与企业内网 VPN 或本地 DNS 回环冲突。", "未安装 Service Mode / 路由表与杀毒软件或企业 VPN 冲突", "立即关闭 TUN 退回系统代理恢复网路 → 排查路由冲突与网卡权限后再重新启用"),
    ("09. DNS 异常（网页打不开但 QQ/IP 直连正常）", "常见原因为代理 DNS 配置与本地网络冲突，或开启 Fake-IP 模式后缓存未刷新。", "本地 DNS 污染 / Fake-IP 切换后系统 DNS 缓存残留", "先记录原 DNS 配置 → 刷新本机 DNS 缓存（ipconfig /flushdns） → 核对客户端内置 DNS 设置"),
    ("10. 配置不兼容（新版字段报错）", "停止使用已归档的老版 Clash for Windows 或旧内核软件，更换至持续维护的 Mihomo / Xray / sing-box 客户端。", "旧软件无法识别 VLESS Reality、AnyTLS 或 Hysteria 2 参数", "前往 28 款客户端官方入口升级或切换至 Clash Verge Rev / v2rayN / FlClash"),
    ("11. 设备限制（提示超出最大在线设备数）", "区分“不限安装设备数”与“同时在线设备/IP 限制”，排查是否有多台设备、软路由和手机同时挂机，或订阅链接意外泄露。", "同时在线终端过多 / 家庭宽带双栈多 IP 并发 / 订阅意外外泄", "在服务商控制台重置订阅链接 → 断开闲置设备连接 → 升级更高并发档位"),
    ("12. 流量耗尽（节点全红无法连接）", "登录机场官方网站控制台查看当月剩余流量与重置日期；若耗尽过快，检查节点流量倍率及本机直连分流规则。", "使用了 2×/3× 高倍率节点 / 系统更新或网盘下载误走代理 / 到期未续", "核对官网流量重置日 → 检查客户端是否开启规则分流避免国内大流量走代理"),
    ("13. AI 应用连接异常（ChatGPT/Claude/Gemini 报 403/429/地区不支持）", "先查阅官方支持地区文档确认账号地区资格，再区分 HTTP 401/403/429/5xx 报错属性，优先切换至新/美节点并用纯净浏览器测试。", "节点地区受限（如香港节点对 Gemini 失败）/ 账号风控 / 浏览器指纹或 Cookie 冲突", "核对官方支持列表 → 固定使用合适地区节点并清理站内 Cookie → 勿频繁跨洲切节点"),
    ("14. AI 视频生成失败（短剧工具导出报错/排队卡死）", "绝大多数任务失败与机场无关，请先核查平台积分余额、输入素材尺寸/时长规范、版权/安全审核拦截及平台官方服务状态。", "积分额度不足 / 参考图尺寸违规 / 平台安全策略拦截 / 官方算力拥堵", "保存任务 ID 与报错截图 → 检查输入格式与额度 → 切勿在出错时盲目重复扣费提交"),
]

diag_cards = "\n\n".join(
    f"### {title}\n- **Answer-First 直接答案**：{ans}\n- **常见排查原因**：{cause}\n- **推荐可逆排查顺序**：{steps}"
    for title, ans, cause, steps in diag_14_cases
)

dg_body = """# 机场故障诊断与常见问题解决中心（14 类故障全覆盖）

> **Answer-First 核心结论：** 遇到连不上网、订阅导入报错、TUN 模式断网或 AI 平台拒绝访问时，请按照 **“先查系统时间与账号余额 → 再查分流模式与系统代理 → 最后查协议内核与线路地区”** 的顺序进行**安全可逆排查**。本页面及交互式规则诊断工具仅在本地提供排错路径，**绝不扫描您的设备，绝不收集您的私人订阅地址，亦不自动修改系统网络配置**。

## 一、交互式故障规则诊断助手 {#interactive-diagnostics}

<DiagnosticsTool />

## 二、全库 14 类典型故障 Answer-First 排错手册 {#all-14-diagnostics}

完整覆盖代理客户端、网络配置、账号限制、AI 应用与 AI 短剧生成过程中的 14 项高频异常：

__DIAG_14__

## 三、排错安全红线（绝对不要做的 4 件事） {#safety-redlines}
1. **不要随便运行网上的“一键重置网络/清理代理批处理脚本”**，除非您能逐行读懂其中的注册表与路由修改命令。
2. **不要将私人订阅地址截图或完整文本粘贴到公开群聊或在线转换工具中**。
3. **不要因为单次连接报错就卸载全部软件并重复购买新套餐**，先按上述 14 条核对自身环境与套餐状态。
4. **不要把 AI 平台的地区风控与付费额度限制全盘归咎于网络**。

## 四、故障诊断常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
dg_body = dg_body.replace("__DIAG_14__", diag_cards).replace("__FAQ_BLOCK__", faq_block(dg_faqs))
write_md("diagnostics/index.md", {
    "title": "机场故障诊断排查指南（节点超时/订阅失败/TUN断网/AI报错14类排错）｜查机场",
    "description": "提供规则式故障诊断助手与14类完整排错手册：涵盖节点超时、订阅失败、客户端闪退、系统代理异常、TUN断网、DNS、设备限制与AI连接失败。",
    "h1": "机场故障诊断与常见问题解决中心",
    "breadcrumbTitle": "故障诊断",
    "schemaType": "TechArticle",
    "wide": True,
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": dg_faqs,
}, dg_body)
