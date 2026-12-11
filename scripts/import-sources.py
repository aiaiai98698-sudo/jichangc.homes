#!/usr/bin/env python3
"""
ChaJichang Unified Data Importer
Parses the 8+1 core source TXT files and 2 image evidence packs into structured JSON under data/
and copies read-only evidence images to docs/public/evidence/.
Usage:
  python3 scripts/import-sources.py \
    --brand-dir <path> \
    --speedtest-dir <path> \
    --guangsuyun-dir <path> \
    --repo-dir .
"""

import argparse
import hashlib
import json
import os
import re
import shutil
from datetime import datetime


def isolate_urls_from_cjk(txt: str) -> str:
    txt = txt.replace("https://https://", "`https://https://`")
    txt = re.sub(r"([\u4e00-\u9fff])(https?://)", r"\1 \2", txt)
    txt = re.sub(r"(`?https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+`?)([\u4e00-\u9fff。，；：！？、])", r"\1 \2", txt)
    return txt


def slugify_filename(name: str) -> str:
    mapping = {
        "SOGO云-节点测速实测.png": "sogoyun-speedtest-2026-08-11.png",
        "U1S1-节点测速实测.png": "u1s1-speedtest-2026-08-11.png",
        "二猫云-节点测速实测.png": "ermaoyun-speedtest-2026-08-11.png",
        "飞猫云-节点测速实测.png": "flycat-speedtest-2026-08-11.png",
        "光年梯-节点测速实测.png": "guangnianti-speedtest-2026-08-11.png",
        "光速云-节点测速实测.png": "guangsuyun-speedtest-2026-08-11.png",
        "极连云-节点测速实测.png": "jilianyun-speedtest-2026-08-11.png",
        "可信云-节点测速实测.png": "kexinyun-speedtest-2026-08-11.png",
        "快狸-节点测速实测.png": "kuaili-speedtest-2026-08-11.png",
        "灵猫网络-节点测速实测.png": "civetnet-speedtest-2026-08-11.png",
        "全球云-节点测速实测.png": "globalcloud-speedtest-2026-08-11.png",
        "速界-节点测速实测.png": "speedworld-speedtest-2026-08-11.png",
        "唯兔云-节点测速实测.png": "weitu-speedtest-2026-08-11.png",
        "星岛梦-节点测速实测.png": "xingdaomeng-speedtest-2026-08-11.png",
        "一翻云-节点测速实测.png": "yifanyun-speedtest-2026-08-11.png",
        "宇宙云-节点测速实测.png": "yuzoucloud-speedtest-2026-08-11.png",
        "无忧链接.jpg": "worryfree-speedtest-2026-07-18.jpg",
        "无忧链接2.jpg": "worryfree-unlock-2026-07-18.jpg",
        "photo_2026-08-19_12-13-01.jpg": "guangsuyun-ss-telecom-2026-08-19.jpg",
        "photo_2026-08-19_12-13-50.jpg": "guangsuyun-ss-cmcc-2026-08-19.jpg",
        "photo_2026-08-19_12-13-58.jpg": "guangsuyun-ss-unicom-2026-08-19.jpg",
        "photo_2026-08-19_12-18-40.jpg": "guangsuyun-vless-unlock-2026-08-19.jpg",
        "photo_2026-08-19_12-20-10.jpg": "guangsuyun-vless-speed-2026-08-19.jpg",
    }
    return mapping.get(name, name)


def brand_name_to_slug(name: str) -> str:
    m = {
        "光速云": "guangsuyun",
        "暮光加速": "twilight",
        "飞猫云": "flycat",
        "微风网络": "breezenet",
        "大佬云": "dalaoyun",
        "星岛梦": "xingdaomeng",
        "极连云": "jilianyun",
        "速界": "speedworld",
        "隐形人": "invisible",
        "U1S1": "u1s1",
        "唯兔云": "weitu",
        "光年梯": "guangnianti",
        "快狸": "kuaili",
        "二猫云": "ermaoyun",
        "Roxi": "roxi",
        "小明 Cloud": "xiaoming-cloud",
        "小明Cloud": "xiaoming-cloud",
        "无忧链接": "worryfree",
        "Firefly": "firefly",
        "宇宙云": "yuzoucloud",
        "灵猫网络": "civetnet",
        "一翻云": "yifanyun",
        "SOGO云": "sogoyun",
        "SOGO 云": "sogoyun",
        "可信云": "kexinyun",
        "闪跃": "flashleap",
        "全球云": "globalcloud",
        "闪电鼠": "shandianshu",
        "云界线": "yunjiexian",
        "榴莲云": "liulianyun",
        "神行加速": "shenxing",
        "环球梯": "huanqiuti",
        "梯子云": "tiziyun",
        "灵动云": "lingdongcloud",
        "浪网": "wavenet",
        "边缘节点": "edgenova",
    }
    return m.get(name.strip(), name.strip().lower())


def parse_amount(price_str: str):
    if not price_str:
        return None
    m = re.search(r"(\d+(?:\.\d+)?)", price_str.replace(",", ""))
    return float(m.group(1)) if m else None


def parse_traffic_gb(traffic_str: str):
    if not traffic_str:
        return None
    s = traffic_str.strip()
    m_tb = re.search(r"(\d+(?:\.\d+)?)\s*(?:TB|T)\b", s, re.I)
    if m_tb:
        return round(float(m_tb.group(1)) * 1024, 2)
    m_gb = re.search(r"(\d+(?:\.\d+)?)\s*(?:GB|G)\b", s, re.I)
    if m_gb:
        return float(m_gb.group(1))
    return None


def parse_billing_cycle(cycle_str: str) -> str:
    s = cycle_str.strip()
    if "两年" in s:
        return "biennial"
    if "三年" in s:
        return "triennial"
    if "半年" in s:
        return "semiannual"
    if "季" in s:
        return "quarterly"
    if "年" in s:
        return "yearly"
    if "一次" in s or "永久" in s or "不限" in s:
        return "one-time"
    if "月" in s:
        return "monthly"
    if "免费" in s:
        return "free"
    return "other"


def parse_brands(brand_dir: str):
    v22_path = os.path.join(brand_dir, "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt")
    with open(v22_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Parse index table (lines 38-76)
    index_map = {}
    for line in text.splitlines():
        if line.startswith("| ") and ("/brands/" in line):
            cols = [c.strip() for c in line.strip("|").split("|")]
            if len(cols) >= 6 and cols[0].isdigit():
                order = int(cols[0])
                name = cols[1]
                tier_label = cols[2]
                slug = cols[3].strip("`").strip("/").replace("brands/", "")
                orig_line = cols[4]
                focus = cols[5]
                index_map[order] = {
                    "order": order,
                    "name": name,
                    "tierLabel": tier_label,
                    "slug": slug,
                    "origLineRef": orig_line,
                    "researchFocus": focus,
                }

    main_part = text.split("## 附录")[0]
    brand_body = "## 01｜光速云" + main_part.split("## 01｜光速云")[1]
    sections = re.split(r"(?=^## (?:0[1-9]|[12]\d|3[0-4])｜)", brand_body, flags=re.M)
    sections = [s for s in sections if re.match(r"^## (?:0[1-9]|[12]\d|3[0-4])｜", s)]

    brands = []
    all_plans = []
    all_facts = []
    all_keywords = []
    all_questions = []
    all_affiliate_links = []
    raw_price_row_counter = 0

    for sec in sections:
        lines = sec.splitlines()
        header = lines[0]
        m_head = re.match(r"^## (\d{2})｜(.+?)\s*·\s*(.+)$", header)
        order = int(m_head.group(1))
        raw_name = m_head.group(2).strip()
        category_label = m_head.group(3).strip()

        idx_info = index_map.get(order, {})
        slug = idx_info.get("slug") or brand_name_to_slug(raw_name)

        # Entity status line
        status_line = next((l for l in lines[:8] if "**实体 ID：**" in l), "")
        is_historical = "历史档案" in status_line or order in (19, 32, 33, 34)
        commercial_tier = "primary" if order == 1 else ("featured" if order <= 15 else "listed")

        # Section A: SEO
        def extract_field(pattern, block):
            m = re.search(pattern, block, re.M)
            return m.group(1).strip() if m else ""

        sec_a = sec.split("### A.")[1].split("### B.")[0] if "### A." in sec and "### B." in sec else ""
        seo_title = extract_field(r"\*\*Title 候选：\*\*\s*(.+)$", sec_a).replace("{{SITE_NAME}}", "查机场")
        seo_h1 = extract_field(r"\*\*H1 候选：\*\*\s*(.+)$", sec_a)
        seo_desc = extract_field(r"\*\*Meta Description 候选：\*\*\s*(.+)$", sec_a)
        canon_url = f"/brands/{slug}/"

        # Section B: Answer-First
        sec_b = sec.split("### B.")[1].split("### C.")[0] if "### B." in sec and "### C." in sec else ""
        answer_first_paras = [l.strip() for l in sec_b.splitlines()[1:] if l.strip()]

        # Section C: GEO Facts
        sec_c = sec.split("### C.")[1].split("### D.")[0] if "### C." in sec and "### D." in sec else ""
        brand_facts = []
        for l in sec_c.splitlines():
            if l.strip().startswith("| `"):
                cols = [c.strip() for c in l.strip("|").split("|")]
                if len(cols) >= 4:
                    fid = cols[0].strip("`")
                    rel = cols[1].replace("**", "")
                    val = cols[2].replace("**", "")
                    st = cols[3].replace("**", "")
                    fact_obj = {
                        "factId": fid,
                        "entityId": slug,
                        "entityType": "brand",
                        "entityName": raw_name,
                        "attribute": rel,
                        "value": val,
                        "unit": None,
                        "applicablePlanIds": [],
                        "conditions": "详见对应档案适用范围及局限字段",
                        "sourceId": f"src-v22-{slug}",
                        "evidenceId": None,
                        "sourceType": "historical" if is_historical else ("vendor_reported" if "vendor_reported" in st else "user_supplied"),
                        "sourceDate": "2026-08-09" if is_historical else "2026-12-09",
                        "checkedAt": "2026-12-11",
                        "verificationStatus": "historical" if is_historical else ("conflict" if "冲突" in st else "pending"),
                        "temporalStatus": "historical" if is_historical else "current_archive",
                        "testStatus": "not_tested",
                        "limitations": "原始资料整理，未经独立实测与现行在售核验",
                        "publicPermission": "public_summary",
                        "rawStatus": st,
                        "canonicalUrl": canon_url,
                        "updatedAt": "2026-12-11",
                    }
                    brand_facts.append(fact_obj)
                    all_facts.append(fact_obj)

        # Section D: Keywords (24 groups)
        sec_d = sec.split("### D.")[1].split("### E.")[0] if "### D." in sec and "### E." in sec else ""
        brand_kws = []
        for l in sec_d.splitlines():
            if l.strip().startswith("|") and not l.strip().startswith("|---") and "搜索意图" not in l:
                cols = [c.strip() for c in l.strip("|").split("|")]
                if len(cols) >= 3:
                    intent = cols[0]
                    kw_list = [k.strip() for k in re.split(r"[、,，]", cols[1]) if k.strip()]
                    anchor = cols[2].strip("`")
                    for kw in kw_list:
                        kw_obj = {
                            "keyword": kw,
                            "source": "brand-list-v2.2",
                            "researchedAt": "2026-12-11",
                            "language": "zh-CN",
                            "region": "CN/Global",
                            "searchIntent": intent,
                            "priority": "P1" if order == 1 else "P2",
                            "audience": "机场套餐及品牌查询用户",
                            "decisionStage": "research",
                            "entityIds": [slug],
                            "cluster": "brand-archive",
                            "canonicalUrl": canon_url,
                            "sectionAnchor": anchor if anchor.startswith("#") else "",
                            "pageType": "brand-detail",
                            "contentGap": "待上线后结合真实GSC/Bing数据补充",
                            "searchVolume": None,
                            "status": "mapped",
                            "updatedAt": "2026-12-11",
                        }
                        brand_kws.append(kw_obj)
                        all_keywords.append(kw_obj)

        # Section E: Price calc notes
        sec_e = sec.split("### E.")[1].split("### F.")[0] if "### E." in sec and "### F." in sec else ""
        price_notes = [l.strip("- ").strip() for l in sec_e.splitlines() if l.strip().startswith("- ")]

        # Section F: 6 AEO Questions
        sec_f = sec.split("### F.")[1].split("### G.")[0] if "### F." in sec and "### G." in sec else ""
        brand_qa = []
        qa_matches = re.findall(r"\*\*Q(\d+)\.\s*(.+?)\*\*\s*\n([^\n*]+(?:\n(?!\*\*Q)[^\n]+)*)", sec_f)
        for qn, qt, qa_ans in qa_matches:
            q_obj = {
                "questionId": f"q-{slug}-{qn}",
                "question": qt.strip(),
                "answer": qa_ans.strip(),
                "category": "brand",
                "entityIds": [slug],
                "canonicalUrl": canon_url,
                "sectionAnchor": "#faq",
                "status": "published",
                "updatedAt": "2026-12-11",
            }
            brand_qa.append(q_obj)
            all_questions.append(q_obj)

        # Section G: Editorial expansion
        sec_g = sec.split("### G.")[1].split("### H.")[0] if "### G." in sec and "### H." in sec else ""
        comparable_brands = []
        m_comp = re.search(r"\*\*横向研究：\*\*\s*([^\n。]+)", sec_g)
        if m_comp:
            for cand in re.split(r"[、,，]", m_comp.group(1)):
                c = cand.strip()
                if c and brand_name_to_slug(c) != c.lower():
                    comparable_brands.append(brand_name_to_slug(c))

        # Section H: Original Archive
        sec_h = sec.split("### H.")[1] if "### H." in sec else ""
        raw_links = re.findall(r"(?:注册链接|官网|入口)[^\n]*?(https?://[^\s`\)\n]+)", sec_h)
        # Also detect kuaili duplicate https://https://
        dup_link_m = re.search(r"https?://https?://[^\s`\n]+", sec_h)
        primary_link = raw_links[0] if raw_links else ""
        offer_fact_val = next((f["value"] for f in brand_facts if f["factId"].endswith("-offer")), "")
        promo_blob = offer_fact_val + "\n" + sec_h
        m_cand = re.search(r"优惠码候选[：:]\s*([A-Za-z0-9_-]+)[、,/]\s*([A-Za-z0-9_-]+)", promo_blob)
        m_two = re.search(r"优惠码[：:]\s*`?([A-Za-z0-9_-]+)`?[^。\n]*优惠码\s*`?([A-Za-z0-9_-]+)`?", promo_blob)
        m_one = re.search(r"(?:优惠码|邀请码)\s*[：: ]?\s*`?([A-Za-z0-9_-]+)`?", offer_fact_val) or re.search(r"(?:优惠码|邀请码)[：:]\s*`?([A-Za-z0-9_-]+)`?", sec_h)
        promo_code = None
        if m_cand:
            promo_code = f"{m_cand.group(1)} / {m_cand.group(2)}"
        elif m_two:
            promo_code = f"{m_two.group(1)} / {m_two.group(2)}"
        elif m_one:
            cand = m_one.group(1)
            if cand not in ("未提供", "无", "暂无"):
                promo_code = cand

        founded_m = re.search(r"(\d{4})\s*年(?:开始)?(?:运营|开业)", sec_h)
        founded_year = int(founded_m.group(1)) if founded_m else None

        pay_m = re.search(r"支付方式[^：:]*[：:]\s*([^\n]+)", sec_h)
        payment_methods = pay_m.group(1).strip() if pay_m else None

        # Parse table price rows in Section H
        brand_plans = []
        for l in sec_h.splitlines():
            ls = l.strip()
            if ls.startswith("|") and not ls.startswith("|---") and not any(hdr in ls for hdr in ["套餐名称", "地区 |", "计费方式", "字段 |"]):
                if re.search(r"[¥￥$]|\d+\s*元", ls):
                    raw_price_row_counter += 1
                    cols = [c.strip() for c in ls.strip("|").split("|")]
                    # Handle malformed rows like 灵动云·至尊私人定制 (4 cols) or 浪网 入门 (4 cols)
                    plan_name = cols[0] if len(cols) > 0 else ""
                    cycle_raw = cols[1] if len(cols) > 1 else ""
                    price_raw = cols[2] if len(cols) > 2 else ""
                    traffic_raw = ""
                    traffic_cycle_raw = ""
                    if len(cols) == 5:
                        traffic_raw = cols[3]
                        traffic_cycle_raw = cols[4]
                    elif len(cols) == 4:
                        # Check if cols[3] is cycle like "每月"
                        if cols[3] in ("每月", "一次性", "每年"):
                            traffic_raw = ""
                            traffic_cycle_raw = cols[3]
                        else:
                            traffic_raw = cols[3]
                    amount = parse_amount(price_raw)
                    traffic_gb = parse_traffic_gb(traffic_raw)
                    b_cycle = parse_billing_cycle(cycle_raw)
                    plan_id = f"{slug}-p{len(brand_plans)+1:02d}"
                    plan_obj = {
                        "planId": plan_id,
                        "brandId": slug,
                        "brandName": raw_name,
                        "name": plan_name,
                        "billingCycleRaw": cycle_raw,
                        "billingCycle": b_cycle,
                        "priceRaw": price_raw,
                        "priceCny": amount,
                        "currency": "CNY" if ("¥" in price_raw or "￥" in price_raw or "元" in price_raw) else "UNKNOWN",
                        "trafficRaw": traffic_raw if traffic_raw else None,
                        "trafficGb": traffic_gb,
                        "trafficCycleRaw": traffic_cycle_raw if traffic_cycle_raw else None,
                        "isRawPriceTableRow": True,
                        "rawPriceRowIndex": raw_price_row_counter,
                        "isHistorical": is_historical,
                        "saleStatus": "historical" if is_historical else "unverified_catalog",
                        "sourceType": "historical" if is_historical else "user_supplied",
                        "observedAt": "2026-08-09" if is_historical else "2026-12-09",
                        "nominalPerGbCny": round(amount / traffic_gb, 3) if (amount and traffic_gb and b_cycle == "monthly") else (
                            round(amount / (traffic_gb * 12), 3) if (amount and traffic_gb and b_cycle == "yearly" and "每月" in traffic_cycle_raw) else (
                                round(amount / traffic_gb, 3) if (amount and traffic_gb and b_cycle == "one-time") else None
                            )
                        ),
                        "yearlyEquivalentMonthlyCny": round(amount / 12, 2) if (amount and b_cycle == "yearly") else None,
                    }
                    brand_plans.append(plan_obj)
                    all_plans.append(plan_obj)

        # For the 12 brands with 0 table rows in H, extract their structured summary plan (clearly marked isRawPriceTableRow=False)
        if len(brand_plans) == 0:
            base_m = re.search(r"\*\*基础数据\*\*[：:]\s*([^\n]+)", sec_h)
            base_str = base_m.group(1) if base_m else ""
            amt = None
            b_cyc = "unknown"
            t_gb = None
            t_raw = None
            p_raw = None
            if "年付约" in base_str or "¥96/年" in sec_h:
                m_yr_eq = re.search(r"年付约\s*([\d.]+)\s*元/月\s*(\d+(?:\.\d+)?)\s*(GB|G)", base_str)
                if m_yr_eq:
                    amt = float(m_yr_eq.group(1))
                    b_cyc = "yearly_monthly_equivalent_only"
                    p_raw = f"年付折合约{m_yr_eq.group(1)}元/月（实际年付总价未知）"
                    t_raw = f"{m_yr_eq.group(2)}{m_yr_eq.group(3)}/月"
                    t_gb = float(m_yr_eq.group(2))
                elif "¥96/年" in sec_h:
                    amt = 96.0
                    b_cyc = "yearly"
                    p_raw = "¥96/年"
                    t_raw = None
                    t_gb = None
            else:
                m_mo = re.search(r"([\d.]+)\s*元/月\s*(\d+(?:\.\d+)?)\s*(GB|G)", base_str)
                if m_mo:
                    amt = float(m_mo.group(1))
                    b_cyc = "monthly"
                    p_raw = f"¥{m_mo.group(1)}/月"
                    t_raw = f"{m_mo.group(2)}{m_mo.group(3)}/月"
                    t_gb = float(m_mo.group(2))
            if p_raw or is_historical:
                plan_obj = {
                    "planId": f"{slug}-p01",
                    "brandId": slug,
                    "brandName": raw_name,
                    "name": f"{raw_name}·基础资料档",
                    "billingCycleRaw": "年付折算(总价未知)" if b_cyc == "yearly_monthly_equivalent_only" else ("年付" if b_cyc == "yearly" else "月付"),
                    "billingCycle": b_cyc,
                    "priceRaw": p_raw or "待补",
                    "priceCny": amt if b_cyc != "yearly_monthly_equivalent_only" else None,
                    "annualMonthlyEquivalentOnlyCny": amt if b_cyc == "yearly_monthly_equivalent_only" else None,
                    "currency": "CNY",
                    "trafficRaw": t_raw,
                    "trafficGb": t_gb,
                    "trafficCycleRaw": "每月" if t_raw else None,
                    "isRawPriceTableRow": False,
                    "rawPriceRowIndex": None,
                    "isHistorical": is_historical,
                    "saleStatus": "historical" if is_historical else "summary_only_unverified",
                    "sourceType": "historical" if is_historical else "user_supplied",
                    "observedAt": "2026-08-09" if is_historical else "2026-12-09",
                    "nominalPerGbCny": round(amt / t_gb, 3) if (amt and t_gb and b_cyc == "monthly") else None,
                    "yearlyEquivalentMonthlyCny": amt if b_cyc == "yearly_monthly_equivalent_only" else (round(amt / 12, 2) if (amt and b_cyc == "yearly") else None),
                }
                brand_plans.append(plan_obj)
                all_plans.append(plan_obj)

        # Extract key technical strings from Section C facts for clean indexing
        net_fact = next((f["value"] for f in brand_facts if "线路" in f["attribute"]), "")
        cli_fact = next((f["value"] for f in brand_facts if "客户端" in f["attribute"]), "")
        avail_fact = next((f["value"] for f in brand_facts if "流媒体" in f["attribute"]), "")
        perf_fact = next((f["value"] for f in brand_facts if "性能" in f["attribute"]), "")
        limits_fact = next((f["value"] for f in brand_facts if "限制" in f["attribute"]), "")

        # Extract protocols & routes tags accurately from reported text
        routes = []
        for rt in ["IEPL", "IPLC", "BGP", "中转", "直连", "CN2"]:
            if rt in net_fact or rt in sec_h:
                routes.append(rt)
        protocols = []
        for pr in ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "Hysteria2", "AnyTLS", "SSR"]:
            if re.search(re.escape(pr), net_fact + " " + sec_h, re.I):
                protocols.append("Hysteria 2" if pr == "Hysteria2" else pr)

        # Client support metadata
        has_proprietary_client = ("自研客户端" in cli_fact or "专属客户端" in cli_fact or "定制客户端" in cli_fact or "自研" in sec_h)
        has_clash_sub = ("Clash" in cli_fact or "Clash" in sec_h or "第三方订阅" in cli_fact or "通用订阅" in cli_fact)
        if "具体第三方订阅未确认" in cli_fact or "第三方订阅未知" in cli_fact or "未知" in cli_fact:
            third_party_status = "unknown"
        elif "仅限一次性" in cli_fact or "仅一次性" in sec_h:
            third_party_status = "conditional"
        elif has_clash_sub:
            third_party_status = "reported"
        else:
            third_party_status = "unknown"

        affiliate_entry = {
            "brandId": slug,
            "brandName": raw_name,
            "order": order,
            "commercialTier": commercial_tier,
            "url": primary_link,
            "rawUrlsFound": raw_links + ([dup_link_m.group(0)] if dup_link_m else []),
            "promoCode": promo_code,
            "isHistorical": is_historical,
            "ctaEnabled": not is_historical and bool(primary_link),
            "verificationStatus": "pending",
            "disclosure": "含推广链接，通过链接注册可能为本站带来佣金。",
        }
        all_affiliate_links.append(affiliate_entry)

        # Select fixed showcase plans (4 for guangsuyun per V31.0 16.2, up to 4 for others: monthly -> yearly -> one-time)
        if slug == "guangsuyun":
            fixed_names = ["光速云·极速版", "光速云·量子版", "光速云·轻量版", "光速云·致敬斯诺克147永久套餐"]
            fixed_plans = [next((p for p in brand_plans if p["name"] == fn), None) for fn in fixed_names]
            fixed_plans = [p for p in fixed_plans if p]
        else:
            monthly_p = [p for p in brand_plans if p["billingCycle"] == "monthly"][:2]
            yearly_p = [p for p in brand_plans if p["billingCycle"] in ("yearly", "yearly_monthly_equivalent_only")][:1]
            onetime_p = [p for p in brand_plans if p["billingCycle"] == "one-time"][:1]
            fixed_plans = (monthly_p + yearly_p + onetime_p)[:4]
            if not fixed_plans:
                fixed_plans = brand_plans[:4]

        brands.append({
            "brandId": slug,
            "slug": slug,
            "order": order,
            "name": raw_name,
            "commercialTier": commercial_tier,
            "categoryLabel": category_label,
            "isHistorical": is_historical,
            "foundedYear": founded_year,
            "promoCode": promo_code,
            "paymentMethods": payment_methods,
            "affiliateUrl": primary_link,
            "ctaEnabled": not is_historical and bool(primary_link),
            "researchFocus": idx_info.get("researchFocus", ""),
            "seoTitle": seo_title,
            "seoH1": seo_h1,
            "seoDescription": seo_desc,
            "canonicalUrl": canon_url,
            "answerFirst": answer_first_paras,
            "networkSummary": net_fact,
            "clientSummary": cli_fact,
            "availabilitySummary": avail_fact,
            "performanceRecord": perf_fact,
            "limitsNote": limits_fact,
            "routesReported": routes,
            "protocolsReported": list(dict.fromkeys(protocols)),
            "hasProprietaryClient": has_proprietary_client,
            "thirdPartySubStatus": third_party_status,
            "comparableBrands": comparable_brands,
            "priceCalcNotes": price_notes,
            "planCount": len(brand_plans),
            "rawPriceTableRows": sum(1 for p in brand_plans if p["isRawPriceTableRow"]),
            "fixedShowcasePlanIds": [p["planId"] for p in fixed_plans],
            "sourceFile": "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt",
            "factCount": len(brand_facts),
            "keywordCount": len(brand_kws),
            "questionCount": len(brand_qa),
            "dataStatus": "historical" if is_historical else "user_supplied",
            "verificationStatus": "historical" if is_historical else "pending",
        })

    return brands, all_plans, all_facts, all_keywords, all_questions, all_affiliate_links, raw_price_row_counter


def parse_clients(brand_dir: str):
    path = os.path.join(brand_dir, "通用机场代理客户端大全与SEO_GEO_AEO知识库_V2.0.txt")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    blocks = re.split(r"(?=^={10,}\n04\.\d{2}｜)", text, flags=re.M)
    clients = []
    kws = []
    qas = []
    for b in blocks:
        m = re.search(r"^04\.(\d{2})｜(.+)$", b, re.M)
        if not m:
            continue
        idx = int(m.group(1))
        name = m.group(2).strip()
        def gf(label):
            mm = re.search(rf"^{re.escape(label)}[：:]\s*(.+)$", b, re.M)
            return mm.group(1).strip() if mm else ""
        cid = gf("客户端ID")
        platforms = [p.strip() for p in re.split(r"[、,，]", gf("平台范围")) if p.strip()]
        official = gf("官方项目/产品入口")
        checked_at = gf("资料检查")
        facts_update = gf("功能事实与更新")
        focus = gf("独立研究方向")
        answer_first = gf("Answer-First介绍")
        seo_title = gf("SEO Title")
        seo_h1 = gf("H1")
        seo_desc = gf("Meta Description")
        kw_raw = gf("搜索关键词（12组候选）")
        kw_list = [k.strip() for k in kw_raw.split("；") if k.strip()]
        for kw in kw_list:
            kws.append({
                "keyword": kw,
                "source": "clients-v2.0",
                "researchedAt": "2026-12-11",
                "searchIntent": "软件导航/教程/兼容性",
                "priority": "P3",
                "entityIds": [cid],
                "cluster": "clients",
                "canonicalUrl": "/clients/",
                "sectionAnchor": f"#{cid}",
                "status": "mapped",
            })
        for qi in ["一", "二", "三"]:
            qm = re.search(rf"^AEO问答{qi}[：:]\s*(.+)\n答[：:]\s*(.+)$", b, re.M)
            if qm:
                qas.append({
                    "questionId": f"q-{cid}-{qi}",
                    "question": qm.group(1).strip(),
                    "answer": qm.group(2).strip(),
                    "category": "client",
                    "entityIds": [cid],
                    "canonicalUrl": "/clients/",
                    "sectionAnchor": f"#{cid}",
                    "status": "published",
                    "updatedAt": "2026-12-11",
                })
        # Extract cores & protocols mentioned
        cores = []
        for c in ["Mihomo", "ClashMeta", "Clash", "Xray", "sing-box", "Surge", "Quantumult"]:
            if re.search(c, facts_update + " " + focus, re.I):
                cores.append(c)
        protocols = []
        for p in ["VLESS", "VMess", "Shadowsocks", "SSR", "Trojan", "Hysteria 2", "Hysteria", "SOCKS", "HTTP"]:
            if re.search(p, facts_update + " " + focus + " " + b, re.I):
                protocols.append(p)
        clients.append({
            "clientId": cid,
            "order": idx,
            "name": name,
            "platforms": platforms,
            "officialUrl": official,
            "checkedAt": "2026-12-09",
            "checkedNote": checked_at,
            "summary": facts_update,
            "researchFocus": focus,
            "answerFirst": answer_first,
            "cores": list(dict.fromkeys(cores)),
            "protocols": list(dict.fromkeys(protocols)),
            "seoTitle": seo_title,
            "seoH1": seo_h1,
            "seoDescription": seo_desc,
            "canonicalUrl": "/clients/",
            "anchor": f"#{cid}",
            "maintenanceStatus": "archived_note" if ("归档" in facts_update or "维护资源有限" in facts_update or "历史" in focus) else "active_source_checked",
        })
    return clients, kws, qas


def parse_ai_tools(brand_dir: str):
    path = os.path.join(brand_dir, "通用AI工具大全与SEO_GEO_AEO知识库_V1.0.txt")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    blocks = re.split(r"(?=^===== AI-\d{3}｜)", text, flags=re.M)
    tools = []
    kws = []
    qas = []
    for b in blocks:
        m = re.match(r"^===== AI-(\d{3})｜(.+?) =====", b)
        if not m:
            continue
        idx = int(m.group(1))
        name = m.group(2).strip()
        def gf(label):
            mm = re.search(rf"^{re.escape(label)}[：:]\s*(.+)$", b, re.M)
            return mm.group(1).strip() if mm else ""
        cat = gf("分类")
        eid = gf("实体ID")
        provider = gf("提供方")
        entry = gf("入口")
        status = gf("状态")
        sources = [s.strip() for s in gf("来源").split(";") if s.strip()]
        desc = gf("Description")
        answer_first = gf("B｜Answer-First原创介绍")
        if not answer_first:
            mm = re.search(r"B｜Answer-First原创介绍\n(.+)", b)
            answer_first = mm.group(1).strip() if mm else ""
        limits = gf("实际限制")
        kw_raw = gf("关键词候选（12组）")
        for kw in [k.strip() for k in re.split(r"[、,，；]", kw_raw) if k.strip()]:
            kws.append({
                "keyword": kw,
                "source": "ai-tools-v1.0",
                "researchedAt": "2026-12-11",
                "searchIntent": "AI工具导航/使用条件",
                "priority": "P4",
                "entityIds": [eid],
                "cluster": "ai-tools",
                "canonicalUrl": "/ai/",
                "sectionAnchor": f"#{eid}",
                "status": "mapped",
            })
        for qi in ["1", "2", "3"]:
            qm = re.search(rf"^Q{qi}[：:]\s*(.+)\nA[：:]\s*(.+)$", b, re.M)
            if qm:
                qas.append({
                    "questionId": f"q-{eid}-{qi}",
                    "question": qm.group(1).strip(),
                    "answer": qm.group(2).strip(),
                    "category": "ai-tool",
                    "entityIds": [eid],
                    "canonicalUrl": "/ai/",
                    "sectionAnchor": f"#{eid}",
                    "status": "published",
                    "updatedAt": "2026-12-11",
                })
        tools.append({
            "toolId": eid,
            "rawCode": f"AI-{idx:03d}",
            "order": idx,
            "name": name,
            "category": cat,
            "provider": provider,
            "officialUrl": entry,
            "status": "historical" if "历史" in status or "停止" in status else ("verified_docs" if "官方资料支持" in status else "candidate"),
            "statusNote": status,
            "sources": sources,
            "answerFirst": answer_first or desc,
            "limitations": limits,
            "canonicalUrl": "/ai/",
            "anchor": f"#{eid}",
            "checkedAt": "2026-12-09",
        })
    return tools, kws, qas


def parse_resources(brand_dir: str):
    path = os.path.join(brand_dir, "通用免费资源分享大全与SEO_GEO_AEO知识库_V1.0.txt")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    blocks = re.split(r"(?=^### FR-\d{3}｜)", text, flags=re.M)
    resources = []
    kws = []
    qas = []
    for b in blocks:
        first_line = b.splitlines()[0] if b.splitlines() else ""
        m = re.match(r"^### FR-(\d{3})｜(.+)$", first_line)
        if not m:
            continue
        idx = int(m.group(1))
        name = m.group(2).strip()
        # Line 2 has 资源ID：xxx；提供方：yyy；所属分类：zzz；访问平台：ppp。
        meta_line = b.splitlines()[1] if len(b.splitlines()) > 1 else ""
        def gmeta(key):
            mm = re.search(rf"{re.escape(key)}[：:]\s*([^；。\n]+)", meta_line)
            return mm.group(1).strip() if mm else ""
        rid = gmeta("资源ID")
        provider = gmeta("提供方")
        cat = gmeta("所属分类")
        platform = gmeta("访问平台")
        def gf(label):
            mm = re.search(rf"^{re.escape(label)}[：:]\s*(.+)$", b, re.M)
            return mm.group(1).strip() if mm else ""
        official = gf("官方入口")
        check_state = gf("资料核验状态")
        free_type = gf("免费类型")
        answer_first = gf("Answer-First介绍")
        limits = gf("使用条件与限制")
        kw_raw = gf("SEO候选词（不代表实际搜索量）")
        for kw in [k.strip() for k in kw_raw.split("；") if k.strip()]:
            kws.append({
                "keyword": kw,
                "source": "free-resources-v1.0",
                "researchedAt": "2026-12-11",
                "searchIntent": "免费资源/许可核查",
                "priority": "P5",
                "entityIds": [rid],
                "cluster": "resources",
                "canonicalUrl": "/resources/",
                "sectionAnchor": f"#{rid}",
                "status": "mapped",
            })
        for qi in ["1", "2", "3"]:
            qm = re.search(rf"^AEO Q{qi}[：:]\s*(.+)\nA{qi}[：:]\s*(.+)$", b, re.M)
            if qm:
                qas.append({
                    "questionId": f"q-fr-{rid}-{qi}",
                    "question": qm.group(1).strip(),
                    "answer": qm.group(2).strip(),
                    "category": "resource",
                    "entityIds": [rid],
                    "canonicalUrl": "/resources/",
                    "sectionAnchor": f"#{rid}",
                    "status": "published",
                    "updatedAt": "2026-12-11",
                })
        resources.append({
            "resourceId": rid,
            "rawCode": f"FR-{idx:03d}",
            "order": idx,
            "name": name,
            "provider": provider,
            "category": cat,
            "platform": platform,
            "officialUrl": official,
            "freeType": free_type,
            "sourceStatus": "verified_docs" if "正文已查阅" in check_state else ("entry_visited" if "入口已访问" in check_state else "candidate"),
            "statusNote": check_state,
            "answerFirst": answer_first,
            "limitations": limits,
            "canonicalUrl": "/resources/",
            "anchor": f"#{rid}",
            "checkedAt": "2026-12-09",
        })
    return resources, kws, qas


def parse_short_drama(brand_dir: str, ai_tools, free_resources):
    path = os.path.join(brand_dir, "通用AI短剧与AI漫剧制作大全及SEO_GEO_AEO知识库 V1.0.txt")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    # Cross-library dedup map (normalized name first to avoid chatgpt.com collision between ChatGPT and ChatGPT Image)
    ai_by_name = {t["name"].split("（")[0].strip().lower(): t["toolId"] for t in ai_tools}
    ai_by_url = {}
    for t in ai_tools:
        u = t["officialUrl"].rstrip("/").lower()
        if u and u not in ai_by_url:
            ai_by_url[u] = t["toolId"]
    fr_by_url = {r["officialUrl"].rstrip("/").lower(): r["resourceId"] for r in free_resources if r["officialUrl"]}

    blocks = re.split(r"(?=^={10,}\nSD-\d{3}｜)", text, flags=re.M)
    sd_tools = []
    kws = []
    qas = []
    dedup_records = []

    for b in blocks:
        m = re.search(r"^SD-(\d{3})｜(.+)$", b, re.M)
        if not m:
            continue
        idx = int(m.group(1))
        name = m.group(2).strip()
        def gf(label):
            mm = re.search(rf"^{re.escape(label)}[：:]\s*(.+)$", b, re.M)
            return mm.group(1).strip() if mm else ""
        raw_eid = gf("实体ID").split("（")[0].strip()
        cat_line = gf("分类")
        cat = cat_line.split("；")[0].strip()
        prod_type = ""
        m_pt = re.search(r"产品类型[：:]\s*(.+)$", cat_line)
        if m_pt:
            prod_type = m_pt.group(1).strip()
        official = gf("官方或候选入口")
        state_line = gf("资料状态")
        core_role = gf("核心定位")
        limits = gf("使用条件与限制")
        kw_raw = gf("关键词候选（12组）")
        for kw in [k.strip() for k in kw_raw.split("；") if k.strip()]:
            kws.append({
                "keyword": kw,
                "source": "short-drama-v1.0",
                "researchedAt": "2026-12-11",
                "searchIntent": "AI短剧制作/工具",
                "priority": "P4",
                "entityIds": [raw_eid],
                "cluster": "short-drama",
                "canonicalUrl": "/ai/short-drama/",
                "sectionAnchor": f"#{raw_eid}",
                "status": "mapped",
            })
        for qi in ["1", "2", "3"]:
            qm = re.search(rf"^AEO Q{qi}[：:]\s*(.+)\nA{qi}[：:]\s*(.+)$", b, re.M)
            if qm:
                qas.append({
                    "questionId": f"q-{raw_eid}-{qi}",
                    "question": qm.group(1).strip(),
                    "answer": qm.group(2).strip(),
                    "category": "short-drama-tool",
                    "entityIds": [raw_eid],
                    "canonicalUrl": "/ai/short-drama/",
                    "sectionAnchor": f"#{raw_eid}",
                    "status": "published",
                    "updatedAt": "2026-12-11",
                })

        # Dedup check: NEVER merge Seedance with 即梦, Veo with Flow, CapCut with 剪映!
        norm_url = official.rstrip("/").lower()
        norm_name = name.lower()
        existing_ai_id = None
        existing_fr_id = None
        if norm_name not in ("seedance", "capcut", "google flow / veo"):
            existing_ai_id = ai_by_name.get(norm_name) or ai_by_url.get(norm_url)
        if norm_name == "canva":
            existing_ai_id = "ai-canva-ai"
        if norm_name == "可灵ai kling":
            existing_ai_id = "ai-kling-ai"
        if norm_name == "audacity":
            existing_fr_id = fr_by_url.get(norm_url) or "audacity"
        if norm_name == "runway":
            existing_ai_id = "ai-runway"

        existing_canon = "/ai/" if existing_ai_id else ("/resources/" if existing_fr_id else None)
        if existing_ai_id or existing_fr_id:
            dedup_records.append({
                "shortDramaId": raw_eid,
                "name": name,
                "reusedPrimaryId": existing_ai_id or existing_fr_id,
                "sourceLibrary": "ai-tools" if existing_ai_id else "free-resources",
                "canonicalUrl": existing_canon,
                "rule": "同实体复用主ID及规范URL，短剧专题作为垂直角色关系链接",
            })

        source_status = "verified_docs" if state_line.startswith("正文") else ("entry_visited" if state_line.startswith("入口") else "candidate")
        sd_tools.append({
            "toolId": raw_eid,
            "rawCode": f"SD-{idx:03d}",
            "order": idx,
            "name": name,
            "category": cat,
            "productType": prod_type,
            "officialUrl": official,
            "sourceStatus": source_status,
            "testStatus": "not_tested",
            "existingEntityId": existing_ai_id or existing_fr_id,
            "existingCanonicalUrl": existing_canon,
            "shortDramaRole": core_role,
            "limitations": limits,
            "canonicalUrl": "/ai/short-drama/",
            "anchor": f"#{raw_eid}",
            "checkedAt": "2026-12-11",
        })

    # Parse 20 Special Q&As in section 15
    sec15 = text.split("15｜专题级AEO问答")[1].split("16｜网站实施")[0]
    special_qas = []
    for qm in re.finditer(r"^(Q\d{2})\s+(.+?)A[：:]\s*(.+)$", sec15, re.M):
        special_qas.append({
            "questionId": f"q-sd-special-{qm.group(1).lower()}",
            "question": qm.group(2).strip(),
            "answer": qm.group(3).strip(),
            "category": "short-drama-special",
            "entityIds": ["short-drama"],
            "canonicalUrl": "/ai/short-drama/",
            "sectionAnchor": "#faq",
            "status": "published",
            "updatedAt": "2026-12-11",
        })

    return sd_tools, kws, qas, special_qas, dedup_records


def process_evidence(speedtest_dir: str, guangsuyun_dir: str, repo_dir: str):
    out_img_dir = os.path.join(repo_dir, "docs", "public", "evidence")
    os.makedirs(out_img_dir, exist_ok=True)

    manifest_path = os.path.join(speedtest_dir, "speedtest-manifest.json")
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    evidence = []
    for asset in manifest["assets"]:
        src = os.path.join(speedtest_dir, asset["file"])
        dest_name = slugify_filename(asset["file"])
        dest = os.path.join(out_img_dir, dest_name)
        if os.path.exists(src):
            shutil.copy2(src, dest)
        slug = brand_name_to_slug(asset["brand"])
        evidence.append({
            "evidenceId": f"ev-{slug}-2026-08-11",
            "brandId": slug,
            "brandName": asset["brand"],
            "batchId": manifest["batchId"],
            "evidenceType": "speedtest_screenshot",
            "file": f"/evidence/{dest_name}",
            "originalFilename": asset["file"],
            "testedAt": asset["testedAt"],
            "displayDate": "2026-08-11",
            "protocolDisplayed": asset["protocolDisplayed"],
            "toolFamily": asset["toolFamily"],
            "dataStatus": "measured",
            "sourceType": "user_supplied",
            "reviewStatus": "review-required",
            "dateConfidence": asset["dateConfidence"],
            "reviewNote": asset.get("reviewNote"),
            "caption": f"测试时间：{asset['testedAt'].replace('T', ' ').replace('+08:00', '')}（CST）。本图记录当次测试环境下的节点延迟与吞吐结果，仅代表该时间点和测试线路，不代表长期表现或所有用户体验。",
            "alt": f"{asset['brand']} 2026-08-11 节点测速截图，包含节点地区、协议、延迟和速度结果。",
            "limitations": manifest["commonLimitations"],
        })

    # Extra worryfree 2026-07-18 screenshots
    for fname, ev_id, ev_type, tested_at, caption, alt in [
        (
            "无忧链接.jpg",
            "ev-worryfree-speed-2026-07-18",
            "speedtest_screenshot",
            "2026-07-18T21:40:48+08:00",
            "测试时间：2026-07-18 21:40:48（CST），MiaoKo 珠海联通 9Gbps 32线程 Vless 订阅速度试验性测试（50/50节点），不代表长期表现或所有用户网络。",
            "无忧链接 2026-07-18 节点速度测试截图，包含50个Vless节点的TLS RTT、HTTPS延迟与吞吐结果。",
        ),
        (
            "无忧链接2.jpg",
            "ev-worryfree-unlock-2026-07-18",
            "unlock_screenshot",
            "2026-07-18T21:47:23+08:00",
            "测试时间：2026-07-18 21:47:23（CST），MiaoKo 珠海联通 9Gbps 32线程 Vless 御三家流媒体（YouTube/Netflix/Disney+）试验性测试结果，不代表当前可用性或账号资格。",
            "无忧链接 2026-07-18 流媒体解锁测试截图，包含YouTube、Netflix与Disney+节点级测试状态。",
        ),
    ]:
        src = os.path.join(speedtest_dir, fname)
        if os.path.exists(src):
            dest_name = slugify_filename(fname)
            shutil.copy2(src, os.path.join(out_img_dir, dest_name))
            evidence.append({
                "evidenceId": ev_id,
                "brandId": "worryfree",
                "brandName": "无忧链接",
                "batchId": "worryfree-2026-07-18-extra",
                "evidenceType": ev_type,
                "file": f"/evidence/{dest_name}",
                "originalFilename": fname,
                "testedAt": tested_at,
                "displayDate": "2026-07-18",
                "protocolDisplayed": "Vless",
                "toolFamily": "main 4.3.3 (696) / miaosu 4.7.0 (A11-32)",
                "dataStatus": "measured",
                "sourceType": "user_supplied",
                "reviewStatus": "review-required",
                "dateConfidence": "visible-in-image",
                "reviewNote": "位于资料包根目录但未写入 speedtest-manifest.json，批次日期为 2026-07-18，已独立归档。",
                "caption": caption,
                "alt": alt,
                "limitations": ["single-day snapshot", "different batch from 2026-08-11", "raw machine-readable data not provided"],
            })

    # Guangsuyun 2026-08-19 5 unlock/speedtest JPGs
    gsy_specs = [
        ("photo_2026-08-19_12-13-01.jpg", "ev-guangsuyun-ss-telecom-2026-08-19", "unlock_and_speed_screenshot", "Shadowsocks", "MiaoKo SC-2.3.1 (A·长沙电信@2Gbps, 6线程, 62/62节点)", "2026-08-19 长沙电信 2Gbps 6线程 62节点 Shadowsocks 测速与 Disney+/Netflix/YouTube/OpenAI/Gemini 解锁快照。", "光速云 2026-08-19 长沙电信 Shadowsocks 62节点测速及AI流媒体解锁截图。"),
        ("photo_2026-08-19_12-13-50.jpg", "ev-guangsuyun-ss-cmcc-2026-08-19", "unlock_and_speed_screenshot", "Shadowsocks", "MiaoKo SC-2.3.1 (A·广西移动@2Gbps, 6线程, 62/62节点)", "2026-08-19 广西移动 2Gbps 6线程 62节点 Shadowsocks 测速与 AI/流媒体解锁快照。", "光速云 2026-08-19 广西移动 Shadowsocks 62节点测速及AI流媒体解锁截图。"),
        ("photo_2026-08-19_12-13-58.jpg", "ev-guangsuyun-ss-unicom-2026-08-19", "unlock_and_speed_screenshot", "Shadowsocks", "MiaoKo SC-2.3.1 (河北联通@2Gbps, 6线程, 62/62节点)", "2026-08-19 河北联通 2Gbps 6线程 62节点 Shadowsocks 测速与 AI/流媒体解锁快照。", "光速云 2026-08-19 河北联通 Shadowsocks 62节点测速及AI流媒体解锁截图。"),
        ("photo_2026-08-19_12-18-40.jpg", "ev-guangsuyun-vless-unlock-2026-08-19", "unlock_screenshot", "Vless / AnyTLS", "main 4.3.3 (696) / miaosu 4.7.0 [A14-1] 珠海联通 9Gbps单线程 (70/70节点)", "2026-08-19 珠海联通 9Gbps 单线程 70节点 Vless/AnyTLS 跨平台流媒体与 OpenAI 解锁测试快照（与62节点SS批次协议及线程条件不同，独立保留对照）。", "光速云 2026-08-19 珠海联通 Vless/AnyTLS 70节点基础流媒体与OpenAI解锁截图。"),
        ("photo_2026-08-19_12-20-10.jpg", "ev-guangsuyun-vless-speed-2026-08-19", "speedtest_screenshot", "Vless", "main 4.3.3 (696) / miaosu 4.7.0 [A14-1] 珠海联通 9Gbps单线程 (70/70节点)", "2026-08-19 珠海联通 9Gbps 单线程 70节点 Vless 订阅速度快照（截图中美国02仅1.60KB，日本节点约100MB/s，香港节点约375–424MB/s，单次测试不代表长期稳定）。", "光速云 2026-08-19 珠海联通 Vless 70节点订阅速度测试截图。"),
    ]
    for fname, ev_id, ev_type, proto, tool, cap, alt in gsy_specs:
        src = os.path.join(guangsuyun_dir, fname)
        if os.path.exists(src):
            dest_name = slugify_filename(fname)
            shutil.copy2(src, os.path.join(out_img_dir, dest_name))
            evidence.append({
                "evidenceId": ev_id,
                "brandId": "guangsuyun",
                "brandName": "光速云",
                "batchId": "guangsuyun-2026-08-19-pack",
                "evidenceType": ev_type,
                "file": f"/evidence/{dest_name}",
                "originalFilename": fname,
                "testedAt": "2026-08-19T12:13:00+08:00",
                "displayDate": "2026-08-19",
                "protocolDisplayed": proto,
                "toolFamily": tool,
                "dataStatus": "measured",
                "sourceType": "user_supplied",
                "reviewStatus": "review-required",
                "dateConfidence": "file-timestamp-2026-08-19",
                "reviewNote": "来自《光速云测试图解锁图》资料包，包含62节点三网SS及70节点VLESS两套订阅测试结果。",
                "caption": cap,
                "alt": alt,
                "limitations": ["single-day snapshot", "two different subscription/protocol profiles (62-node SS vs 70-node VLESS)", "not a guarantee of long-term stability or universal AI access"],
            })

    return evidence


def build_conflicts_and_timelines(brands, plans):
    conflicts = [
        {"conflictId": "conf-guangsuyun-plans", "entityId": "guangsuyun", "brandName": "光速云", "topic": "套餐档数与证据批次差异", "detail": "《主推光速云品牌信息.txt》列出4档代表套餐（147元/99元/25元/680元），《V2.2》及V31.0列出7档完整套餐（含流光版34元、量子版68元、无界版138元）；另存在2026-08-11 54节点SS测速、2026-08-19 62节点三网SS及70节点VLESS解锁测速、2026-10-19非晚高峰文字记录四组时间与口径不同证据。", "resolution": "采用7档完整套餐入库，首页固定4档；四组性能证据按批次独立分层展示。"},
        {"conflictId": "conf-kuaili-url-sub", "entityId": "kuaili", "brandName": "快狸", "topic": "重复HTTPS链接及订阅限制", "detail": "原文存在重复 `https://https://` 链接，已规范保留修正地址 `https://work.kuailicloud.cc/#/?code=AiqyM8oG` ；第三方订阅仅限一次性套餐；年付30GB重置周期未提供。", "resolution": "对外入口使用修正地址，原始冲突保留溯源；兼容性标为conditional。"},
        {"conflictId": "conf-breezenet-prices", "entityId": "breezenet", "brandName": "微风网络", "topic": "新旧价格摘要差异", "detail": "详细价格表137元/年(100GB/月)、27元/月(200GB)优先于旧摘要。", "resolution": "以详细价表为当前归档值，旧摘要作为历史参考。"},
        {"conflictId": "conf-invisible-plans", "entityId": "invisible", "brandName": "隐形人", "topic": "月付流量与优惠码候选", "detail": "详细月付24元144GB优先于旧100GB记录；存在两个优惠码候选。", "resolution": "采用24元144GB为主档，两码均在事实库保留。"},
        {"conflictId": "conf-weitu-limited", "entityId": "weitu", "brandName": "唯兔云", "topic": "节假日限量套餐在售状态", "detail": "14.9元、79.90元属节假日限量款，不能视为长期稳定在售。", "resolution": "标注limited_unverified状态。"},
        {"conflictId": "conf-xiaoming-traffic", "entityId": "xiaoming-cloud", "brandName": "小明 Cloud", "topic": "365天总流量与月流量混淆风险", "detail": "365天600GB与2000GB为全年一次性总量，不是每月重置流量。", "resolution": "单位强制标注365天总流量，按总额计算名义每GB成本。"},
        {"conflictId": "conf-u1s1-legacy", "entityId": "u1s1", "brandName": "U1S1", "topic": "旧1000GB一次性档缺失对应表", "detail": "旧1000GB一次性档在详细价格表中无对应行。", "resolution": "不作为现行在售展示，仅留存历史备注。"},
        {"conflictId": "conf-worryfree-sub-img", "entityId": "worryfree", "brandName": "无忧链接", "topic": "客户端兼容冲突与未入manifest截图", "detail": "第三方订阅旧汇总与专属客户端正文存在冲突；另有2026-07-18两张Vless截图不在2026-08-11 manifest中。", "resolution": "兼容性标为conflict/unknown；07-18截图独立批次展示。"},
        {"conflictId": "conf-firefly-cycle", "entityId": "firefly", "brandName": "Firefly", "topic": "年付实际付款与按月描述冲突", "detail": "原括号“按月购买”与96元年付详细表冲突，且含多周期历史价。", "resolution": "以96元/年实际年付口径入库，多周期留存历史对比。"},
        {"conflictId": "conf-civetnet-price", "entityId": "civetnet", "brandName": "灵猫网络", "topic": "旧19元与详细25元150GB差异", "detail": "旧摘要19元与详细价格表25元150GB不一致。", "resolution": "以详细价表25元为准，19元记为历史摘要。"},
        {"conflictId": "conf-lowbudget-annual", "entityId": "low-budget-group", "brandName": "大佬云等7家低价年付品牌", "topic": "仅有折算月价缺少实际年付总额", "detail": "大佬云、闪电鼠、云界线、榴莲云、环球梯、神行加速、梯子云仅给出年付折合约5.6–14元/月。", "resolution": "严禁反推年付实际总价，annualMonthlyEquivalentOnlyCny独立存储。"},
        {"conflictId": "conf-kexinyun-date", "entityId": "kexinyun", "brandName": "可信云", "topic": "测速图底部完整日期未显示", "detail": "speedtest-manifest标注15:32:35可见但完整日历日期需复核，按批次暂记2026-08-11。", "resolution": "保留date-inferred-from-batch-time-visible-in-image与review-required标记。"},
        {"conflictId": "conf-lingdong-wavenet-null", "entityId": "lingdongcloud", "brandName": "灵动云 / 浪网 / 宇宙云 / 边缘节点", "topic": "历史档案状态与缺失流量单元格", "detail": "4家品牌均为2026-08-09历史档案，其中灵动云至尊定制620元及浪网入门30元等行缺失流量数值。", "resolution": "缺失流量严格设为null，不进入现行价格榜。"},
        {"conflictId": "conf-roxi-meta", "entityId": "roxi", "brandName": "Roxi", "topic": "开头入口与末尾缺失表并存", "detail": "正文开头已提供roxi123.us/leon与2026运营记载，末尾缺失列表仍记未获取；年付原价与折扣不可推算。", "resolution": "保留两处记录，不推算未明示折扣原价。"},
    ]

    # Build genuine price-history snapshots & change records (only where 2+ verifiable archive records exist, plus single-point snapshots!)
    price_history = []
    for p in plans:
        price_history.append({
            "recordId": f"ph-{p['planId']}-01",
            "entityId": p["brandId"],
            "brandName": p["brandName"],
            "planId": p["planId"],
            "planName": p["name"],
            "billingCycle": p["billingCycle"],
            "trafficRaw": p["trafficRaw"],
            "trafficCycleRaw": p["trafficCycleRaw"],
            "observedValue": p["priceRaw"],
            "amountCny": p["priceCny"],
            "observedAt": p["observedAt"],
            "sourceType": p["sourceType"],
            "evidenceStatus": "historical" if p["isHistorical"] else "single_snapshot_only",
            "comparisonStatus": "historical_snapshot" if p["isHistorical"] else "single_point_no_trend",
            "note": "仅有单一档案时间点记录，不生成涨跌趋势线" if not p["isHistorical"] else "2026-08-09历史快照归档",
        })

    # Real documented multi-record change points from Appendix A (breezenet, invisible, civetnet, firefly)
    change_records = [
        {"changeId": "chg-breezenet-01", "entityId": "breezenet", "brandName": "微风网络", "attribute": "基础年付/月付价表修订", "previousValue": "旧摘要口径", "newValue": "详细价表 137元/年(100GB/月)、27元/月(200GB)", "observedAt": "2026-12-09", "sourceId": "src-v22-breezenet", "changeReason": "V2.2以详细价表覆盖旧摘要并保留旧记录追溯"},
        {"changeId": "chg-invisible-01", "entityId": "invisible", "brandName": "隐形人", "attribute": "入门月付流量", "previousValue": "旧摘要 100GB/月", "newValue": "详细价表 24元/月 144GB/月", "observedAt": "2026-12-09", "sourceId": "src-v22-invisible", "changeReason": "详细价表口径修正"},
        {"changeId": "chg-civetnet-01", "entityId": "civetnet", "brandName": "灵猫网络", "attribute": "入门月付价格与流量", "previousValue": "旧摘要 19元档", "newValue": "详细价表 25元/月 150GB/月", "observedAt": "2026-12-09", "sourceId": "src-v22-civetnet", "changeReason": "详细价表核对更新，旧19元转入历史摘要"},
        {"changeId": "chg-guangsuyun-01", "entityId": "guangsuyun", "brandName": "光速云", "attribute": "套餐目录记录完整度", "previousValue": "专项文档 4档（147/99/25/680）", "newValue": "V2.2归档 7档（补充流光34/量子68/无界138）", "observedAt": "2026-12-11", "sourceId": "src-v22-guangsuyun", "changeReason": "双原始资料交叉核对，保留4档首页主推+7档完整目录"},
        {"changeId": "chg-flclash-01", "entityId": "flclash", "brandName": "FlClash", "attribute": "官方GitHub仓库迁移", "previousValue": "github.com/chen08209/FlClash", "newValue": "github.com/concord-net/FlClash", "observedAt": "2026-12-09", "sourceId": "src-clients-v20", "changeReason": "2026-12-09核验原仓库跳转至新地址"},
    ]

    snapshots = []
    for b in brands:
        b_plans = [p for p in plans if p["brandId"] == b["brandId"]]
        snapshots.append({
            "snapshotId": f"snap-{b['brandId']}-v22",
            "entityId": b["brandId"],
            "brandName": b["name"],
            "version": "V2.2-2026-12-11",
            "observedAt": "2026-08-09" if b["isHistorical"] else "2026-12-09",
            "planCount": len(b_plans),
            "promoCode": b["promoCode"],
            "routes": b["routesReported"],
            "protocols": b["protocolsReported"],
            "thirdPartySubStatus": b["thirdPartySubStatus"],
            "status": b["verificationStatus"],
        })

    return conflicts, price_history, change_records, snapshots


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--brand-dir", required=True)
    ap.add_argument("--speedtest-dir", required=True)
    ap.add_argument("--guangsuyun-dir", required=True)
    ap.add_argument("--repo-dir", default=".")
    args = ap.parse_args()

    data_dir = os.path.join(args.repo_dir, "data")
    os.makedirs(data_dir, exist_ok=True)

    brands, plans, brand_facts, brand_kws, brand_qas, affiliate_links, raw_price_rows = parse_brands(args.brand_dir)
    clients, client_kws, client_qas = parse_clients(args.brand_dir)
    ai_tools, ai_kws, ai_qas = parse_ai_tools(args.brand_dir)
    resources, res_kws, res_qas = parse_resources(args.brand_dir)
    sd_tools, sd_kws, sd_qas, sd_special_qas, dedup_records = parse_short_drama(args.brand_dir, ai_tools, resources)
    evidence = process_evidence(args.speedtest_dir, args.guangsuyun_dir, args.repo_dir)
    conflicts, price_history, change_records, snapshots = build_conflicts_and_timelines(brands, plans)

    all_kws = brand_kws + client_kws + ai_kws + res_kws + sd_kws
    all_qas = brand_qas + client_qas + ai_qas + res_qas + sd_qas + sd_special_qas
    for q in all_qas:
        q["answer"] = isolate_urls_from_cjk(q["answer"])

    sources = [
        {"sourceId": "src-v22", "title": "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt", "version": "V2.2", "date": "2026-12-09", "scope": "34家机场品牌、231条含¥表行、816组候选词、204条问答", "type": "archive_master"},
        {"sourceId": "src-gsy", "title": "主推光速云品牌信息.txt", "version": "1.0", "date": "2026-12-11", "scope": "光速云四档重点套餐、折扣阶梯与专线说明", "type": "brand_brief"},
        {"sourceId": "src-clients", "title": "通用机场代理客户端大全与SEO_GEO_AEO知识库_V2.0.txt", "version": "V2.0", "date": "2026-12-09", "scope": "28份客户端档案、336组候选词、84条问答", "type": "client_master"},
        {"sourceId": "src-ai", "title": "通用AI工具大全与SEO_GEO_AEO知识库_V1.0.txt", "version": "V1.0", "date": "2026-12-09", "scope": "45份AI工具档案、540组候选词、135条问答", "type": "ai_master"},
        {"sourceId": "src-resources", "title": "通用免费资源分享大全与SEO_GEO_AEO知识库_V1.0.txt", "version": "V1.0", "date": "2026-12-09", "scope": "48份免费资源档案、576组候选词、144条问答", "type": "resource_master"},
        {"sourceId": "src-short-drama", "title": "通用AI短剧与AI漫剧制作大全及SEO_GEO_AEO知识库 V1.0.txt", "version": "V1.0", "date": "2026-12-11", "scope": "40份短剧工具档案、480组候选词、120条工具问答、20条专题问答", "type": "short_drama_master"},
        {"sourceId": "src-charts", "title": "机场品牌图表样式.txt", "version": "V2.0", "date": "2026-12-11", "scope": "十二类专业网络数据图表与Dark Observatory视觉规范", "type": "spec"},
        {"sourceId": "src-matrix", "title": "通用全站内容矩阵生产系统 V3.0.txt", "version": "V3.0", "date": "2026-12-11", "scope": "十二大内容矩阵与S/A/B/C级内容生产验收标准", "type": "spec"},
        {"sourceId": "src-fusion", "title": "八份知识资料融合补充指令 V2.0.txt", "version": "V2.0", "date": "2026-12-11", "scope": "跨库实体去重与内容融合执行规则", "type": "spec"},
        {"sourceId": "src-speedtest-2026-08-11", "title": "speedtest-manifest.json & 16张节点测速PNG", "version": "2026-08-12-v2", "date": "2026-08-11", "scope": "16家机场单日测速截图 + 无忧链接2026-07-18补录2张", "type": "measured_image_pack"},
        {"sourceId": "src-gsy-2026-08-19", "title": "光速云测试图解锁图（5张JPG）", "version": "2026-08-19", "date": "2026-08-19", "scope": "光速云62节点三网SS解锁测速 + 70节点VLESS测速解锁", "type": "measured_image_pack"},
    ]

    summary = {
        "generatedAt": datetime.now().strftime("%Y-%m-%d"),
        "brandsCount": len(brands),
        "commercialRecommendedCount": sum(1 for b in brands if b["commercialTier"] in ("primary", "featured")),
        "otherListedCount": sum(1 for b in brands if b["commercialTier"] == "listed"),
        "rawPriceTableRows": raw_price_rows,
        "totalStructuredPlans": len(plans),
        "clientsCount": len(clients),
        "aiToolsCount": len(ai_tools),
        "resourcesCount": len(resources),
        "shortDramaToolsCount": len(sd_tools),
        "rawTotalEntities": len(brands) + len(clients) + len(ai_tools) + len(resources) + len(sd_tools),
        "deduplicatedSharedEntities": len(dedup_records),
        "uniqueTotalEntities": len(brands) + len(clients) + len(ai_tools) + len(resources) + len(sd_tools) - len(dedup_records),
        "brandFactsCount": len(brand_facts),
        "evidenceImagesCount": len(evidence),
        "candidateKeywordsCount": len(all_kws),
        "questionsCount": len(all_qas),
        "conflictsCount": len(conflicts),
        "changeRecordsCount": len(change_records),
    }

    outputs = {
        "site-summary.json": summary,
        "brands.json": brands,
        "plans.json": plans,
        "facts.json": brand_facts,
        "sources.json": sources,
        "evidence.json": evidence,
        "affiliate-links.json": affiliate_links,
        "price-history.json": price_history,
        "snapshots.json": snapshots,
        "change-records.json": change_records,
        "data-conflicts.json": conflicts,
        "clients.json": clients,
        "ai-tools.json": ai_tools,
        "resources.json": resources,
        "short-drama.json": sd_tools,
        "entity-dedup.json": dedup_records,
        "questions.json": all_qas,
        "keywords.json": all_kws,
    }
    for fname, payload in outputs.items():
        with open(os.path.join(data_dir, fname), "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)

    print("Import complete:", json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
