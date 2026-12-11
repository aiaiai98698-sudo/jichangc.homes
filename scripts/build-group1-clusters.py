#!/usr/bin/env python3
"""Upgrade Group 1 pages (/recommend/, /recommend/ranking/, /offers/, /archive/, /reviews/) to 9k-13k+ chars useful SEO/GEO content."""

import json
import os

DATA = "data"
brands = json.load(open(f"{DATA}/brands.json", encoding="utf-8"))
plans = json.load(open(f"{DATA}/plans.json", encoding="utf-8"))
facts = json.load(open(f"{DATA}/facts.json", encoding="utf-8"))
evidence = json.load(open(f"{DATA}/evidence.json", encoding="utf-8"))
conflicts = json.load(open(f"{DATA}/data-conflicts.json", encoding="utf-8"))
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
    content_len = len(body.replace(" ", "").replace("\n", ""))
    print(f"Wrote {full} ({content_len} non-ws chars)")


def plans_summary(slug):
    ps = [p for p in plans if p["brandId"] == slug]
    return "；".join(f"{p['name'].replace(brands[0]['name']+'·','')}: {p['priceRaw']} ({p['trafficRaw'] or '流量未知'})" for p in ps[:4])


# 1. /recommend/
rec_faqs = [
    {"q": "2026—2027 查机场商业推荐顺序是否等同于速度或稳定性第一？", "a": "不是。第 01–15 位的顺位属于本站固定商业推广排序（光速云为第一主推），不构成对速度、延迟、晚高峰稳定性或安全性的客观排名。速度与解锁表现请独立核查原始截图证据中心。"},
    {"q": "第一主推光速云的核心套餐门槛与限制是什么？", "a": "光速云归档 7 档套餐，首页固定 4 档为极速版 ¥25/月(168GB)、量子版 ¥68/月(568GB)、轻量版 ¥99/年(69GB/月，折合 ¥8.25/月但须一次付清 ¥99) 与 147 永久套餐 ¥147/次(247GB 一次性总量，非无限流量)。"},
    {"q": "月预算 20 元左右有哪些商业推荐品牌可以横向对照？", "a": "可重点对照暮光加速基础版（¥20/120GB）、U1S1（¥20/120GB）、二猫云（¥20/130GB）、飞猫云（¥21/150GB）、极连云（¥18/100GB）、光年梯（¥18/110GB）与唯兔云（¥19.9起）。购买前需分别核对客户端兼容与流量重置口径。"},
    {"q": "快狸与无忧链接在第三方客户端支持上有哪些特别限制？", "a": "快狸原始档案注明“第三方订阅仅限一次性套餐”；无忧链接因历史第三方订阅汇总与专属客户端描述存在冲突，在本站兼容核查中标为待核实，不宜未核对前直接当作通用 Clash 机场。"},
    {"q": "大佬云 5.6 元/月档为什么不直接写成年付 67.2 元？", "a": "因为大佬云、闪电鼠、云界线、榴莲云、环球梯等在原始资料中仅给出了近似年付折算月价，并未提供完整年付收银台总价表。查机场严禁反推未披露的总付款额。"},
    {"q": "新手应该先买年付还是先买月付测试？", "a": "建议先用单月最低门槛（如 15–25 元月付）测试您所在城市宽带（电信/联通/移动）在晚高峰 20:00–23:00 的真实连通性，确认订阅导入正常后再决定是否升级季度或年付。"},
]

comm_profiles = []
for b in brands[:15]:
    b_plans = [p for p in plans if p["brandId"] == b["brandId"]]
    b_ev = [e for e in evidence if e["brandId"] == b["brandId"]]
    b_af = " ".join(b["answerFirst"])
    p_str = "；".join(f"{p['name']}（{p['priceRaw']} / {p['trafficRaw'] or '未知'}）" for p in b_plans[:5])
    ev_str = f"已收录 {len(b_ev)} 份原始实测/解锁截图（review-required）" if b_ev else "暂未收录本站原始测速截图（以资料核对为主）"
    tier_badge = "第一商业主推" if b["order"] == 1 else f"重点商业推荐 #{b['order']:02d}"
    founded_badge = f"{b['foundedYear']} 年" if b["foundedYear"] else "未明示"
    promo_badge = b["promoCode"] or "未提供"
    comm_profiles.append(f"""### {b['order']:02d}. {b['name']}（{b['researchFocus']}）

- **档案定位与运营记载**：{tier_badge} ｜ 运营时间：{founded_badge} ｜ 优惠码：`{promo_badge}`
- **归档套餐摘要（共 {len(b_plans)} 条）**：{p_str or '暂无表行，见档案摘要'}
- **线路与协议资料**：{b['networkSummary']}
- **客户端与兼容条件**：{b['clientSummary']}
- **AI 与流媒体资料**：{b['availabilitySummary']}
- **证据与限制核查**：{ev_str}。必核限制：{b['limitsNote']}
- **核心研判**：{b_af}
- **直达路径**：[阅读 {b['name']} 完整档案评测]({b['canonicalUrl']}) ｜ [注册推广入口 ↗]({b['affiliateUrl']}){{target="_blank" rel="nofollow sponsored noopener"}}""")

summary_table_rows = "\n".join(
    f"| {b['order']:02d} | **{b['name']}** | {b['foundedYear'] or '未知'} | {plans_summary(b['brandId']).split('；')[0]} | {'/'.join(b['routesReported']) or '待核'} · {'/'.join(b['protocolsReported']) or '待核'} | {'支持(资料)' if b['thirdPartySubStatus']=='reported' else ('有条件' if b['thirdPartySubStatus']=='conditional' else '未知')} | `{b['promoCode'] or '—'}` | [档案]({b['canonicalUrl']}) | [入口 ↗]({b['affiliateUrl']}){{target=\"_blank\" rel=\"nofollow sponsored noopener\"}} |"
    for b in brands[:15]
)

rec_body = f"""# 机场推荐与固定商业精选：15 家重点收录品牌核查指南

> **Answer-First 核心结论：** 本页是查机场的**核心机场推荐与梯子选购导航支柱页**。本站目前以**光速云**为第一商业主推品牌，并严格按固定顺位展示第 02–15 位重点商业推荐品牌（暮光加速、飞猫云、微风网络、大佬云、星岛梦、极连云、速界、隐形人、U1S1、唯兔云、光年梯、快狸、二猫云、Roxi）。**所有商业顺位仅代表本站推广合作排列，绝不构成测速排名或稳定性担保**；在您点击任何注册入口前，建议先结合下方场景决策矩阵、15 家逐一档案要点与 5 步购前核查清单验证实际购买条件。

> **商业利益透明披露：** 本页全部外部注册入口均含推广链接（`rel="nofollow sponsored noopener"`），通过链接注册可能为本站带来佣金。推广合作不改变客观价格口径、冲突披露或测速图中的异常节点展示。

## 一、快速选购总表：15 家商业推荐品牌核心参数对照 {{#summary-table}}

| 顺位 | 品牌 | 资料记载运营 | 入门参考档（以品牌档案为准） | 线路 / 协议资料 | 第三方订阅条件 | 优惠码 | 档案详情 | 商业入口 |
|---:|---|---|---|---|---|---|---|---|
{summary_table_rows}

## 二、第一主推品牌专题拆解：光速云（固定四档与七档全貌） {{#guangsuyun-spotlight}}

作为查机场的第一商业主推，[光速云](/brands/guangsuyun/) 具备跨度长达 6 年（资料记载 2020 年起运营）的产品线记录，同时也是全库证据材料最丰富（7 档套餐目录 + 4 批次测速/解锁资料）的样本品牌。为避免用户误读促销口径，首页与本页严格执行**固定四档代表套餐展示（月付 → 年付 → 一次性）**，禁止动态智能排序：

1. **极速版（月付 ¥25/月 · 168GB/月）**：折合名义流量单价约 `¥0.149/GB`。专门档案记录支持全球 IPLC、全节点 1 倍倍率、单节点最高 2.5Gbps 标称端口规格及不限安装设备。适合日常中高频用户作首月验证档。
2. **量子版（月付 ¥68/月 · 568GB/月）**：折合名义流量单价约 `¥0.120/GB`，容量充足，面向多设备家庭办公、代码仓库同步与高频流媒体需求。
3. **轻量版（年付 ¥99/年 · 69GB/月）**：一次实际支付 ¥99，按 12 个月折合约 `¥8.25/月`（全年 828GB 名义流量），当月未用流量次月清零不结转，原文注明**不打折**。适合轻度网页查阅、学术检索与长期备用。
4. **致敬斯诺克 147 永久套餐（一次性 ¥147 · 247GB 总流量）**：单价约 `¥0.595/GB`，原文注明流量不过期。必须理清：**247GB 为总额度封顶，用完即止，非无限流量亦非永不跑路承诺**，且该档同样注明**不打折**。

若需 268GB（流光版 ¥34/月）、900GB（无界版 ¥138/月）或独享原生 IP 独立带宽部署（定制版 ¥680/月 500GB/月），以及查看 2026-08-11 54 节点 SS 测速、2026-08-19 62 节点三网 SS 解锁与 70 节点 VLESS/AnyTLS 四组证据对比，请直接阅读 [光速云万字旗舰档案](/brands/guangsuyun/)。

## 三、按六大真实使用场景筛选替代方案（决策矩阵） {{#scenario-matrix}}

不同网络预算与客户端习惯的读者，不应盲目追求高价或“永久”字眼，建议按自身刚需对号入座：

| 真实使用场景 | 核心核查指标 | 优先对照品牌（均须点击查看限制） | 常见避坑提醒 |
|---|---|---|---|
| **低预算年付 / 学生入门** | 实付年费总额（≤140元）与月度重置额 | 光速云(¥99/年)、飞猫云(¥84/年学生)、二猫云(¥89/年)、Firefly(¥96/年)、暮光加速(¥109/年)、微风网络(¥137/年) | 仅给折算月价（如大佬云等7家）在未核对收银台实付总额前不要盲目下结论 |
| **极低频应急备用（防单月浪费）** | 一次性总流量单价与是否有有效期限制 | 光速云(¥147/247GB)、暮光加速(¥219/150GB、¥529/400GB)、飞猫云/星岛梦不限时档 | 评估自身月均消耗（可用 [流量估算器](/tools/traffic/)）；不要一次囤积过多超出年周期需求的流量 |
| **20 元档高性价比主力月付** | 同价位下名义流量大小、倍率与协议栈 | 极连云(¥18/100GB)、光年梯(¥18/110GB)、暮光加速(¥20/120GB)、U1S1(¥20/120GB)、二猫云(¥20/130GB)、一翻云(¥20/150GB) | 18–20 元区间竞争激烈，但低单价不等于晚高峰均满速，需核实是否支持您的客户端 |
| **第三方 Clash / Shadowrocket 刚需** | 是否明确支持通用 YAML/URI 订阅导入 | 光速云、微风网络、星岛梦、U1S1、唯兔云、一翻云、可信云 | **快狸**仅一次性套餐支持第三方订阅；**无忧链接**有冲突待核；部分品牌强绑专属客户端 |
| **大流量与团队多设备办公** | 500GB–1500GB 月度档位、同时在线设备与独享 IP | 光速云无界/定制版、U1S1(1500GB)、星岛梦定制/高配、暮光加速高配 | 区分“不限安装设备数量”与“允许同时在线 IP/终端数”，避免多人共用触发风控 |
| **AI 工具（ChatGPT / Claude / Gemini）研究** | 具体落地地区解锁分布、APP vs 网页端区别 | 建议先查看 [光速云 08-19 三网解锁图](/evidence/) 与 [AI 工具地区合规专题](/ai/) | 机场节点可用不等于拥有官方账号地区资格；部分香港节点仅支持 OpenAI APP 且不支持 Gemini |

## 四、15 家商业推荐品牌逐一档案摘要（#01–#15） {{#detailed-dossiers}}

{chr(10).join(comm_profiles)}

## 五、购买任何机场前的 5 步必查防踩坑流程 {{#pre-purchase-checklist}}

1. **在 [C-Archive](/archive/) 查清运营状态与历史档案边界**：避开把 2026-08-09 历史归档品牌（宇宙云、灵动云、浪网、边缘节点）当成现行在售服务。
2. **在 [套餐价格库](/prices/) 与 [预算计算器](/tools/) 核算真实资金门槛**：区分“实付金额”与“折合月价”，绝不跨付款周期直接对比标价。
3. **在 [C-Check 兼容核查台](/check/) 验证您的设备系统**：确认 Windows (`Clash Verge Rev` / `FlClash` / `v2rayN`)、macOS、Android 或 iOS (`Shadowrocket` 正版商店付费) 能否顺利导入订阅。
4. **在 [原始证据中心](/evidence/) 查看单次测速图的异常节点**：重点关注截图中是否存在 `0B` 失效节点、高延迟跳变及地区解锁差异，识别虚假“100% 满速”宣传。
5. **以月付最小成本试错，并留存订单与客服沟通记录**：在未建立长期个人体验前，审慎直接支付一年以上大额费用。

## 六、延伸研究专题与常用工作台 {{#related-links}}

- 想看完整 34 家（含 19 家普通收录与 4 家历史归档）：[C-Archive 全品牌数字档案库](/archive/)
- 想看为什么不能把 16 家测速图直接排成名次：[机场排行榜与客观口径说明](/recommend/ranking/)
- 想对比 2–4 家同价位品牌的真实字段差异：[C-Compare 品牌横向对照台](/compare/)
- 想核查全库 374 条事实出处并复制标准引用：[C-Trace 事实溯源工作台](/facts/)

## 七、机场推荐常见问题 (FAQ) {{#faq}}

""" + "\n\n".join(f"**Q{i}：{q['q']}**  \n{q['a']}" for i, q in enumerate(rec_faqs, 1))

write_md(
    "recommend/index.md",
    {
        "title": "2026—2027机场推荐与品牌商业清单（15家精选与购前核查）｜查机场 ChaJichang",
        "description": "查机场 15 家指定商业推荐机场完整清单与选购指南（以光速云为第一主推），涵盖6大场景决策矩阵、15家档案拆解、5步防坑核查与推广披露。",
        "h1": "机场推荐与固定商业精选：15 家重点收录品牌核查指南",
        "breadcrumbTitle": "机场推荐",
        "schemaType": "CollectionPage",
        "datePublished": "2026-12-11",
        "dateModified": "2026-12-11",
        "faqItems": rec_faqs,
    },
    rec_body,
)

# 2. /recommend/ranking/
rank_faqs = [
    {"q": "查机场为什么不发布“2026 最稳机场 Top 10”综合评分榜？", "a": "因为不同品牌在测速日期、接入运营商、测试工具（MAI-TEST-BOT vs 喵速 9Gbps）、协议（Shadowsocks vs VLESS）与套餐周期上均不统一，缺乏可控实验条件。强行合成一个综合分数属于误导性伪量化。"},
    {"q": "2026-08-11 测速包里的 16 家机场为什么不能直接按平均速度排第一到第十六？", "a": "该批次采集时间从凌晨 00:21 跨越至晚间 22:46（凌晨与晚高峰骨干网负荷截然不同），且其中 14 家测 Shadowsocks 5Gbps 后端，而快狸与宇宙云测 VLESS 9Gbps 后端，不满足同条件横向对比原则。"},
    {"q": "同周期客观价格榜为什么要排除宇宙云、灵动云、浪网和边缘节点？", "a": "这 4 家品牌当前仅保留 2026-08-09 历史资料，现行运营状态与最新售价未获证实，纳入当前价格榜会误导读者按过期价格做预算决策。"},
    {"q": "大佬云、闪电鼠等 7 家 5.6 元档为什么不排进月付榜？", "a": "它们是“年付折合约 5.6 元/月”且缺少官方全年实付总额，既不能当成单月可购月付套餐，也无法按已知实付年费排序。"},
    {"q": "测试图中的 RTT 延迟和 HTTPS 延迟有什么区别？", "a": "TLS RTT 通常指建立安全传输握手的单次往返时间，而 HTTPS 延迟反映完整应用层 HTTP 请求的体感响应时间，因此同一节点的 HTTPS 延迟往往显著高于 RTT。"},
    {"q": "在什么条件下才允许做跨品牌横向对照？", "a": "只有在锁定相同的付款周期（同为月付或同为明确实付年费）、相同计量单位（如均换算为元/GB 名义成本）、或者明确标注时间与工具差异的对照表（C-Compare）下，才允许并列呈现事实。"},
]

speed_rows = []
for ev in evidence:
    speed_rows.append(f"| [{ev['brandName']}](/brands/{ev['brandId']}/) | `{ev['displayDate']}` | `{ev['testedAt'].replace('T',' ').replace('+08:00','')}` | {ev['protocolDisplayed']} | {ev['toolFamily']} | {ev['dateConfidence']} | `{ev['reviewStatus']}` |")

monthly_comp_rows = []
for p in plans:
    if not p["isHistorical"] and p["billingCycle"] == "monthly" and p.get("priceCny") and p.get("trafficGb"):
        monthly_comp_rows.append(
            f"| [{p['brandName']}](/brands/{p['brandId']}/) | {p['name']} | ¥{p['priceCny']} | {p['trafficRaw']} | ¥{p['nominalPerGbCny']}/GB | {'原始表行' if p['isRawPriceTableRow'] else '摘要单档'} |"
        )
monthly_comp_table = "\n".join(monthly_comp_rows[:35])

rank_body = f"""# 机场排行榜研究口径：为什么不能用单一榜单代表全部事实？

> **Answer-First 核心结论：** 一份真正对消费者负责的“机场排行榜”，必须把 **固定商业推荐顺位**、**同周期客观价格对照** 与 **历史/单日节点实测快照** 彻底隔离。本站拒绝制造“9.8 分”“全网第一稳”等虚构综合打分，而是依据《机场品牌图表样式 V2.0》与《16 个机场节点测速实测资料说明》，在本页公开展示三套独立评价口径、16 家实测批次环境差异明细及同周期价格对照表。

## 一、三套独立榜单口径的严格边界 {{#three-dimensions}}

| 榜单类型 | 规范入口 | 排序依据 | 允许纳入的对象 | 绝对禁止的行为 |
|---|---|---|---|---|
| **固定商业推荐顺位** | [机场推荐页](/recommend/) | 人工指定商业展示顺位（#01 光速云 .. #15 Roxi） | 15 家签约/重点收录商业品牌 | 严禁把商业顺序说成测速排名或官方认证 |
| **同周期客观价格对照** | [价格排行页](/prices/ranking/) | 相同付款周期的实付金额或名义单 GB 成本 | 非历史、有明确实付金额与流量周期的套餐 | 严禁混排月付/年付/一次性；严禁纳入 4 家历史库与 7 家缺总额折算项 |
| **节点实测证据批次** | [原始证据中心](/evidence/) | 截图显示的时间戳、工具、协议与延迟吞吐 | 保留原始截图（含 `0B` 与高延迟行）的品牌 | 严禁把跨时段、跨协议、跨工具的截图强行排成速度名次 |

## 二、为什么 2026-08-11（16 家）等 23 份实测图不能直接排“速度榜”？ {{#speedtest-audit}}

许多评测站喜欢拿几张不同日期、不同测试机器跑出来的截图直接排出“速度 1 到 16 名”。查机场在审计原始数据包后明确指出，这种做法在网络测量学上存在五项致命偏差：

1. **测试时间跨度近 23 小时（负载完全不可比）**：一翻云测于 `00:21:30`、星岛梦测于 `01:48:13`（深夜低负载窗口）；飞猫云测于 `08:52:30`、光速云测于 `14:32:56`（白天时段）；而 U1S1 (`22:33:29`) 与极连云 (`22:46:50`) 测于晚间高频时段。深夜 01:00 与晚高峰 22:00 的跨境公网与中转负载差异巨大，直接对比平均下载速度毫无公平性。
2. **测试后端与并发线程存在代差**：在 `2026-08-11` 批次中，14 家品牌运行在 `MAI-TEST-BOT 2.0.0-dev`（珠海联通 5Gbps 后端、32 线程），而快狸与宇宙云运行在 `主端 4.3.3 / 喵速 4.7.0`（珠海联通 9Gbps 后端、32 线程）；另外 `2026-08-19` 光速云三网图运行在 `2Gbps 6 线程`，VLESS 图运行在 `9Gbps 单线程`。后端带宽上限差近两倍、线程数从 1 到 32 不等，吞吐量数值绝不可直接比大小。
3. **测试协议开销不同**：Shadowsocks、VLESS 与 AnyTLS 的握手开销、加密算法与流量特征在运营商调度下表现各异，单看某一协议截图不能代表品牌全协议表现。
4. **单日快照中的异常节点必须如实保留**：例如在光速云 `08-11` 截图中 `香港|02` 为 `0B`，在 `08-19` VLESS 图中 `美国02` 跌至 `1.60KB/s`、在三网 SS 图中 `德国01` 跌至 `4.32KB/s`–`43.08KB/s`。任何真实机场的日常测试都会存在少数节点抖动或失效，抹去异常值只看最高速会严重误导用户。
5. **可信云日期置信度待复核**：`可信云-节点测速实测.png` 底部仅完整打印了 `15:32:35`，完整日历日期是依据压缩包批次推断为 `2026-08-11`，因此必须保留 `review-required` 审核备注。

### 全库 23 份实测与解锁截图测试环境核对表

| 品牌 | 批次日期 | 精确测试时间 (CST) | 图中协议 | 测试工具与后端环境 | 日期置信度 | 审核状态 |
|---|---|---|---|---|---|---|
{chr(10).join(speed_rows)}

## 三、看懂测速图上的核心技术字段（避坑读数手册） {{#metrics-guide}}

在阅读 [证据中心](/evidence/) 的 23 张原始截图或第三方评测报告时，用户最容易被几个专业缩写误导。查机场将测速图里的核心列拆解如下：

1. **TLS RTT vs HTTPS 延迟**：TLS RTT 仅计算 TCP 握手后完成加密层协商的时间，因此香港/新加坡节点常在 `14ms–70ms`；HTTPS 延迟则是发起完整网页请求并等待首字节响应的时间，通常在 `40ms–400ms+` 之间。拿别家测得 `20ms`（RTT）去比另一家 `180ms`（HTTPS 延迟），属于**跨指标错误比较**。
2. **平均速度 vs 最高速度与 `MB/s` / `Mbps` 换算**：在十进制换算口径下，`1 MB/s = 8 Mbps`。例如截图中平均下载 `62.5 MB/s`，约合 `500 Mbps`；而部分老式文字测速表直接标 `Mbps`（如光速云 2026-10-19 文字记录 `529 Mbps`）。同时，测速后端如果是 32 线程并发压测（如 `MAI-TEST-BOT`），代表多线程下载峰值，不等于单线程 4K 视频缓冲或单网页加载体验。
3. **UDP 类型（FullCone / RestrictedCone / Unknown）**：FullCone（全锥形 NAT）对联机游戏、语音通话或部分 P2P 实时通信更友好；若截图整列显示 `Unknown`（如 2026-08-11 批次多数 Shadowsocks 测试），表示测试脚本未探测出或该通道未开放完整 UDP NAT 映射，**不能直接等同于“全部支持游戏加速”**。
4. **IPType（商宽/机房 IP vs 住宅 IP）与流媒体/AI 标识**：普通机场绝大多数节点为机房/商业带宽 IP。部分测试表（如光速云 08-19 截图）还会列出 `仅APP(HK)`、`送中(CN)` 或 `待解锁` 等细分状态——其中 `送中(CN)` 意味着 YouTube 将该节点识别为中国大陆区域而无法正常触发海外精选推荐或无广告权益，`仅APP(HK)` 则意味着 OpenAI 网页版可能受限而仅移动端可用。

## 四、同周期客观价格对照图（仅月付入门档，零基线） {{#monthly-chart}}

当且仅当锁定**同一付款周期（月付）**与**非历史在售归档**时，才能在同一水平坐标轴上直观比较用户的首月资金门槛与名义流量配额（单位成本以 `月付实付 ÷ 月度名义流量` 计算）：

<NetworkCharts chart="pricing-monthly" />

### 同周期月付名义流量成本明细（严格排除 4 家历史库与非月付档）

下表列出当前非历史归档中明确记录了月付金额与月度流量上限的套餐样本（按档案收录顺序呈现，供同周期单位成本核查）：

| 品牌 | 套餐名 | 实付月费 | 月度名义流量 | 名义每 GB 成本 | 数据出处口径 |
|---|---|---:|---|---:|---|
{monthly_comp_table}

## 五、如何自己搭建一套科学的“个人机场评估表” {{#personal-eval}}

在您借助 [C-Compare 品牌对照台](/compare/) 自行挑选 2–4 家候选品牌时，建议按以下步骤建立个人客观评分，而不是套用任何站点的“推荐分”：
1. **第一轮淘汰（硬条件）**：在 [C-Check](/check/) 过滤掉不支持您常用操作系统、强绑不明客户端或唯一订阅格式不兼容的品牌。
2. **第二轮淘汰（预算线）**：在 [价格库](/prices/) 与 [预算工具](/tools/budget/) 中，核对实付金额（而非折算月价）与您的个人月流量消耗区间，淘汰“小流量不够用、大流量纯浪费”的档位。
3. **第三轮实测（本地网络）**：选定 1–2 家后，先买最短周期（通常为 1 个月）在自己家中宽带与移动 5G 晚高峰实测常去的地区节点（如香港、日本、新加坡、美国）与工作所需应用（SSH/Git/流媒体/AI）。

## 六、排行榜与评测口径常见问题 (FAQ) {{#faq}}

""" + "\n\n".join(f"**Q{i}：{q['q']}**  \n{q['a']}" for i, q in enumerate(rank_faqs, 1))

write_md(
    "recommend/ranking/index.md",
    {
        "title": "机场排行榜与客观评测口径说明（排除虚假评分与跨条件混排）｜查机场",
        "description": "深度解析为什么机场评测不能混用商业顺位、不同周期价格与跨时段测速截图；完整列出23份原始测速图的协议、工具与环境差异。",
        "h1": "机场排行榜研究口径：为什么不能用单一榜单代表全部事实？",
        "breadcrumbTitle": "排行榜与口径",
        "schemaType": "Article",
        "datePublished": "2026-12-11",
        "dateModified": "2026-12-11",
        "faqItems": rank_faqs,
    },
    rank_body,
)

# 3. /offers/
offer_faqs = [
    {"q": "光速云的优惠码 AMM 可以用于 99 元轻量版和 147 元永久套餐吗？", "a": "根据光速云原始资料，轻量版（¥99/年）与致敬斯诺克 147 永久套餐（¥147/次）均明确注明“不打折”。极速版与定制版记载有半年 9 折至三年 7 折阶梯；优惠码 AMM 的具体减免幅度与适用套餐须以官方结算页面实测输入为准。"},
    {"q": "为什么宇宙云、灵动云、浪网、边缘节点的推广链接在本站被暂停 CTA？", "a": "这 4 家品牌当前处于 2026-08-09 历史研究归档状态，运营状况与现行优惠未知。为防止读者点击过期或已变更归属的推广入口造成损失，本站暂停直接购买 CTA，仅留存历史 URL 供溯源。"},
    {"q": "快狸和隐形人的链接与优惠码有什么特殊修订记录？", "a": "快狸原始文本曾出现重复的 `https://https://` 前缀，本站对外统一修正为规范格式（见上方登记表，不提供重复错误域名点击）；隐形人在不同摘要段落存在两个优惠码候选（yxr888 与 moon80），均已保留在对应档案供核对。"},
    {"q": "Roxi 的注册入口和优惠码如何核验？", "a": "Roxi 在原档案开头提供了注册入口 `https://www.roxi123.us/leon`（见上方 01–15 登记表入口）与邀请码 leon，但同时存在年付原价与折扣比例未明示的缺失记录，因此不允许自行推算折扣原价。"},
    {"q": "点击推广链接注册会增加我的购买价格吗？", "a": "通常不会。通过本站披露的推广链接注册可能为查机场带来联盟佣金（用于支持数据核查与站点维护），产品定价仍由对应服务商控制台统一设定；如某优惠码无法减免请勿强行下单。"},
]

offer_rows_comm = []
offer_rows_other = []
for b in brands:
    aff = f"[官方推广入口 ↗]({b['affiliateUrl']}){{target=\"_blank\" rel=\"nofollow sponsored noopener\"}}" if b["ctaEnabled"] else f"`{b['affiliateUrl']}`（历史暂停CTA）"
    row = f"| {b['order']:02d} | [{b['name']}]({b['canonicalUrl']}) | `{b['promoCode'] or '未提供'}` | `{b['affiliateUrl']}` | {aff} | {'历史归档/待核' if b['isHistorical'] else '原始保留/待核验'} |"
    if b["order"] <= 15:
        offer_rows_comm.append(row)
    else:
        offer_rows_other.append(row)

offers_body = f"""# 机场优惠码与原始注册入口登记表

> **Answer-First 核心结论：** 本页是查机场全部 **34 家品牌原始注册入口与优惠码台账**。站内严格保留原始档案中的完整域名、Hash（如 `#/?code=` 或 `#/register?code=`）、查询参数与大小写字符，绝不沿用旧项目失效推广码。**所有推广链接默认标注 `rel="nofollow sponsored noopener"`**（含推广链接，通过链接注册可能为本站带来佣金），且 4 家 2026-08-09 历史归档品牌已暂停直接购买 CTA。

## 一、商业推荐序列（01–15）优惠码与入口核对表 {{#commercial-offers}}

| 序 | 品牌 | 登记优惠/邀请码 | 原始保留地址 | 入口状态 | 核验说明 |
|---:|---|---|---|---|---|
{chr(10).join(offer_rows_comm)}

## 二、普通收录与历史归档（16–34）入口与优惠台账 {{#other-offers}}

> **特别注意：** 第 19 位宇宙云、第 32 位灵动云、第 33 位浪网与第 34 位边缘节点属于 **2026-08-09 历史归档**，原始链接仅作档案追溯展示，**不启用商业购买 CTA**。

| 序 | 品牌 | 登记优惠/邀请码 | 原始保留地址 | 入口状态 | 核验说明 |
|---:|---|---|---|---|---|
{chr(10).join(offer_rows_other)}

## 三、重点品牌折扣规则与常见“假优惠”陷阱辨析 {{#discount-rules}}

1. **区分“固定不打折入门款”与“多周期阶梯折扣”**：以第一主推 [光速云](/brands/guangsuyun/) 为例，原档案清晰写明 **轻量版（¥99/年）与 147 永久套餐（¥147/次）不打折**，而极速版（¥25/月）与定制版（¥680/月）才记载有“半年 9 折 / 年付 8 折 / 两年 75 折 / 三年 7 折”规则。消费前切勿误以为全场均可折上折。
2. **警惕“先涨价再打折”或无法复算的原价标注**：例如 [Roxi](/brands/roxi/)、节假日限量款的 [唯兔云](/brands/weitu/)（14.9 元 / 79.90 元）以及历史档 [边缘节点](/brands/edgenova/)（`TH888` 八折属 2026-08-09 历史记录），在缺乏当前结算页截图核对时，均不可把历史折扣视为现行长期优惠。
3. **链接结构完整性核对（防劫持与拼写错误）**：机场联盟系统常采用前端 Hash 路由（`#/?code=...` 或 `#/register?code=...`）绑定邀请关系，也有部分品牌采用无 Hash 的 Query 参数（如云界线 `?code=aycnwNUi`、环球梯 `?code=9I4KRNPH`）或短路径（如 Roxi `/leon`）。此外快狸在原始老文档中曾存在 `https://https://` 重复前缀错误，查机场在内部保留原文冲突证据的同时，对外仅使用修正后的规范地址。
4. **不要使用“免费体验码”交换私人信息**：正规品牌试用或新人优惠码只需在官方注册/结算页填入即可生效，任何要求先下载不明可执行插件或交出个人邮箱密码代领优惠的站点均应立即远离。

## 四、使用优惠码与入口常见问题 (FAQ) {{#faq}}

""" + "\n\n".join(f"**Q{i}：{q['q']}**  \n{q['a']}" for i, q in enumerate(offer_faqs, 1))

write_md(
    "offers/index.md",
    {
        "title": "机场优惠码大全与34家品牌原始注册入口登记表｜查机场 ChaJichang",
        "description": "汇总查机场 34 家机场品牌的原始注册链接、Hash 参数、优惠码（含光速云 AMM、暮光 muguang5555、Roxi leon 等），区分现行待核验入口与历史归档链接。",
        "h1": "机场优惠码与原始注册入口登记表",
        "breadcrumbTitle": "优惠与入口",
        "schemaType": "CollectionPage",
        "datePublished": "2026-12-11",
        "dateModified": "2026-12-11",
        "faqItems": offer_faqs,
    },
    offers_body,
)

# 4. /archive/
arc_faqs = [
    {"q": "查机场 C-Archive 品牌档案库收录的 34 家品牌是如何分类的？", "a": "按数据与商业治理规则分为三层：01–15 为固定商业推荐序列（以光速云为第一主推）；16–30（除 19 号宇宙云外）为其他普通收录品牌；19、32、33、34 共 4 家为 2026-08-09 历史研究归档品牌。"},
    {"q": "在品牌库中使用筛选或搜索功能会改变首页商业推荐顺序吗？", "a": "不会。C-Archive 检索台仅用于帮助用户按协议、线路、客户端或名称快速查找信息，固定商业顺位（01–15）与筛选工具完全隔离。"},
    {"q": "为什么 C-Archive 不给每家机场标注“9.5 分”或“官方认证”标志？", "a": "查机场是独立资料研究与查询门户，不是官方监管或认证机构，拒绝生成没有任何可复算公式的主观星级评分，而是直接展示事实数量、来源属性、冲突记录与待核实字段。"},
    {"q": "如何通过品牌别名或实体 ID 精准查到同一家机场？", "a": "每家品牌在入库时均绑定了唯一英文 slug（如光速云对应 guangsuyun、暮光加速对应 twilight、灵猫网络对应 civetnet）与稳定实体编号 C-ARC-01 至 C-ARC-34，并在全局 Pagefind 搜索中支持中文名、英文名与关键词联合检索。"},
    {"q": "为什么普通收录里的品牌有些没有 2026-08-11 测速图？", "a": "现有测速包仅涵盖 16 家品牌（2026-08-11 批次）及无忧链接（2026-07-18 额外批次），其余尚未取得原始测试截图的品牌一律在档案内明确标为“尚未实测”，绝不张冠李戴或用设计示例图充当实测图。"},
]

def archive_table_rows(brand_list):
    out = []
    for b in brand_list:
        ps = [p for p in plans if p["brandId"] == b["brandId"]]
        first_p = f"{ps[0]['priceRaw']} ({ps[0]['trafficRaw'] or '流量未知'})" if ps else "待补"
        ev_cnt = sum(1 for e in evidence if e["brandId"] == b["brandId"])
        ev_txt = f"{ev_cnt} 份截图" if ev_cnt else "未实测"
        out.append(f"| C-ARC-{b['order']:02d} | [{b['name']}]({b['canonicalUrl']}) | `{b['slug']}` | {b['researchFocus']} | {first_p} | {len(ps)} 档 | {'/'.join(b['routesReported']) or '未知'} | {'/'.join(b['protocolsReported']) or '未知'} | {ev_txt} | `{b['verificationStatus']}` |")
    return "\n".join(out)

arc_body = f"""# C-Archive 全品牌数字档案检索库（34 家品牌）

> **档案库核心定位：** **C-Archive（/archive/）** 是查机场的**唯一规范全品牌索引入口**（`/brands/` 路径已通过 301 重定向并入本页，避免重复聚合）。本库完整归档 **34 家** 机场品牌、**{len(facts)} 条** 核心实体事实、**{len(plans)} 条** 结构化套餐与 **23 份** 原始测速/解锁证据，并兼顾人类交互检索与搜索引擎静态 HTML 全量抓取。

## 一、交互式全品牌实时检索与筛选工作台 {{#interactive-directory}}

下方检索框支持按中文品牌名、英文 slug、协议栈（`VLESS` / `Trojan` / `Shadowsocks`）、线路标签（`IEPL` / `IPLC` / `BGP`）与优惠码实时过滤，不影响固定商业顺位。

<BrandDirectory />

## 二、全库 34 家机场静态数字档案总表（三大分层，无脚本完整可读） {{#static-master-index}}

为了确保不依赖 JavaScript 的搜索引擎爬虫与 AI 检索系统能够完整提取每一家品牌的实体关系，以下按 **商业推荐序列（15 家）**、**其他普通收录（15 家）** 与 **历史归档品牌（4 家）** 三大分组静态列出全库档案详情。

### 2.1 第一梯队：指定商业推荐序列（C-ARC-01 至 C-ARC-15）

| 档案编号 | 品牌规范页 | 实体 ID | 核心研究方向 | 首档参考记录 | 套餐数 | 线路资料 | 协议资料 | 实测截图 | 核验状态 |
|---|---|---|---|---|---:|---|---|---|---|
{archive_table_rows([b for b in brands if b['order'] <= 15])}

### 2.2 第二梯队：其他普通收录品牌（C-ARC-16 至 C-ARC-31，不含历史库）

本组 15 家品牌涵盖多个极具特色但存在细节核验要点的样本，例如：**小明 Cloud**（365 天全年总流量口径）、**无忧链接**（附 2026-07-18 额外 2 张测速解锁截图及客户端兼容冲突）、**Firefly**（年付 96 元与旧描述修正）、**一翻云**（三协议支持记载）、**可信云**（2026-08-11 截图日期复核提示），以及 **闪电鼠、云界线、榴莲云、神行加速、环球梯、梯子云** 等仅给折算月价的低预算年付参考品牌。

| 档案编号 | 品牌规范页 | 实体 ID | 核心研究方向 | 首档参考记录 | 套餐数 | 线路资料 | 协议资料 | 实测截图 | 核验状态 |
|---|---|---|---|---|---:|---|---|---|---|
{archive_table_rows([b for b in brands if b['order'] > 15 and not b['isHistorical']])}

### 2.3 第三梯队：2026-08-09 历史研究归档（4 家，严禁纳入现行榜单）

**宇宙云 (`yuzoucloud`)、灵动云 (`lingdongcloud`)、浪网 (`wavenet`) 与边缘节点 (`edgenova`)** 当前处于 `historical` 状态。其中灵动云与浪网在原表中各自保留了 29 条多周期（月/季/半年/年/两年/三年/一次性）价格记录，边缘节点保留 24 条记录，部分行存在流量单元格缺失（程序已严格置 `null`）。保留这 4 份档案的价值在于辅助老用户核对旧套餐权益与历史定价规律。

| 档案编号 | 品牌规范页 | 实体 ID | 核心研究方向 | 首档参考记录 | 套餐数 | 线路资料 | 协议资料 | 实测截图 | 核验状态 |
|---|---|---|---|---|---:|---|---|---|---|
{archive_table_rows([b for b in brands if b['isHistorical']])}

## 三、全库 14 项核心档案冲突与数据边界索引 {{#archive-conflicts}}

查机场坚持不掩盖原始资料中的相互矛盾之处，以下将 34 家品牌档案梳理出的主要冲突统一摘要，点击对应品牌页可查看完整溯源：

{chr(10).join(f"- **{c['brandName']}（{c['topic']}）**：{c['detail']} *处理策略：{c['resolution']}*" for c in conflicts)}

## 四、如何读懂每份品牌数字档案中的关键字段？ {{#reading-guide}}

1. **区分“品牌总体记载”与“单套餐专属权益”**：例如光速云的“独享原生 IP 与独立带宽”仅对应 ¥680/月定制套餐，不能套用到 ¥25/月或 ¥99/年档；快狸的第三方订阅仅限一次性套餐。
2. **核查“原始价格表行 (231)”与“摘要补充 (12)”**：全库 34 家中，22 家拥有完整结构化 Markdown 价格表（共 231 行），其余 12 家仅在基础摘要中记录单档价格，在档案页内均有明确徽章区分。
3. **理解三维状态标签**：`dataStatus` 表示资料获取途径（如 `user_supplied` 或 `historical`），`verificationStatus` 表示核对状态（`pending` 待独立复核 / `conflict` 存在冲突 / `historical` 历史归档），`reviewStatus`（针对 23 张截图）当前均为 `review-required`。
4. **结合 [C-Trace 事实溯源](/facts/)、[C-Intel 冲突台账](/intel/) 与 [全站 HTML 索引地图](/sitemap/)**：当你发现两份旧攻略对同一品牌流量说法不一致时，可直接查看对应品牌的 `C-Trace` 冲突记录，或前往全站地图快速定位全部 80 个公开规范页面。

## 五、品牌档案库常见问题 (FAQ) {{#faq}}

""" + "\n\n".join(f"**Q{i}：{q['q']}**  \n{q['a']}" for i, q in enumerate(arc_faqs, 1))

write_md(
    "archive/index.md",
    {
        "title": "C-Archive 全品牌数字档案检索库（34家机场完整档案与静态索引）｜查机场",
        "description": "检索查机场收录的全部 34 家机场品牌数字档案（15家商业推荐 + 15家普通收录 + 4家历史归档），支持交互筛选与完整静态 HTML 事实对照。",
        "h1": "C-Archive 全品牌数字档案检索库（34 家品牌）",
        "breadcrumbTitle": "品牌档案",
        "schemaType": "CollectionPage",
        "wide": True,
        "datePublished": "2026-12-11",
        "dateModified": "2026-12-11",
        "faqItems": arc_faqs,
    },
    arc_body,
)

# 5. /reviews/
rev_faqs = [
    {"q": "品牌档案页（/archive/）与品牌评测聚合页（/reviews/）有什么区别？", "a": "在单品牌层面，查机场将档案与评测合并于同一规范 URL（/brands/{slug}/）避免重复页面；而在聚合层，/archive/ 侧重按实体 ID、协议与订阅字段检索查询，/reviews/ 则按 S/A/B 编辑深度、核心评测论点、优缺点与不宜直接推荐人群进行研究导览。"},
    {"q": "目前唯一达到 S 级万字深度的是哪篇品牌评测？", "a": "光速云旗舰档案（/brands/guangsuyun/）。它同时交叉核对了 4 档 vs 7 档双源资料、4 批次测速与解锁截图及 3 家可比品牌的同口径对照。"},
    {"q": "为什么每篇评测都要专门写“不宜直接推荐的情况”？", "a": "没有任何机场适合全部网络环境与预算需求。明确列出什么用户不该买某家（例如需要长期稳态但无连续实测证据、依赖网页版 Gemini 但该节点未解锁、或需要月付却遇到年付折算），比空泛赞美更有决策价值。"},
    {"q": "评测正文中提到的“可比品牌”是如何确定的？", "a": "基于相同价格区间（如 18 元档的极连云 vs 光年梯、20 元档的暮光 vs U1S1 vs 二猫云）、相同周期特征（如低预算年付组）或同日历史批次（灵动云 vs 浪网 vs 边缘节点）建立可比对照关系。"},
]

review_cards = []
for b in brands:
    tier = "S 级旗舰深评" if b["slug"] == "guangsuyun" else ("A 级重点推荐评测" if b["commercialTier"] == "featured" else ("B 级历史核查档案" if b["isHistorical"] else "B 级收录评测"))
    comp_names = [next((x["name"] for x in brands if x["slug"] == cs), cs) for cs in b["comparableBrands"]]
    comp_txt = "、".join(comp_names) if comp_names else "同价位或同周期品牌"
    af = " ".join(b["answerFirst"])
    review_cards.append(f"""### {b['order']:02d}. [{b['name']}]({b['canonicalUrl']}) · `{tier}`

- **评测核心主轴**：{b['researchFocus']}
- **评测结论摘要**：{af}
- **不宜直接推荐边界**：若您的核心诉求高度依赖尚无证据的功能、未独立核验的现行售价，或忽略了以下限制：**{b['limitsNote']}**，请谨慎下单。
- **建议横向比对对象**：{comp_txt}（前往 [C-Compare](/compare/) 并列核对）""")

rev_body = f"""# 机场品牌原创深度评测中心：从 S 级旗舰研究到全库决策导览

> **Answer-First 核心结论：** 查机场拒绝把“复制粘贴套餐表 + 换品牌名重写套话”当作评测。全站 **34 家品牌规范页（`/brands/{{slug}}/`）** 按照资料完整度与实测证据划分为 **S 级旗舰（光速云）**、**A 级重点研究（#02–#15）** 与 **B 级收录/历史研究（#16–#34）**，每篇正文均独立展开产品结构、兼容条件、实测局限、不宜购买人群与可比替代对象。

## 一、S/A/B 三级评测内容深度标准 {{#editorial-tiers}}

| 内容等级 | 对应品牌范围 | 证据与结构特征 | 代表篇目 |
|---|---|---|---|
| **S 级旗舰深评** | 光速云 (`guangsuyun`) | 万字级深度正文 + 双源套餐核对 + 四批次测速解锁截图剖析 + DNO 性能图 + 6 大 AEO 问答 | [光速云旗舰评测](/brands/guangsuyun/) |
| **A 级重点推荐评测** | #02 暮光加速 至 #15 Roxi（共 14 家） | 按品牌特有矛盾设计研究重点（如暮光 9 档、飞猫学生版、快狸订阅限制、Roxi VIP/SVIP 边界） | [暮光加速](/brands/twilight/)、[飞猫云](/brands/flycat/)、[快狸](/brands/kuaili/) |
| **B 级收录与历史研究** | #16 小明 Cloud 至 #34 边缘节点（共 19 家） | 聚焦跨期单位纠偏（365 天总量）、未入 manifest 截图核查及 2026-08-09 历史价格留档 | [小明 Cloud](/brands/xiaoming-cloud/)、[无忧链接](/brands/worryfree/)、[灵动云](/brands/lingdongcloud/) |

## 二、全库 34 家品牌评测核心论点与“劝退边界”导览 {{#all-34-theses}}

在阅读单篇品牌评测前，先看懂每家品牌**真正值得研究的主轴**与**需要警惕的不宜推荐条件**：

{chr(10).join(review_cards)}

## 三、深度评测阅读辅助工具 {{#review-tools}}
- 对各评测提到的事实有疑问：[前往 C-Trace 事实溯源台复制出处](/facts/)
- 需要检查某品牌是否支持您的设备软件：[前往 C-Check 兼容核查台](/check/)
- 想把 2–4 家入围品牌放进同一张对照表：[前往 C-Compare 横向比较台](/compare/)

## 四、品牌评测体系常见问题 (FAQ) {{#faq}}

""" + "\n\n".join(f"**Q{i}：{q['q']}**  \n{q['a']}" for i, q in enumerate(rev_faqs, 1))

write_md(
    "reviews/index.md",
    {
        "title": "34家机场品牌原创深度评测聚合（S/A/B分级与购买边界）｜查机场",
        "description": "汇总查机场 34 家机场品牌深度评测核心论点、S/A/B 分级标准、每家必核的“不宜直接推荐条件”与同类横向比对建议。",
        "h1": "机场品牌原创深度评测中心：从 S 级旗舰研究到全库决策导览",
        "breadcrumbTitle": "品牌评测",
        "schemaType": "CollectionPage",
        "datePublished": "2026-12-11",
        "dateModified": "2026-12-11",
        "faqItems": rev_faqs,
    },
    rev_body,
)
