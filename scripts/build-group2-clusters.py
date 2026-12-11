#!/usr/bin/env python3
"""Upgrade Group 2 pages (/research/, /facts/, /evidence/, /timeline/, /lab/, /intel/) to 8.5k-14k+ chars."""

import json
import os

DATA = "data"
brands = json.load(open(f"{DATA}/brands.json", encoding="utf-8"))
facts = json.load(open(f"{DATA}/facts.json", encoding="utf-8"))
sources = json.load(open(f"{DATA}/sources.json", encoding="utf-8"))
evidence = json.load(open(f"{DATA}/evidence.json", encoding="utf-8"))
conflicts = json.load(open(f"{DATA}/data-conflicts.json", encoding="utf-8"))
changes = json.load(open(f"{DATA}/change-records.json", encoding="utf-8"))
snapshots = json.load(open(f"{DATA}/snapshots.json", encoding="utf-8"))
summary = json.load(open(f"{DATA}/site-summary.json", encoding="utf-8"))
plans = json.load(open(f"{DATA}/plans.json", encoding="utf-8"))
dedup = json.load(open(f"{DATA}/entity-dedup.json", encoding="utf-8"))
price_history = json.load(open(f"{DATA}/price-history.json", encoding="utf-8"))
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


# 1. /research/
res_faqs = [
    {"q": "查机场的数据研究板块和普通机场排行榜有什么本质区别？", "a": "普通排行榜往往只给结果不给依据；查机场的数据研究体系将原始资料来源、374 条实体事实、23 张带时间戳截图、5 项版本修订记录与 14 项已知冲突全部台账化公开，让用户先看到“怎么得来的结论”和“缺少什么证据”，再自行判断。"},
    {"q": "查机场全站共有多少份原始实体和事实记录？", "a": f"全库共导入 {summary['rawTotalEntities']} 份原始实体（{summary['brandsCount']} 家机场品牌、{summary['clientsCount']} 款代理客户端、{summary['aiToolsCount']} 款通用 AI 工具、{summary['resourcesCount']} 项免费资源、{summary['shortDramaToolsCount']} 款 AI 短剧工具），经 {summary['deduplicatedSharedEntities']} 项跨库复用去重后对应 {summary['uniqueTotalEntities']} 项独立实体；品牌层登记了 {summary['brandFactsCount']} 条事实记录。"},
    {"q": "为什么部分原始资料冲突不直接删除旧值，而是保留冲突记录？", "a": "删除旧值会掩盖不同时间点或不同资料来源间的差异，导致用户核对旧教程或老帖子时无法对账。保留冲突记录与版本变更记录可以同时呈现修订原因与当前采用口径。"},
    {"q": "数据覆盖率高是否代表那家机场更稳定或更安全？", "a": "绝不代表。事实覆盖率与证据份数仅反映本站目前获取了多少公开或用户提供的资料，绝不能作为品牌安全性、跑路风险或长期速度质量的评分。"},
    {"q": "普通读者应该按照什么顺序使用五大研究工作台？", "a": "推荐路径：先在 C-Archive 锁定候选品牌 → 用 C-Compare 并列对比价格与流量 → 在 C-Check 验证您的客户端兼容 → 在 C-Trace 与原始证据中心核查具体事实来源与测速异常 → 最后在 C-Intel 审查购买限制与风险点。"},
]

source_rows = "\n".join(
    f"| `{s['sourceId']}` | {s['title']} | `{s['version']}` | `{s['date']}` | {s['type']} | {s['scope']} |"
    for s in sources
)

dedup_rows = "\n".join(
    f"| `{d['shortDramaId']}` | {d['name']} | `{d['reusedPrimaryId']}` | {d['sourceLibrary']} | [{d['canonicalUrl']}]({d['canonicalUrl']}) | {d['rule']} |"
    for d in dedup
)

res_qa_sample = "\n\n".join(
    f"- **{q['question']}**：{q['answer']}（归属：[{q['canonicalUrl']}]({q['canonicalUrl']})）"
    for q in questions[:25]
)

res_body = """# 查机场数据研究与事实核查中心（C-Insight 全库方法与工作台）

> **Answer-First 核心结论：** **数据研究（/research/）** 是查机场整个 `Archive Intelligence` 体系的方法论中枢。本站拒绝把“未经标注出处的营销文案”当成客观事实，而是将来自 **11 组原始资料来源（9 份核心知识档案 + 2 批实测截图资料包）** 的全部数据拆解为可检索、可对照、可追溯的独立研究模块：**C-Trace 事实溯源**、**23 份原始测速证据**、**C-Timeline 版本时间轴**、**C-Compare 横向对照**、**Dark Network Observatory 数据实验室** 与 **C-Intel 风险情报**。

## 一、五大核心研究工作台与协同路径 {#workbenches}

| 研究模块 | 规范入口 | 核心数据对象 | 解决的核心用户问题 | 严格禁区 |
|---|---|---|---|---|
| **C-Trace 事实溯源台** | [进入工作台](/facts/) | 374 条品牌事实、来源属性、限制说明 | 这句话/这个价格到底出自哪里、是否核验过、有何适用限制？ | 禁止把“品牌宣传”写成“本站实测” |
| **原始测试证据中心** | [查看 23 张截图](/evidence/) | 2026-08-11 (16张) + 07-18 (2张) + 08-19 (5张) | 测速当时用了什么工具、跑了多少线程、有没有 0B 或高延迟节点？ | 禁止裁剪测试时间、抹去异常节点 |
| **C-Timeline 版本时间轴** | [查看变更记录](/timeline/) | 243 条价格快照、34 份品牌快照、5 项修订记录 | 某品牌资料最近改了什么、哪些价格只有单一快照？ | 禁止凭单时间点画出假涨跌趋势线 |
| **C-Compare 品牌对照** | [打开对照台](/compare/) | 2–4 家品牌的付款周期、单价、权益与限制 | 同价位两三家品牌逐项字段到底差在哪里？ | 禁止生成虚假综合评分或主观名次 |
| **DNO 数据实验室** | [进入实验室](/lab/) | 12 类研究图表架构与零基线静态数据表 | 如何用可读图表看清同周期价格差异与证据覆盖面？ | 禁止使用随机数或假在线率曲线 |
| **C-Intel 公开情报与风险** | [查看风险库](/intel/) | 14 项跨源冲突审计与七类消费风险模型 | 如何识破虚假测速、永久套餐误解与长期锁定风险？ | 禁止无一手可靠证据指控某品牌跑路 |

## 二、全站 11 组原始资料来源台账（Phase 00 完整登记） {#sources-ledger}

查机场公开每一项数据的源头文档与版本日期，确保所有页面指标均可在 `data/sources.json` 中找到出处：

| 来源 ID | 原始资料名称 | 版本 | 资料日期 | 类型 | 覆盖范围 |
|---|---|---|---|---|---|
__SOURCE_ROWS__

## 三、全库实体关系图谱（GEO 语义底座） {#entity-graph}

为了帮助搜索引擎与生成式搜索系统准确理解不同网络实体的真实边界，查机场在底层数据中严格分离了以下 10 类关系（禁止跨类别自动推断）：
1. **品牌 → 提供 → 套餐**（如光速云提供 7 档归档套餐；不同套餐价格与周期相互独立）。
2. **套餐 → 拥有 → 价格与流量口径**（严格区分支付周期与流量重置周期，如小明 Cloud 为 365 天总流量而非月重置）。
3. **品牌或套餐 → 关联 → 线路与协议**（Brand-level 总体记载与 Plan-level 专属权益分离，例如定制版独享原生 IP 不外推到入门档）。
4. **客户端 → 运行于 → 操作系统 / 采用 → 内核**（28 款软件分别建模其系统、内核 Mihomo/Xray/sing-box 与官方仓库地址）。
5. **套餐 × 客户端 → 兼容状态**（仅当资料明确说明时才标记支持；如快狸注明仅限一次性套餐）。
6. **事实 → 引用 → 证据与来源**（374 条事实各自绑定 `sourceType` 与 `verificationStatus`）。
7. **测试批次 → 记录 → 节点吞吐与异常**（记录 2026-08-11 / 07-18 / 08-19 各自的工具、并发与协议条件）。
8. **AI 工具 / 免费资源 / 短剧工具 → 跨库复用与产品模型边界**（17 项同实体复用主 ID，保持即梦 ≠ Seedance、Flow ≠ Veo、剪映 ≠ CapCut）。

## 四、十二大内容矩阵 V3.0 与全站规范 URL 映射架构 {#content-matrix}

查机场依据《通用全站内容矩阵生产系统 V3.0》，把全库 195 份实体与 2,748 组候选关键词归并入十二大核心内容体系（三大协同板块：**知识流量、品牌研究、商业决策**），严禁按候选词机械生成上千个薄内容页面：

| 矩阵序号 | 内容体系 | 对应核心规范路由 | 实体数据底座 | 核心搜索意图 |
|---:|---|---|---|---|
| 01 | 机场推荐与排行榜 | [推荐](/recommend/) · [口径](/recommend/ranking/) | 34 品牌固定顺位与口径 | 机场推荐、梯子推荐、排行榜 |
| 02 | 品牌档案与深度评测 | [档案](/archive/) · [评测](/reviews/) · `/brands/{slug}/` | 34 品牌、374 事实、204 问答 | 品牌评测、官网入口、套餐核查 |
| 03 | 套餐价格与消费研究 | [价格库](/prices/) · [年付](/prices/yearly/) · [一次性](/prices/one-time/) | 231 价表行 + 243 结构化条目 | 套餐价格、年付实付、单 GB 成本 |
| 04 | 客户端知识与教程 | [客户端](/clients/) · [教程](/guides/) · [核查](/check/) | 28 款代理客户端 + 84 问答 | Clash/Shadowrocket 安装与订阅 |
| 05 | 网络技术与性能百科 | [百科](/network/) · [专线](/network/iepl-iplc/) · [实验室](/lab/) | 线路/协议/内核/IP 实体 | IEPL/IPLC 区别、VLESS、TUN 模式 |
| 06 | AI 与流媒体应用条件 | [场景](/scenarios/) · [证据](/evidence/) | 23 份测速与解锁截图 | ChatGPT/Netflix/Disney+ 条件 |
| 07 | 故障诊断与解决方案 | [诊断](/diagnostics/) | 4 类交互式排错规则树 | 节点超时、订阅失败、TUN 断网 |
| 08 | 风险情报与消费避坑 | [情报](/intel/) | 14 项冲突审计 + 7 类风险模型 | 假测速识别、永久套餐、跑路预警边界 |
| 09 | 消费决策与横向研究 | [对比](/compare/) · [工具](/tools/) | 2–4 品牌对比 + 3 类计算器 | 品牌对比、预算与可用月数估算 |
| 10 | 通用 AI 工具与知识 | [AI 工具库](/ai/) | 45 款工具 + 135 问答 | AI 工具入口、地区限制与 API 费用 |
| 11 | 免费资源与实用工具 | [免费资源](/resources/) | 48 项合法资源 + 144 问答 | 开源软件、免费测速、SEO 与素材许可 |
| 12 | AI 短剧与 AI 漫剧制作 | [短剧工坊](/ai/short-drama/) · [成本](/ai/short-drama/cost/) | 40 款工具 + 140 问答 + 9 步流 | 短剧流程、角色一致性、成本与版权 |

### 跨库实体复用去重台账（`entity-dedup.json` 共 17 项）

| 短剧库 ID | 工具名称 | 复用主库实体 ID | 主实体所在库 | 规范 URL | 去重规则 |
|---|---|---|---|---|---|
__DEDUP_ROWS__

## 五、全站三维状态治理规范（避免混淆“资料存在”与“官方认证”） {#state-governance}

在查机场任意页面阅读数据时，请务必区分以下三个相互独立的标签维度：
- **来源维度 (`sourceType`)**：`measured`（有原始测试图） / `vendor_reported`（品牌资料） / `user_supplied`（用户文字或资料包提供） / `historical`（历史归档） / `editorial`（编辑分析）。
- **核验维度 (`verificationStatus`)**：`pending`（已完整导入待独立在线复核） / `conflict`（多文档存在不一致，已建冲突条） / `historical`（2026-08-09 旧档案） / `unknown`。
- **审核维度 (`reviewStatus`)**：目前 23 张实测截图均处于 `review-required`，说明它们虽已完成底层核对和局限标注并用于本地开发预览，但在正式公开生产上线前仍需人工逐批转正为 `approved`。

## 六、跨库代表性 AEO 事实问答示例（全库共 707 条） {{#aeo-sample}}

__RES_QA_SAMPLE__

## 七、数据研究体系常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
res_body = res_body.replace("__SOURCE_ROWS__", source_rows).replace("__DEDUP_ROWS__", dedup_rows).replace("__RES_QA_SAMPLE__", res_qa_sample).replace("__FAQ_BLOCK__", faq_block(res_faqs))
write_md("research/index.md", {
    "title": "数据研究总览（C-Trace/C-Timeline/C-Compare/C-Intel方法论）｜查机场",
    "description": "查机场数据研究总门户：公开11组原始资料来源台账、195份实体关系图谱、三维状态治理模型与五大研究工作台直达入口。",
    "h1": "查机场数据研究与事实核查中心",
    "breadcrumbTitle": "数据研究",
    "schemaType": "CollectionPage",
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": res_faqs,
}, res_body)


# 2. /facts/
facts_faqs = [
    {"q": "C-Trace 中的“待核实 (pending)”是什么意思？是不是代表资料是假的？", "a": "不是假资料，而是指该条目来源于原始品牌档案或用户提供材料，尚未由查机场团队在当下时间点完成独立在线官网结算验证与连续网络测试，因此按严谨研究规则标记为 pending。"},
    {"q": "如何引用查机场上的某条品牌数据？", "a": "在上方 C-Trace 工作台中任意一条事实卡片右侧点击“复制事实引用”，即可生成包含实体名、维度、资料值、来源类型、记录时间、局限条件与本站规范 URL 的标准引用文本。"},
    {"q": "为什么光速云定制套餐的独享原生 IP 没有出现在其他品牌的普通月付事实里？", "a": "查机场严格禁止把高价旗舰/定制档权益错误泛化到入门套餐。每条事实的适用范围均需对应到具体套餐或标明仅属于品牌资料总体描述。"},
    {"q": "遇到资料缺失或空字段时，C-Trace 会用同类平均值填充吗？", "a": "绝不填充。例如浪网入门档（¥30）和灵动云至尊定制（¥620）原表缺少流量数值，程序在入库与展示时严格保持 null/未知，绝不用平均值或随机估算掩盖缺失。"},
    {"q": "统计到的 374 条事实字段能否当成机场好坏的排行榜？", "a": "不能。374 条是 34 家品牌各 11 项标准档案字段的总数分母，事实覆盖率只表示档案资料整理得有多完整，不代表品牌稳定性、安全性或速度评分。"},
]

# Build static HTML summary table of key facts across all 34 brands (plans, network, client, limits)
fact_static_rows = []
for b in brands:
    b_f = {f["attribute"]: f["value"] for f in facts if f["entityId"] == b["slug"]}
    p_val = b_f.get("品牌 → 提供 → 套餐", "—")[:55]
    n_val = b_f.get("品牌 → 线路 / 协议 / 地区", "—")[:55]
    c_val = b_f.get("品牌或套餐 → 客户端 / 订阅条件", "—")[:45]
    l_val = b_f.get("事实 → 限制条件", "—")[:55]
    fact_static_rows.append(f"| [{b['name']}]({b['canonicalUrl']}) | {p_val} | {n_val} | {c_val} | {l_val} | `{b['verificationStatus']}` |")

fact_perf_rows = []
for b in brands:
    b_f = {f["attribute"]: f["value"] for f in facts if f["entityId"] == b["slug"]}
    pf = b_f.get("品牌 → 性能记录", "未提供")[:65]
    av = b_f.get("品牌或套餐 → AI / 流媒体资料", "未提供")[:65]
    of = b_f.get("品牌 → 优惠码 / 邀请码", "未提供")[:55]
    fact_perf_rows.append(f"| [{b['name']}]({b['canonicalUrl']}) | {pf} | {av} | {of} |")

facts_body = """# C-Trace 品牌事实溯源与来源核验工作台

> **C-Trace 核心使命：** 作为查机场第一核心差异化工程，**C-Trace（/facts/）** 将全站 **34 家机场品牌 × 11 项核心字段 = 374 条事实** 全面原子化。每一条信息均绑定稳定 `factId`、来源类别 (`sourceType`)、资料日期 (`sourceDate`)、核验状态 (`verificationStatus`) 与适用限制 (`limitations`)。**数据覆盖统计仅表示资料完整程度，绝不构成品牌稳定性、安全性或推荐度评分。**

## 一、交互式事实溯源检索与一键标准引用复制 {#interactive-trace}

支持按 34 家品牌、8 大事实维度与核验状态筛选，点击任意卡片右侧按钮即可复制标准研究引用格式：

<FactTraceWorkbench />

## 二、374 条品牌核心事实静态索引矩阵（全 34 家，无脚本可读） {#static-facts-matrix}

为保障搜索引擎与阅读器在无 JavaScript 环境下也能提取全部品牌的核心事实边界，下表汇总了 34 家品牌在 **套餐口径、线路协议、客户端条件与限制边界** 四大高频检索维度上的核心记录（完整 11 项事实明细见对应品牌规范页）：

| 品牌档案 | 套餐核心事实 (`-plans`) | 线路与协议记录 (`-network`) | 客户端与订阅 (`-client`) | 关键限制与待核 (`-limits`) | 状态 |
|---|---|---|---|---|---|
__FACT_ROWS__

### 34 家品牌性能记录、AI/流媒体资料与优惠出处核对矩阵

| 品牌档案 | 性能历史记录 (`-performance`) | AI 与流媒体资料 (`-availability`) | 优惠与基础资料 (`-offer`) |
|---|---|---|---|
__FACT_PERF_ROWS__

## 三、标准事实引用规范与适用边界 {#citation-format}

当您在技术讨论、消费复核或内容研究中使用查机场数据时，建议保留完整上下文，避免断章取义（推荐一键复制输出格式）：
`实体名称｜事实名称｜具体数据｜资料来源(sourceType)｜记录时间｜适用条件与限制｜https://jichangc.homes/brands/{slug}/`

### 四类常见事实误读警示
1. **把“历史文字测速”当成“查机场独立实测”**：例如光速云档案中保留的 `2026-10-19` 非晚高峰文字记录（香港 22ms / 529Mbps），没有原始截图与测试工具细节，在 C-Trace 中明确标为 `user_supplied / 历史文字记录`，不可升级为独立实测。
2. **把“已查阅原始文件”曲解为“官网当前 100% 可用”**：原始母档案整理日期（`2026-12-09`）是资料编纂日期，不代表当天已登录所有 34 家机场后台测试下单。
3. **把“品牌总体支持”套用到“全部套餐”**：查看 `-plans` 与 `-limits` 时，须核对是否存在“仅一次性套餐支持第三方订阅”（快狸）或“仅特定高配档包含 IPLC/独享 IP”（光速云）等限制。
4. **混淆“测试结果未知”与“明确不支持”**：若 `-client` 或 `-availability` 标为 `未知 / 未提供`，表示缺少核实依据，不代表该服务必然不可用。

## 四、事实溯源常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
fact_perf_table = "\n".join(fact_perf_rows)
facts_body = facts_body.replace("__FACT_ROWS__", "\n".join(fact_static_rows)).replace("__FACT_PERF_ROWS__", fact_perf_table).replace("__FAQ_BLOCK__", faq_block(facts_faqs))
write_md("facts/index.md", {
    "title": "C-Trace 品牌事实溯源工作台（374条事实记录与出处引用）｜查机场",
    "description": "查机场核心差异化工作台 C-Trace：支持检索34家品牌共374条原子事实、查看来源属性与待核验状态、复制标准研究引用并静态读取全库事实矩阵。",
    "h1": "C-Trace 品牌事实溯源与来源核验工作台",
    "breadcrumbTitle": "事实溯源",
    "schemaType": "Dataset",
    "wide": True,
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": facts_faqs,
}, facts_body)


# 3. /evidence/
ev_faqs = [
    {"q": "查机场证据中心一共收录了多少张原始测试截图，分哪几个批次？", "a": "共 23 张只读保留原始截图，分为三个批次：2026-08-11 批次（16 家机场 Shadowsocks/VLESS 节点测速 PNG）、2026-07-18 批次（无忧链接 2 张 VLESS 速度与流媒体解锁 JPG）以及 2026-08-19 批次（光速云 5 张三网 SS 与 70 节点 VLESS 解锁测速 JPG）。"},
    {"q": "为什么光速云有 6 张测试图，而且节点数分别是 54、62 和 70 个？", "a": "因为它们来自不同日期与不同测试订阅配置：08-11 截图测了 54 个 SS 节点（未含欧洲小众节点）；08-19 前 3 张在电信/移动/联通 2Gbps 下测了 62 个 SS 节点并附带 AI/流媒体解锁；08-19 后 2 张则在珠海联通 9Gbps 下测了另一套 70 节点 VLESS/AnyTLS 订阅。本站按批次独立列示不混合平均。"},
    {"q": "为什么截图中能看到 0B 速度或者红色失败格，没有删掉？", "a": "根据《测速实测资料说明》铁律，图片中的 0B 节点、KB 级极慢节点、高延迟异常与解锁失败属于真实原始测试的一部分，严禁为了美化结论而裁切或删改。"},
    {"q": "可信云测速截图的 review-required 备注具体指什么？", "a": "可信云 2026-08-11 PNG 图片底部完整显示了测试时间 15:32:35，但未清晰展示完整日历年月日，因此 manifest 标记为 date-inferred-from-batch-time-visible-in-image，需在正式生产发布前对照原始记录复核日期。"},
    {"q": "有测速截图就证明那家机场能解锁 ChatGPT 或长期晚高峰稳定吗？", "a": "不能。2026-08-11 的 16 张测速 PNG 仅测试了节点延迟与下载吞吐，完全未测试 AI 或流媒体解锁；即使包含解锁列的 08-19 与 07-18 截图，也仅代表测试当刻节点状态，不能推导出永久解锁或长期稳定性。"},
]

ev_table_rows = "\n".join(
    f"| `{e['evidenceId']}` | [{e['brandName']}](/brands/{e['brandId']}/) | `{e['displayDate']}` | {e['protocolDisplayed']} | {e['toolFamily']} | `{e['reviewStatus']}` | {e['caption']} |"
    for e in evidence
)

ev_body = """# 原始节点测速与平台解锁截图证据中心（23 份）

> **Answer-First 证据治理铁律：** 本中心集中归档 **23 张只读保留的原始测试截图**（`dataStatus: measured`、`sourceType: user_supplied`、`reviewStatus: review-required`）。所有图片均完整保留原始测试时间、测试端环境及图内的 `0B` 失败节点、高延迟节点与解锁失败格。**任何单日截图仅能证明该时刻测试环境下曾出现过对应结果，绝不构成长期稳定性保证、全平台解锁承诺或严格跨品牌排行榜。**

## 一、三批次原始图集交互浏览器 {#interactive-gallery}

<EvidenceGallery />

## 二、23 份原始证据完整元数据清单（静态可读） {#evidence-manifest-table}

| 证据 ID | 所属品牌 | 批次日期 | 显示协议 | 测试端与后端条件 | 审核状态 | 图注与局限核心记录 |
|---|---|---|---|---|---|---|
__EV_ROWS__

## 三、三批次实测资料技术解构与对比边界 {#batch-breakdown}

### 3.1 2026-08-11 批次（16 家机场 PNG，1122 × 1402 px）
- **14 家统一测试环境**：SOGO云、U1S1、二猫云、飞猫云、光年梯、光速云、极连云、可信云（日期需复核）、灵猫网络、全球云、速界、唯兔云、星岛梦、一翻云均采用 `MAI-TEST-BOT 2.0.0-dev`、`珠海联通 5Gbps` 后端、`32 线程`、协议 `Shadowsocks`、Ping 5 次。
- **2 家独立工具环境**：快狸 (`19:52:22`) 与宇宙云 (`21:04:24`) 采用 `主端 4.3.3 (696) / 喵速 4.7.0 (A11-32)`、`珠海联通 9Gbps`、协议 `VLESS`。
- **不能由该批图片证明的 7 件事**：① 不能证明长期晚高峰稳定；② 不能排成全站速度名次；③ 不能证明 ChatGPT/Claude/Netflix 解锁；④ 不能证明物理线路属于 IEPL/IPLC 或原生/住宅 IP；⑤ 不能证明无跑路或限速风险；⑥ 不能将品牌宣传升级为实测；⑦ 快狸/宇宙云与其余 14 家测试界面与协议不同不可混排。

### 3.2 2026-08-19 批次（光速云 5 张 JPG，分两套订阅配置）
- **62 节点三网 Shadowsocks 测速解锁（3 张）**：分别在长沙电信 (`SC-2.3.1 2Gbps 6线程`)、广西移动与河北联通下测试了 `香港专线01–20`、`日本01–10`、`新加坡01–10`、`台湾01–05`、`美国01–10`、`马来西亚01–02` 及英/法/德/土/泰共 62 节点。观察到新加坡与美国节点多同时标注 OpenAI 与 Gemini 解锁，而香港节点在 OpenAI 列多呈 `仅APP(HK)` 且 Gemini 失败，德国01在移动/电信下出现低速异常。
- **70 节点 VLESS / AnyTLS 测速与跨平台解锁（2 张）**：在珠海联通 9Gbps 单线程下测试了包含电信专线标识的 70 节点，呈现较高单线程峰值（香港约 375–424MB/s），但 `美国02` 当次跌至 `1.60KB/s`，且与 62 节点 SS 订阅明显属于不同节点池，因此单独留存对照。

### 3.3 2026-07-18 批次（无忧链接 2 张额外 JPG）
- `无忧链接.jpg`（`21:40:48 CST`）与 `无忧链接2.jpg`（`21:47:23 CST`）为 2026 年 7 月珠海联通 9Gbps 32 线程 50 节点 VLESS 测试，包含御三家（YouTube / Netflix / Disney+）解锁状态。由于这两张文件位于资料包根目录而未写入 08-11 的 `speedtest-manifest.json`，查机场将其独立标注批次日期为 `2026-07-18`，不与 08-11 批次混同。

## 四、16 家实测机场单日快照读图观察指引（含异常与对比限制） {#brand-observations}

为了避免读者面对 23 张长图无从下手，查机场依据原始图片与 `README_16个机场测速实测资料_最新版.txt` 整理以下逐品牌读图边界（仅供了解图片内容，不构成排行或长期结论）：

- **光速云（6 张，跨 08-11 与 08-19）**：08-11 测 54 个 SS 节点（`香港|02` 为 `0B`，多数香港节点 `14–33ms / 54–75MB/s`）；08-19 三网 62 节点 SS 图显示新加坡与美国对 OpenAI/Gemini 支持较广泛，香港多呈 `仅APP(HK)`；同日 70 节点 VLESS 图测于 9Gbps 单线程，单线程峰值达 `424MB/s` 但 `美国02` 跌至 `1.60KB/s`。
- **无忧链接（2 张，2026-07-18 独立批次）**：测于珠海联通 9Gbps 32 线程，共 50 个 VLESS 节点并包含 YouTube/Netflix/Disney+ 三流媒体解锁结果，注意与 08-11 批次时间差近一个月。
- **快狸与宇宙云（08-11 · VLESS 9Gbps 后端）**：均使用 `主端 4.3.3 / 喵速 4.7.0`，测试时间分别为 `19:52:22` 与 `21:04:24`，与其他 14 家 5Gbps Shadowsocks 工具界面不同。
- **其余 12 家 08-11 MAI-TEST-BOT SS 5Gbps 测试（SOGO云 / U1S1 / 二猫云 / 飞猫云 / 光年梯 / 极连云 / 可信云 / 灵猫网络 / 全球云 / 速界 / 唯兔云 / 星岛梦 / 一翻云）**：测试时间分布从深夜 `00:21` 到晚间 `22:46`，各图内同时存在高吞吐节点、个别低速/0B 节点与 `FullCone/RestrictedCone/Unknown` 不同 UDP 状态。阅读时必须结合 [对应品牌规范页](/archive/) 的套餐价格与客户端限制一并判断。

## 五、正式上线前从 `review-required` 转为 `approved` 的必核清单 {#approval-checklist}
1. 补充明确测试执行责任主体、测试本地接入带宽规格、失败重试与节点过滤规则；
2. 人工对照原始文件核对 `可信云-节点测速实测.png` 的完整日历日期；
3. 核对 16+2+1 家涉及截图品牌的当前官网在售状态与推广入口归属。

## 六、实测证据常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
ev_body = ev_body.replace("__EV_ROWS__", ev_table_rows).replace("__FAQ_BLOCK__", faq_block(ev_faqs))
write_md("evidence/index.md", {
    "title": "23张原始节点测速与平台解锁截图证据中心｜查机场 ChaJichang",
    "description": "集中归档 2026-08-11 16家测速 PNG、2026-07-18 无忧链接 JPG 与 2026-08-19 光速云三网/VLESS 解锁测速图，附完整时间戳、协议、工具与局限声明。",
    "h1": "原始节点测速与平台解锁截图证据中心（23 份）",
    "breadcrumbTitle": "原始证据",
    "schemaType": "CollectionPage",
    "wide": True,
    "datePublished": "2026-08-11",
    "dateModified": "2026-12-11",
    "faqItems": ev_faqs,
}, ev_body)


# 4. /timeline/
tl_faqs = [
    {"q": "为什么查机场大多数套餐在时间轴上只显示“单时间点记录”，没有价格涨跌折线图？", "a": "依据数据治理铁律，必须至少拥有两个可信且可比的时间点快照，才允许计算价格涨跌方向。对于当前仅收集到 2026-12-09 单一时间点的套餐，坚决不伪造历史价格走势线。"},
    {"q": "目前有哪些品牌在档案核对中确实发生了可追溯的前后变更？", "a": "共登记 5 项经核对的变更记录：微风网络（详细价表覆盖旧摘要）、隐形人（24元144GB覆盖旧100GB）、灵猫网络（详细25元150GB覆盖旧19元）、光速云（专项4档摘要与V2.2 7档目录交叉核对）及客户端 FlClash（官方 GitHub 仓库迁移至 concord-net/FlClash）。"},
    {"q": "历史档案中的 4 家品牌以后还会更新回现行价格榜吗？", "a": "只有在重新取得可信的当期官网价格表与运营状态核验后，才会建立新版本快照并与 2026-08-09 旧快照形成可比变化；未核验前始终维持 historical 隔离状态。"},
    {"q": "资料字段减少或某次访问异常能自动判定为套餐停售或品牌停运吗？", "a": "不能。缺少字段只代表当次资料未采集到，单次访问失败可能源于域名迁移或网络阻断，均不能自动推断品牌停运。"},
]

chg_rows = "\n".join(
    f"| `{c['changeId']}` | {c['brandName']} | {c['attribute']} | {c['previousValue']} | {c['newValue']} | `{c['observedAt']}` | {c['changeReason']} |"
    for c in changes
)
snap_rows = "\n".join(
    f"| `{s['snapshotId']}` | {s['brandName']} | `{s['version']}` | `{s['observedAt']}` | {s['planCount']} 档 | {'/'.join(s['routes']) or '未知'} | {'/'.join(s['protocols']) or '未知'} | {s['thirdPartySubStatus']} | `{s['status']}` |"
    for s in snapshots
)

hist_plan_rows = "\n".join(
    f"| [{p['brandName']}](/brands/{p['brandId']}/) | {p['name']} | {p['billingCycleRaw']} | {p['priceRaw']} | {p['trafficRaw'] or 'null (缺失)'} | {p['trafficCycleRaw'] or '未知'} | `{p['observedAt']}` |"
    for p in plans if p["isHistorical"]
)

tl_body = """# C-Timeline 资料版本时间轴与版本差异比较

> **Answer-First 核心结论：** **C-Timeline（/timeline/）** 是查机场第二核心差异化工程，专门管理品牌档案快照、价格变更记录与客户端仓库迁移。与市面上“每次构建把所有文章更新时间刷新成今天”的做法相反，本站只保留**真实观察到的资料版本与双来源修正记录**；**只有单个时间点记录的套餐绝不生成虚假涨跌趋势线**。

## 一、交互式版本时间轴与双品牌快照比较工作台 {#interactive-timeline}

下方支持查阅已核对的 5 项修订变更、检索全部 243 条套餐快照的观测时间状态，并支持任选两份品牌快照逐字段比对差异：

<TimelineDiffWorkbench />

## 二、已核对的多来源真实修订记录（5 项） {#verified-changes}

| 变更 ID | 涉及实体 | 变更属性 | 修订前旧口径 | 修订后当前口径 | 观测日期 | 修订原因 |
|---|---|---|---|---|---|---|
__CHG_ROWS__

## 三、全库 34 家品牌快照总台账 (`snapshots.json`) {#all-snapshots}

| 快照 ID | 品牌名称 | 归档版本 | 观测日期 | 套餐数 | 线路资料 | 协议资料 | 第三方订阅 | 核验状态 |
|---|---|---|---|---:|---|---|---|---|
__SNAP_ROWS__

## 四、2026-08-09 历史品牌全量价格快照归档（4 家共 83 条历史记录） {#historical-snapshots}

以下完整列出宇宙云、灵动云、浪网、边缘节点在 `2026-08-09` 归档中的价格与周期快照（其中缺失流量数值处严格保留 `null`，严禁纳入现行比价）：

| 品牌 | 历史套餐名称 | 计费周期 | 历史标价 | 历史流量 | 重置周期 | 归档日期 |
|---|---|---|---|---|---|---|
__HIST_PLAN_ROWS__

## 五、版本演进与缺失治理四项原则 {#diff-rules}

1. **名称相同但权益改变时，绝不强行连成单一价格趋势**：如果服务商将“基础版”的月度流量从 100GB 改为了 150GB 同时价格微调，属于产品规格迭代，需记录版本迭代备注而非简单计算百分比涨跌。
2. **保留被替代的旧摘要用于老用户溯源**：例如微风网络、隐形人与灵猫网络在旧版摘要与新版详细价表存在出入时，新页面以详细价表为主，同时在冲突记录与时间轴里保留旧值供比对。
3. **单一缺失字段不代表“服务取消”**：若 V2.2 某行缺失流量（如浪网入门 ¥30）或未列某客户端，只记录 `unknown / null`，不推断为已下线。
4. **严格分离常规价、限时活动价与首次优惠价**：节假日限量档（如唯兔云 14.9 元/79.90 元）与历史八折券（边缘节点 TH888）均注明时效属性，不冒充长期常规定价。

## 六、时间轴与版本比较常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
tl_body = tl_body.replace("__CHG_ROWS__", chg_rows).replace("__SNAP_ROWS__", snap_rows).replace("__HIST_PLAN_ROWS__", hist_plan_rows).replace("__FAQ_BLOCK__", faq_block(tl_faqs))
write_md("timeline/index.md", {
    "title": "C-Timeline 资料版本时间轴与双快照差异比较｜查机场 ChaJichang",
    "description": "追踪查机场 34 家品牌快照版本、5项核对修订变更记录（微风网络、隐形人、灵猫网络、光速云、FlClash）与243条套餐单点/历史时间属性。",
    "h1": "C-Timeline 资料版本时间轴与版本差异比较",
    "breadcrumbTitle": "资料时间轴",
    "schemaType": "Dataset",
    "wide": True,
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": tl_faqs,
}, tl_body)


# 5. /lab/
lab_faqs = [
    {"q": "Dark Network Observatory 实验室图表里的数据来自哪里？会用模拟数字吗？", "a": "所有公开发布的图表全部直接绑定 data/*.json 结构化真实数据，严格标注来源属性、测试日期与适用限制。绝不使用随机跳动数字、模拟 7 天在线率曲线或未经测量的测试图。"},
    {"q": "《机场品牌图表样式 V2.0》列了 12 类图表，为什么实验室目前重点渲染 4 类代表图表？", "a": "规范明确指出 12 类图表是“按证据与内容价值选择的可扩展资源池”，不是无证据强凑 12 张图的 KPI。对于未获取连续测速序列、未做实测的品牌，本站绝不凭空画虚假折线图。"},
    {"q": "DNO-09 光速云 2026-10-19 性能图为什么标注“非本站实测”？", "a": "因为该组数据（香港 22ms/529Mbps 等）属于用户提供的非晚高峰历史文字记录，缺少原始截图与完整测试环境，只能作为 user_supplied 历史资料可视化，并在图框与表格同时注明局限。"},
    {"q": "所有图表在没有 JavaScript 或屏幕阅读器下也能读取吗？", "a": "可以。核心图表旁均同步输出静态 HTML 数据表、清晰坐标单位、零基线比例尺说明及非颜色依赖的文字状态标识。"},
]

lab_cov_rows = "\n".join(
    f"| [{b['name']}]({b['canonicalUrl']}) | `{b['dataStatus']}` | `{b['verificationStatus']}` | {b['planCount']} 档 ({b['rawPriceTableRows']} 表行) | {sum(1 for e in evidence if e['brandId']==b['brandId'])} 份截图 | {b['factCount']} 条 |"
    for b in brands
)

dno05_rows = "\n".join(
    f"| [{p['brandName']}](/brands/{p['brandId']}/) | {p['name']} | ¥{p['priceCny']} | {p['trafficRaw']} | ¥{p['nominalPerGbCny']}/GB |"
    for p in plans if (not p["isHistorical"] and p["billingCycle"] == "monthly" and p.get("priceCny") and p.get("trafficGb"))
)

lab_body = """# Dark Network Observatory：网络数据可视化研究实验室

> **Answer-First 核心结论：** **数据实验室（/lab/）** 严格执行《通用机场品牌视觉图表与网络数据可视化建设规范 V2.0》，采用深海军蓝专业网络观测视觉（`#101827` / `#172235` / `#1E2B40`），确保**每一份图表均有真实数据或明确原理标识支撑**，并附相邻静态 HTML 表格、零基线比例尺与 `查机场 ChaJichang · jichangc.homes` 整理制图水印。**专业观测视觉绝不用于暗示未经执行的实时监控或官方认证。**

## 一、DNO-12：全库 34 家品牌事实与证据覆盖统计（非质量评分） {#dno-coverage}

下表与图框统计了当前 34 家品牌档案中具备原始测速截图、归档于历史状态及存在冲突项的分布规模（分母为 34 家品牌 / 374 条事实字段）：

<NetworkCharts chart="evidence-coverage" />

### 静态 HTML 覆盖明细表（DNO-12 全 34 家分母拆解）

| 品牌档案 | 来源类别 (`dataStatus`) | 核验状态 | 套餐与原始表行数 | 原始截图证据数 | 原子事实数 |
|---|---|---|---:|---:|---:|
__LAB_COV_ROWS__

## 二、DNO-05：同周期月付入门价格与名义流量对照（零基线条形图） {#dno-pricing}

严格排除 4 家 2026-08-09 历史归档与仅有年付折算摘要的品牌，仅对比 12 家明确月付入门档的实付门槛与名义单 GB 成本：

<NetworkCharts chart="pricing-monthly" />

### 静态 HTML 数据表（DNO-05 非历史月付套餐完整名义单价清单）

| 品牌档案 | 套餐名 | 实付月费 | 月度名义流量 | 名义每 GB 成本 |
|---|---|---:|---|---:|
__DNO05_ROWS__

## 三、DNO-09：光速云 2026-10-19 非晚高峰历史文字记录可视化 {#dno-gsy-perf}

本图仅是对用户提供的 2026-10-19 文字记录（香港/新加坡/日本/台湾/美国）的整理重绘，非查机场独立实测：

<NetworkCharts chart="guangsuyun-perf" />

### DNO-09 与 08-11 / 08-19 实测截图批次的对照解读边界

- **测试工具与单位不可混用**：2026-10-19 记录直接给出延迟 `ms` 与 `Mbps`（如香港 22ms、529Mbps，新加坡 46ms、387Mbps），但未注明并发线程数与本地接入运营商；而 08-11 截图单位为 `MB/s`（32 线程 5Gbps 后端）、08-19 截图单位为 `MB/s`（6 线程 2Gbps 三网与单线程 9Gbps VLESS）。
- **换算提示**：按十进制 `1 MB/s = 8 Mbps` 参考换算，`529 Mbps ≈ 66.1 MB/s`，与 08-11 截图中多数香港节点 `54–75 MB/s` 处于同一量级区间，但因日期、后端与测试环境不同，禁止将两组数据合成为平均值。
- **短板地域提示**：在 2026-10-19 文字记录中，美国节点仅记录 `143ms / 18Mbps`；而在 08-19 VLESS 截图中 `美国02` 跌至 `1.60KB/s`、三网 SS 截图中 `德国01` 仅 `4.32–43.08KB/s`。可见跨洋及边缘地区节点波动显著高于港新节点。

## 四、DNO-03：跨境代理网络连接通用技术原理示意（非物理拓扑） {#dno-path}

<NetworkCharts chart="network-path" />

## 五、12 类专业网络图表资源池适用边界指南（图表样式 V2.0 治理） {#12-chart-types}

为防止可视化滥用，查机场对资源池中的 12 类图表设立了严格的“有证据才绘制”准入门槛：

| 序号 | 图表类别 | 数据准入前提 | 本站当前落地状态 |
|---:|---|---|---|
| 01 | 网络性能测试报告 | 须具备带时间戳、工具与环境条件的实测截图或原始日志 | 已归档 23 份原始截图于 [证据中心](/evidence/)，按批次独立展示 |
| 02 | AI 与流媒体可用性矩阵 | 须记录具体应用、节点、检测方式与日期；区分网页可达与 APP 解锁 | 光速云 08-19 5图与无忧链接 07-18 2图保留原始矩阵截图 |
| 03 | 线路与拓扑研究 | 明确区分通用原理示意 vs 品牌宣传 vs 物理路径证据 | 已在上方与 [网络百科](/network/) 渲染通用原理示意（标明 `illustration`） |
| 04 | 品牌技术参数概览 | 须区分品牌总体资料与单套餐限制 | 已内置于全 34 家 [品牌档案](/archive/) 的 `BrandDossierPanel` |
| 05 | 套餐价格对比 | 仅同周期可比且须采用零基线比例尺 | 已在上方渲染 DNO-05 月付入门对比图 |
| 06 | 流量与消费成本分析 | 按实付总额与明确周期流量计算，缺失参数拒绝输出 | 已于 [预算与流量工具集](/tools/) 交互实现 |
| 07 | 客户端兼容性矩阵 | 依据平台/内核/订阅规则，未知不标不支持 | 已于 [C-Check](/check/) 与 [兼容性矩阵](/compatibility/) 落地 |
| 08 | 全球节点地区分布 | 须有明确地区清单；无坐标时不伪造连接轨迹 | 于各品牌规范页及光速云专章以地区清单严谨呈现 |
| 09 | 历史性能报告 | 单次文字记录只写单次报告，不画虚假 7/30 日趋势 | 已在上方渲染光速云 DNO-09（标明非本站实测） |
| 10 | 历史价格报告 | 至少 2 个真实可比时间点才画变动 | 已于 [C-Timeline](/timeline/) 展示真实 5 项修订与单点快照 |
| 11 | 服务权益对照 | 并列展示已知权益与未知条款 | 已于 [C-Compare](/compare/) 实现并列与仅显示差异 |
| 12 | 事实证据完整度报告 | 必须注明分母且严禁伪装为质量评分 | 已在上方渲染 DNO-12 统计图框 |

## 六、数据实验室常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
lab_body = lab_body.replace("__LAB_COV_ROWS__", lab_cov_rows).replace("__DNO05_ROWS__", dno05_rows).replace("__FAQ_BLOCK__", faq_block(lab_faqs))
write_md("lab/index.md", {
    "title": "Dark Network Observatory 网络数据研究实验室｜查机场",
    "description": "采用 Dark Network Observatory 视觉与零基线比例尺展示全库事实覆盖统计、月付价格对比、光速云历史性能记录与12类图表治理规范。",
    "h1": "Dark Network Observatory：网络数据可视化研究实验室",
    "breadcrumbTitle": "数据实验室",
    "schemaType": "Dataset",
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": lab_faqs,
}, lab_body)


# 6. /intel/
intel_faqs = [
    {"q": "一家机场官网突然打不开或部分节点超时，就能确认它已经跑路了吗？", "a": "不能。官网打不开可能是主域名被局部运营商拦截、SSL 证书续期或商家更换发布页；单次或部分节点超时也可能是本地系统时间偏差或局部路由波动。跑路或停运判定必须依托官方公告、多方长时间不可达及退款通道失联等可靠证据。"},
    {"q": "如何快速识别网上的“虚假测速图”？", "a": "重点核对四要素：① 是否写明了具体的测试年月日与时区；② 是否注明了测试端工具、并发线程与后端带宽；③ 是否同时包含真实存在的慢速/0B/高延迟节点（完美全绿满速图高度可疑）；④ 是否把单线程/多线程与 MB/s/Mbps 单位混用。"},
    {"q": "为什么说“永久不限时套餐”同样存在运营周期风险？", "a": "“永久”指的是您买到的固定流量包在服务商系统内不按自然月清零过期，而不是担保该机场能永久运营下去。一次囤积过多超出一年使用量的流量，一旦商家停止服务，未用额度同样无法追回。"},
    {"q": "免费机场或来历不明的共享订阅链接有什么安全隐患？", "a": "免费公开节点与盗版破解客户端可能存在明文流量记录、DNS 劫持、中间人注入广告或窃取登录凭证的风险。查机场严禁收录来历不明的免费机场节点，合法免费网络测速与开源工具请见免费资源中心。"},
    {"q": "查机场全库 14 项已登记冲突中最需要普通买家警惕的是哪几项？", "a": "最直接影响资金支出的有四项：① 小明 Cloud 365 天 600GB/2000GB 是全年总流量而非月重置；② 快狸仅一次性套餐支持第三方订阅；③ 大佬云等 7 家 5.6–14 元档缺全年实付总额；④ 宇宙云等 4 家属 2026-08-09 历史归档不应用于现行比价。"},
]

conf_rows = "\n".join(
    f"| `{c['conflictId']}` | {c['brandName']} | {c['topic']} | {c['detail']} | {c['resolution']} |"
    for c in conflicts
)

intel_risk_rows = "\n".join(
    f"| [{b['name']}]({b['canonicalUrl']}) | {b['foundedYear'] or '未知'} | {b['paymentMethods'] or '未完整提供'} | {'仅历史参考/暂停CTA' if b['isHistorical'] else '待独立官网核验'} | {b['limitsNote']} |"
    for b in brands
)

intel_body = """# C-Intel 公开情报与网络服务风险研究

> **Answer-First 核心结论：** **C-Intel（/intel/）** 是查机场专注消费避坑、档案冲突审计与网络风险教育的独立频道。本站不是官方监管或实时预警中心，**绝不在缺少一手可靠证据的情况下对任何品牌发布“跑路”“欺诈”指控**；我们通过公开全库 **14 项实查数据冲突**、剖析七类高频营销误区，教会用户自己识别风险、守住资金与隐私边界。

## 一、全库 14 项已审计数据冲突与风险警示总表 (`data-conflicts.json`) {#conflict-audit-table}

在整理 9 份核心知识资料与 2 批测速包的过程中，查机场记录了以下 14 项必须让用户在购买前提前知晓的冲突与口径边界：

| 冲突 ID | 涉及品牌 | 冲突类型 | 具体事实矛盾详情 | 查机场处理规则 |
|---|---|---|---|---|
__CONF_ROWS__

## 二、网络订阅服务七大消费避坑模型 {#seven-risks}

### 2.1 “永久套餐 / 不限时”的法律与运营边界
无论是光速云 ¥147/247GB 还是暮光加速 ¥219/150GB、¥529/400GB，产品条款中的“不过期 / 不限时”均指**流量不按自然月清零**，绝非服务商永久存续担保。合理做法是按照自己过去 3 个月的平均用量计算 6–12 个月内刚好能消耗完的容量，避免过度预付。

### 2.2 “折合每月 X 元”与“年付/两年付/三年付”的资金锁定风险
当服务商宣传“仅需 5.6 元/月”或“低至 8.25 元/月”时，收银台实际一次性扣款往往是全年甚至三年总额。若您此前从未在本地宽带长期测试过该品牌，直接购买 1 年以上套餐将承担全部无法按月退出的沉没成本。

### 2.3 “虚假测速”与“完美全绿图”识别四步法
对照本站 [23 张原始测试截图](/evidence/) 可以直观发现，真正客观的节点批量测速几乎必然伴随局部异常：例如 2026-08-11 光速云 PNG 中 `香港|02` 为 `0B`，2026-08-19 70 节点 VLESS 中 `美国02` 跌至 `1.60KB/s`，三网测试中 `德国01` 仅数 KB/s。如果某评测文章放出的图片没有任何时间戳、测试后端与并发参数，且全部节点齐刷刷满速解锁所有平台，该图极大概率经过修饰或属于虚构图。

### 2.4 “第三方订阅限制”与“强绑专属客户端”风险
部分品牌主推自研客户端一键登录，对第三方 Clash / Shadowrocket 导入设限或仅向特定高阶/一次性套餐开放（如快狸注明仅限一次性套餐）。购买前未在 [C-Check](/check/) 核对清楚，买完后才发现无法放进自己的软路由（OpenClash/Nikki）或 iOS 小火箭，是极高频的退坑原因。

### 2.5 “来历不明免费机场”与“破解客户端 / 共享苹果 ID”安全风险
网上流传的所谓“永久免费公益订阅”或修改版 Clash/Shadowrocket 安装包，极易携带恶意分流规则（劫持 DNS 或交易页面）甚至木马后门；使用他人共享的海外 App Store 账号存在设备被远程锁死风险。代理客户端请一律从 [28 款官方项目与正版商店入口](/clients/) 获取。

### 2.6 “退款条款缺失”与“口头承诺不兑现”
在 34 家原始档案中，绝大多数品牌的**完整无条件退款条件均未在公开资料中提供**（例如流量使用超过多少 GB 不可退、按天折算手续费比例等）。消费前务必先查阅品牌控制台的《服务条款（TOS）》，不要把推荐文章当成退款承诺。

### 2.7 “域名变更 / 局部维护” vs “停止运营”的证据门槛
单次连接超时或某个推广短链失效，不能直接等同于机场停止运营。查机场规定风险事件记录必须同时具备：**实体名称、事件类型、一手公开来源、事件日期、观测日期、影响范围与核验状态**，在缺乏可靠证据时不编造行业负面新闻。

## 三、全库 34 家品牌支付方式、运营记录与风控限制核查总表 {#brand-risk-matrix}

消费决策前核对运营记载年份、可用支付通道与已知档案限制，是降低长周期订阅试错成本的基础防线：

| 品牌档案 | 资料记载开业 | 支付方式记载 | 在售与入口核验状态 | 购买前重点核查限制 |
|---|---|---|---|---|
__INTEL_RISK_ROWS__

## 四、历史品牌替代调研与高风险核验清单（4 家历史库如何寻找可比替代？） {{#replacement-research}}

当用户在旧书签或历史帖子中检索到 **宇宙云、灵动云、浪网、边缘节点** 这 4 家 `2026-08-09` 历史归档品牌时，请按以下公开事实条件寻找当前可用替代方案（注意：仅作按价位/协议特征的客观筛选建议，不代表替代品与历史品牌性能相同）：

1. **原关注灵动云（IEPL/VLESS、历史 20 元 100G–180 元 1.5T 及一次性包）**：可前往 [C-Compare](/compare/) 核对同样具备多档周期与大流量设计的 [光速云](/brands/guangsuyun/)、[暮光加速](/brands/twilight/)（含多档不限时）与 [U1S1](/brands/u1s1/)（最高 1500GB 大流量）。
2. **原关注浪网（历史 IEPL 大流量 450G–2000G 与年付 119 元）**：大流量需求可对照 [U1S1](/brands/u1s1/) 与 [星岛梦](/brands/xingdaomeng/)；百元年付轻量需求可核对 [光速云轻量版(¥99/年)](/brands/guangsuyun/) 或 [暮光加速(¥109/年)](/brands/twilight/)。
3. **原关注边缘节点（历史 15 元 72G 限时档与 108 元年付）**：15–20 元月付入门可对照 [快狸](/brands/kuaili/)（注意第三方订阅限制）、[极连云(¥18)](/brands/jilianyun/) 与 [光年梯(¥18)](/brands/guangnianti/)。
4. **原关注宇宙云（历史 96 元起 VLESS）**：同价位明确实付年付档位可核对 [光速云(¥99/年)](/brands/guangsuyun/)、[Firefly(¥96/年)](/brands/firefly/) 与 [二猫云(¥89/年)](/brands/ermaoyun/)。

## 五、发现异常或过时入口如何提交线索？ {#report-intel}
如果您核验到上述 34 家品牌中存在价格下架、官网域名迁移或明确停运公告，请保留带完整时间与公开出处的证明材料（注意预先遮盖您的私人订阅链接与邮箱），通过 Telegram [@XXFF555333](https://t.me/XXFF555333){target="_blank" rel="noopener noreferrer"} 提交至 [内容纠错中心](/corrections/)。

## 六、风险情报常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
intel_body = intel_body.replace("__CONF_ROWS__", conf_rows).replace("__INTEL_RISK_ROWS__", intel_risk_rows).replace("__FAQ_BLOCK__", faq_block(intel_faqs))
write_md("intel/index.md", {
    "title": "C-Intel 公开情报、14项冲突审计与机场避坑风险研究｜查机场",
    "description": "查机场 C-Intel 风险研究频道：公开全库14项数据冲突审计明细，系统解析虚假测速识别、永久套餐误解、年付资金锁定与免费/破解客户端安全隐患。",
    "h1": "C-Intel 公开情报与网络服务风险研究",
    "breadcrumbTitle": "风险情报",
    "schemaType": "Article",
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": intel_faqs,
}, intel_body)
