#!/usr/bin/env python3
"""
Generate bespoke canonical brand archive pages for brands #02..#34 from data/*.json
(Brand #01 guangsuyun is hand-authored as S-tier flagship).
"""

import json
import os


def main():
    repo = "."
    data_dir = os.path.join(repo, "data")
    brands = json.load(open(os.path.join(data_dir, "brands.json"), encoding="utf-8"))
    plans = json.load(open(os.path.join(data_dir, "plans.json"), encoding="utf-8"))
    facts = json.load(open(os.path.join(data_dir, "facts.json"), encoding="utf-8"))
    questions = json.load(open(os.path.join(data_dir, "questions.json"), encoding="utf-8"))
    evidence = json.load(open(os.path.join(data_dir, "evidence.json"), encoding="utf-8"))
    conflicts = json.load(open(os.path.join(data_dir, "data-conflicts.json"), encoding="utf-8"))

    brands_by_slug = {b["slug"]: b for b in brands}

    bespoke_notes = {
        "huanqiuti": (
            "### 环球梯专项拆解：无 Hash 查询参数入口、HQ66 季付七折与续费真伪核验",
            [
                "**入口路由格式独特性**：与多数采用前端 Hash（`#/?code=`）分发的品牌不同，环球梯原始入口 `?code=9I4KRNPH` 采用纯 URL 查询参数直传推荐关系。若手动拼成 Hash 路由会导致邀请关系丢失，使用时应保持原始 URL 大小写与参数原貌。",
                "**季付及以上 7 折与 `HQ66` 验证方法**：原文记载 `HQ66` 与季付以上 7 折规则，但缺少常规月付/年付标准收银台截屏表。用户实操核验时，需在结账台依次切换季度与年度周期，确认 `HQ66` 是在折前基价还是已折周期价上扣减。",
                "**与其他 60GB 低价年付品牌的真实差异**：相较于协议未披露的榴莲云或保留双入口的云界线，环球梯明确写出 `IEPL` 与 `VLESS`，且只保留单一清晰入口；缺点是尚无 2026-08-11 同批 PNG 实测截图，本地宽带速度处于未实测状态。",
            ],
        ),
        "yunjiexian": (
            "### 云界线专项拆解：双入口原始保留原因、`yjx888` 使用边界与低预算决策",
            [
                "**为什么云界线特别标注“双入口资料”**：原始采集记录中留存了两条外观相近的入口描述，出于“不替品牌擅自二选一、不虚构官方主域”的数据治理原则，查机场将规范入口 `?code=aycnwNUi` 作为对外统一核对地址，同时提示用户在登录前向品牌公告栏二次确认最新防失联域名。",
                "**`yjx888` 优惠码与“5.6 元折算档”预算陷阱**：约 5.6 元/月对应的是年付折算均值，**不代表可以只掏 5.6 元试用一个月**；即便搭配 `yjx888` 季付以上 7 折，首次下单也应核实收银台展示的一次性应付总额，并留心 60GB/月在视频/AI 高频下载场景下是否捉襟见肘。",
                "**客户端兼容落地点**：档案记载支持自研端与第三方订阅及 `VLESS`，适合希望在电脑用 `Clash Verge Rev`、手机用 `v2rayNG`/`Shadowrocket` 统一管理的轻度读者，导入前建议用 [C-Check](/check/) 对照内核要求。",
            ],
        ),
        "shandianshu": (
            "### 闪电鼠专项拆解：`sd88` 优惠核算、`#/?code=` 入口及与大佬云的横向定位",
            [
                "**从 `sd88` 与季付七折推导真实试错门槛**：因为闪电鼠在原始清单中无多行全周期价格表（`rawPriceTableRows = 0`），仅知约 5.6 元/月（60GB）与 `sd88` 季付及以上优惠，理性做法是先进入其官网 `#/?code=rUE75iYh` 注册面板，查看是否存在按月试用的最小可支付档，确认本地延迟后再决定是否启用季付或年付折扣。",
                "**标准 Hash 入口与客户端核对流程**：闪电鼠档案列明 `IEPL / VLESS` 与第三方订阅，实操导入步骤与标准 Mihomo/sing-box 客户端一致——先在面板复制对应格式订阅，关闭系统代理冲突后再刷新节点列表。",
                "**横向定位（对比大佬云与神行加速）**：在同门梯队中，闪电鼠处于“普通收录 #26”位置（大佬云为“商业推荐 #05”），二者共享 60GB/5.6 元轻量起点，而需要翻倍流量（120GB）的用户则会自然外溢到神行加速。",
            ],
        ),
        "shenxing": (
            "### 神行加速专项拆解：120GB 翻倍配额、14 元折算与“新客 7 折不含续费”警示",
            [
                "**为何定位在 120GB/月而非 60GB 极简入门**：相比大佬云、闪电鼠、云界线、环球梯清一色 60GB/月（约 5.6 元折算），神行加速将轻量年付规格定为 **120GB/月（折合约 14 元/月）**。如果您每天常态观看 1080p 视频或频繁同步海外开发依赖，60GB 月末极易触发流量告警，此时 120GB 配额才是更有把握的底线。",
                "**`xs0077` 新客 7 折与“不确认续费同折”红线**：神行加速原始资料明确写了“仅说明新客优惠，不确认续费”。这意味着您第二年或下一周期续费时，实付账单极可能回归原价，预算测算（如前往 [年度预算计算器](/tools/budget/)）必须按无折原价做长期压力测试，切忌拿首单 7 折误算长期年化费用。",
                "**实付总价与月付档空白提示**：当前尚无官方收银台整表截图佐证神行加速的完整月付/年付金额，因此查机场严格禁止用 `14 × 12` 反推其官方一口价，一切实际支付额以注册页面实时显示为准。",
            ],
        ),
        "liulianyun": (
            "### 榴莲云专项拆解：唯一未披露协议栈的低价年付样本",
            [
                "**严禁从同类 5.6 元品牌跨站借用协议**：虽与大佬云、闪电鼠等共享 60GB/约 5.6 元年付摘要，但榴莲云原始记录只写了 `IEPL`，**未统一提供协议名称（未明确写 VLESS 或 Trojan）**。查机场绝不擅自帮其补写 `VLESS`；若您的终端仅支持特定协议（如旧版路由器仅支持 SS/Trojan），购买前必须先询问官方技术文档。",
                "**域名拼写核实备注**：原始录入入口呈现 `https://qwerty.liulianyunaff.com#/?code=hS5pvbfE`（主机名后直连 Hash 片段），展示时保持原档结构，同时提醒先核对最新控制台可达性。",
            ],
        ),
        "dalaoyun": (
            "### 大佬云专项拆解：#05 商业推荐位与 `dly888` 入门核验重点",
            [
                "**商业顺位与客观证据的清晰边界**：大佬云位于固定商业推荐序列第 05 位，核心定位是 `dly888` 优惠与约 5.6 元/月（60GB）低预算年付；但本站尚未取得大佬云的多行官网价表与实测图，因此所有数值均严格标注为原始摘要记录。",
                "**先查实付总额与客户端列表**：在控制台确认年付实际扣款金额及是否支持您常用的 `Clash Verge Rev` / `Shadowrocket` 后再行付款。",
            ],
        ),
    }

    for b in brands:
        slug = b["slug"]
        if slug == "guangsuyun":
            continue

        b_plans = [p for p in plans if p["brandId"] == slug]
        b_facts = [f for f in facts if f["entityId"] == slug]
        b_qas = [q for q in questions if slug in q["entityIds"] and q["category"] == "brand"]
        b_ev = [e for e in evidence if e["brandId"] == slug]
        b_confs = [c for c in conflicts if c["entityId"] == slug or b["name"] in c["brandName"]]

        tier_desc = (
            f"重点商业推荐序列第 {b['order']:02d} 位"
            if b["commercialTier"] == "featured"
            else ("历史研究归档（不纳入现行价格榜）" if b["isHistorical"] else f"品牌收录序列第 {b['order']:02d} 位")
        )

        # Build YAML-safe frontmatter strings
        title = b["seoTitle"] or f"{b['name']}机场评测与套餐档案｜查机场"
        desc = b["seoDescription"] or f"{b['name']}品牌档案、套餐价格、线路协议与客户端兼容核查。"
        h1 = b["seoH1"] or f"{b['name']}品牌档案与购买前核查：{b['researchFocus']}"

        def yaml_str(s: str) -> str:
            return json.dumps(s, ensure_ascii=False)

        lines = [
            "---",
            f"title: {yaml_str(title)}",
            f"description: {yaml_str(desc)}",
            f"h1: {yaml_str(h1)}",
            f"breadcrumbTitle: {yaml_str(b['name'])}",
            "schemaType: Article",
            f"datePublished: {'2026-08-09' if b['isHistorical'] else '2026-12-11'}",
            "dateModified: 2026-12-11",
        ]
        if b_qas:
            lines.append("faqItems:")
            for qa in b_qas:
                lines.append(f"  - q: {yaml_str(qa['question'])}")
                lines.append(f"    a: {yaml_str(qa['answer'])}")
        lines.append("---")
        lines.append("")
        lines.append(f"# {h1}")
        lines.append("")

        # Answer-First Block
        af_text = " ".join(b["answerFirst"]) if b["answerFirst"] else f"{b['name']}是查机场收录的网络订阅品牌，研究聚焦于{b['researchFocus']}。"
        lines.append(f"> **Answer-First 核心结论（{tier_desc}）：** {af_text}")
        lines.append("")
        lines.append(f'<BrandDossierPanel slug="{slug}" />')
        lines.append("")

        # Section 1: Brand Positioning & Operational Context
        lines.append(f"## 一、{b['name']}品牌定位与运营档案核查 {{#overview}}")
        lines.append("")
        if b["isHistorical"]:
            lines.append(
                f"{b['name']}（实体 ID：`{slug}`）在查机场归类为 **2026-08-09 历史研究档案**。"
                "现有记录中的套餐报价、推广入口与线路描述均来自历史快照留档，尚未取得近期的独立在售或运营确认。"
                "根据查机场数据治理规则，历史档案仅用于价格回溯、旧订阅权益核查与版本比较，**不纳入当前可用价格排行榜，亦不作为直接购买推荐**。"
            )
        else:
            founded_txt = f"资料记载自 {b['foundedYear']} 年起运营" if b["foundedYear"] else "原始档案未明确记载开业年份"
            lines.append(
                f"{b['name']}（实体 ID：`{slug}`）当前在查机场数据库中处于 `{tier_desc}`，核心研究主轴为 **{b['researchFocus']}**。"
                f"{founded_txt}，资料档案状态当前标记为 `{b['dataStatus']}` / `{b['verificationStatus']}`，"
                "即所有产品参数、线路宣称与入口链接均忠实反映收录资料与用户提供记录，尚未由本站执行连续性实测。"
            )
        lines.append("")
        if b["promoCode"]:
            lines.append(
                f"- **优惠码与活动记录**：档案登记优惠码 `{b['promoCode']}`。具体减免幅度、首单限制及可叠加周期需在品牌官方结算界面核对，查机场不自动假设所有套餐均享受折扣。"
            )
        else:
            lines.append("- **优惠码与活动记录**：原始档案未登记公开长期优惠码，实际活动以品牌控制台公告为准。")
        lines.append(
            f"- **支付方式记载**：{b['paymentMethods'] or '原始档案未完整说明支付渠道，购买前请核实是否支持常规在线支付或数字货币结算。'}"
        )
        lines.append("")

        # Section 2: Pricing & Billing Cycle Deep Analysis
        lines.append(f"## 二、套餐结构、计费周期与资金门槛解析 {{#pricing-analysis}}")
        lines.append("")
        if b_plans:
            has_table = any(p["isRawPriceTableRow"] for p in b_plans)
            if has_table:
                lines.append(
                    f"{b['name']}在原始价格表中共保留 **{len(b_plans)} 条** 含价格结构化记录。为了避免将“年付折合月价”误读为“可按月付款的入门价”，下表按原始计费周期拆解其可复算口径："
                )
            else:
                lines.append(
                    f"**口径特别提示**：{b['name']}在原始母档案中**未提供完整的多行套餐表格**（原始价格表行数为 0），仅在基础资料摘要中记录了参考价格。"
                    "查机场遵循严格数据准则，绝不反推未披露的年付总额或虚构其余档位："
                )
            lines.append("")
            for p in b_plans[:12]:
                cyc = p["billingCycleRaw"]
                if p.get("annualMonthlyEquivalentOnlyCny"):
                    lines.append(
                        f"- **{p['name']}**：{p['priceRaw']}，流量 {p['trafficRaw'] or '未知'}。由于缺少官方实付年费总额，仅保留折算参照，不纳入按实付金额排序的榜单。"
                    )
                else:
                    extras = []
                    if p.get("yearlyEquivalentMonthlyCny"):
                        extras.append(f"按 12 个月折合约 ¥{p['yearlyEquivalentMonthlyCny']}/月（实付仍须一次性支出 {p['priceRaw']}）")
                    if p.get("nominalPerGbCny"):
                        extras.append(f"名义流量单价约 ¥{p['nominalPerGbCny']}/GB")
                    if p.get("trafficGb") is None:
                        extras.append("原表该行缺失流量数值，已严格保留为 null")
                    extra_str = "；" + "，".join(extras) if extras else ""
                    lines.append(f"- **{p['name']}（{cyc}）**：{p['priceRaw']} · {p['trafficRaw'] or '流量待补'}（{p['trafficCycleRaw'] or '周期未知'}）{extra_str}。")
            if len(b_plans) > 12:
                lines.append(f"- *其余 {len(b_plans) - 12} 条多周期（季付/半年付/两年/三年付）记录已完整呈现于上方结构化套餐表中。*")
        else:
            lines.append(f"{b['name']}当前缺少完整可解析套餐行，仅保留基础事实记录供核查。")
        lines.append("")

        if b["priceCalcNotes"]:
            lines.append("### 可复算消费要点")
            for note in b["priceCalcNotes"]:
                lines.append(f"- {note}")
            lines.append("")

        # Section 3: Technical Architecture, Clients & Compatibility
        lines.append(f"## 三、线路协议资料与客户端兼容条件 {{#compatibility}}")
        lines.append("")
        lines.append(f"- **线路与协议资料**：{b['networkSummary'] or '档案未完整记录线路类型与协议栈，需在购买后核对节点说明。'}")
        lines.append(f"- **客户端与订阅条件**：{b['clientSummary'] or '未明确第三方订阅支持范围。'}")
        lines.append(
            f"- **AI 与流媒体记载**：{b['availabilitySummary'] or '未提供统一逐项测试，不作支持断言。'}"
        )
        lines.append("")
        if b["thirdPartySubStatus"] == "reported":
            lines.append(
                f"依据客户端库规则，{b['name']}档案记载支持第三方订阅或主流代理格式；但不同协议（如 `{' / '.join(b['protocolsReported']) or '常见代理协议'}`）"
                "对核心版本仍有要求，建议在 [C-Check 客户端兼容核查台](/check/) 选择您的系统与软件核对具体支持边界。"
            )
        elif b["thirdPartySubStatus"] == "conditional":
            lines.append(
                f"**兼容性重要提示**：{b['name']}的第三方订阅支持带有明确限制条件（例如仅限特定套餐或存在资料冲突），"
                "请勿假设所有档位都能直接导入 Clash 或 Shadowrocket。"
            )
        else:
            lines.append(
                f"**兼容性重要提示**：{b['name']}当前在原始档案中缺少明确的第三方订阅格式确认（或存在专有客户端绑定），"
                "在查机场中标记为“资料不足 / 未知（不等于不支持）”，购前请先向服务商确认是否提供标准 Clash / sing-box / URI 订阅。"
            )
        lines.append("")

        # Section 4: Evidence, Conflicts & Limitations
        lines.append(f"## 四、实测证据状态、已知冲突与使用局限 {{#conditions}}")
        lines.append("")
        if b_ev:
            lines.append(f"本站资料库为{b['name']}留存了 **{len(b_ev)} 份** 原始测试截图（详情见上方证据图集，当前状态 `review-required`）：")
            for ev in b_ev:
                lines.append(f"- `{ev['displayDate']}`（{ev['protocolDisplayed']} · {ev['toolFamily']}）：{ev['caption']}")
            lines.append("")
            lines.append(
                "**证据解读边界**：截图中的 0B 节点、高延迟节点或速度波动属于原始测试客观组成部分，本档案完整保留不作修饰；同时单日快照无法证明晚高峰长期稳定，亦不能反推未测试协议或 AI 解锁。"
            )
        else:
            lines.append(f"**原始测速与解锁状态**：{b['performanceRecord'] or '本站未收到或未执行该品牌的原始测速截图，已如实标记为尚未实测，绝不生成虚假测速报告或性能图表。'}")
        lines.append("")

        if b_confs:
            lines.append("### 档案冲突与核查特别记录（C-Trace）")
            for c in b_confs:
                lines.append(f"- **{c['topic']}**：{c['detail']} *（处理方式：{c['resolution']}）*")
            lines.append("")

        if b["limitsNote"]:
            lines.append(f"- **购买前必核限制**：{b['limitsNote']}。")
        lines.append("")

        if slug in bespoke_notes:
            b_title, b_bullets = bespoke_notes[slug]
            lines.append(b_title)
            lines.append("")
            for item in b_bullets:
                lines.append(f"- {item}")
            lines.append("")

        # Section 5: Comparable Brands & Scenarios
        lines.append(f"## 五、同类横向比较对象与购前核查清单 {{#scenarios}}")
        lines.append("")
        comp_links = []
        for cs in b["comparableBrands"]:
            if cs in brands_by_slug:
                cb = brands_by_slug[cs]
                comp_links.append(f"[{cb['name']}]({cb['canonicalUrl']})")
        if comp_links:
            lines.append(
                f"若您在同类价位或周期维度内进行横向比对，可前往 [C-Compare 品牌对比工作台](/compare/) 将{b['name']}与 {'、'.join(comp_links)} 并列核对实际付款金额、流量周期与设备限制。"
            )
        else:
            lines.append(f"可使用 [C-Compare 品牌对比工作台](/compare/) 将{b['name']}与同周期品牌进行客观字段对比。")
        lines.append("")
        aff_line = (
            f"原始登记入口 `{b['affiliateUrl']}` 尚未执行实时在线归属核验；"
            if b["affiliateUrl"]
            else "缺少有效推广入口；"
        )
        lines.append(
            f"1. **核对{b['name']}当前官网与推广入口**：{aff_line}含推广链接，通过链接注册可能为本站带来佣金。\n"
            f"2. **核对{b['name']}流量周期与倍率**：分清月度重置、全年一次性总额与特定高倍率节点规则。\n"
            f"3. **先短周期验证**：未见{b['name']}长期独立监控记录前，建议优先使用月付或最小可行门槛测试本地宽带环境。"
        )
        lines.append("")

        # Section 6: FAQ
        lines.append(f"## 六、{b['name']}常见问题 (AEO) {{#faq}}")
        lines.append("")
        if b_qas:
            for idx, qa in enumerate(b_qas, 1):
                lines.append(f"**Q{idx}：{qa['question']}**  ")
                lines.append(qa["answer"])
                lines.append("")

        out_dir = os.path.join(repo, "docs", "brands", slug)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "index.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    print(f"Generated {len(brands) - 1} brand canonical pages under docs/brands/.")


if __name__ == "__main__":
    main()
