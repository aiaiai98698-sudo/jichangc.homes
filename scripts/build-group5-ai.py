#!/usr/bin/env python3
"""Upgrade Group 5 pages (/ai/, /ai/short-drama/, /ai/short-drama/cost/, /resources/) using verified data/*.json."""

import json
import os

DATA = "data"
ai_tools = json.load(open(f"{DATA}/ai-tools.json", encoding="utf-8"))
resources = json.load(open(f"{DATA}/resources.json", encoding="utf-8"))
sd_tools = json.load(open(f"{DATA}/short-drama.json", encoding="utf-8"))
dedup = json.load(open(f"{DATA}/entity-dedup.json", encoding="utf-8"))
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


# 1. /ai/ (45 AI tools + Q&As + region & pricing rules)
ai_faqs = [
    {"q": "买了一家宣传“解锁 ChatGPT/Gemini”的机场，为什么登录还是报错或被封？", "a": "机场节点连通只是第一步，AI 平台还独立审核您的账户注册地区、支付方式、年龄政策、浏览器风控与组织管理员限制（HTTP 401/403/429）。查机场严禁承诺购买机场即可使用全部 AI 工具，更不提供绕过平台地区与验证限制的方法。"},
    {"q": "ChatGPT Plus 网页会员和 OpenAI API 余额是同一个账户额度吗？", "a": "不是。网页端对话会员订阅与开发者 API Token 计费是两套完全独立的结算体系，互相不能抵扣。Claude Pro 与 Anthropic API、Gemini 会员与 Google AI Studio API 亦同。"},
    {"q": "Sora 在本库里为什么标注为“历史档案”或特殊状态？", "a": "库中对部分早期或产品形态已调整、整合至新入口的记录保留历史档案状态或提示核对最新官方帮助文档，避免把过时权益当成当前可用功能。"},
    {"q": "如何区分 AI 创作工作室、底层模型与第三方聚合平台（如 OpenRouter）？", "a": "以视频与编程工具为例，工作台/IDE（如 Google Flow、Antigravity、即梦）与底层模型（Veo、Gemini、Seedance）必须分别建模；OpenRouter 等聚合平台属于 API 路由托管层，收费倍率与隐私政策需与原厂分别核对。"},
]

ai_cats = []
seen_cats = []
for t in ai_tools:
    if t["category"] not in seen_cats:
        seen_cats.append(t["category"])

for cat in seen_cats:
    items = [t for t in ai_tools if t["category"] == cat]
    rows = []
    for t in items:
        t_qas = [q for q in questions if t["toolId"] in q["entityIds"] and q["category"] == "ai-tool"]
        qa_txt = "；".join(f"**{q['question']}** {q['answer']}" for q in t_qas[:2])
        rows.append(
            f"#### {t['rawCode']} · {t['name']}（{t['provider']}） {{#{t['toolId']}}}\n"
            f"- **实体 ID**：`{t['toolId']}` ｜ **官方入口**：[{t['officialUrl']}]({t['officialUrl']}){{target=\"_blank\" rel=\"noopener noreferrer\"}} ｜ **状态**：`{t['status']}`（{t['statusNote']}）\n"
            f"- **功能定位**：{t['answerFirst']}\n"
            f"- **实际使用限制**：{t['limitations']}\n"
            f"- **核心问答**：{qa_txt}"
        )
    ai_cats.append(f"### {cat}（共 {len(items)} 款）\n\n" + "\n\n".join(rows))

ai_body = """# 通用 AI 工具知识中心（45 款工具）：官方入口、适用条件与限制核查

> **Answer-First 核心结论：** 本中心完整导入 **45 款主流通用 AI 工具档案**（涵盖对话助手、办公翻译、编程开发、搜索研究、图像设计、视频制作、语音音乐与本地自动化八大分类）及 **135 条原始问答**。查机场在 AI 内容治理中严格遵守三项原则：**产品、模型、会员与 API 计费分离**；**机场节点可用不等于官方地区资格**；**不编造任何未实测的版本号或免费额度**。

## 一、交互式全库 AI 工具筛选表 {#interactive-ai}

<EntityCatalogTable kind="ai" />

## 二、使用国际 AI 工具前的四层独立核查边界 {#ai-boundaries}

1. **官方支持地区与账户资格**：官方地区政策以产品帮助中心为准——OpenAI 地区列表（`help.openai.com`）、Anthropic 支持地区（`anthropic.com/legal/supported-regions`）与 Google Gemini 官方可用区说明（`support.google.com/gemini`）。
2. **区分 HTTP 错误码原因**：`401` 多为登录态失效；`403` 常为地区限制或 IP 风险风控；`429` 代表免费/付费请求速率超限；`5xx` 为服务商自身算力拥堵，切忌一律归咎于网络代理。
3. **订阅会员 vs API Token 计费**：API 成本遵循 `输入 tokens × 输入单价 + 输出 tokens × 输出单价 + 工具/缓存额外费用`，网页包月订阅绝不自动附带无限制 API 余额。
4. **隐私与输出版权**：未取得内部授权的公司敏感代码、私人订阅地址或未经脱敏文档切勿直接粘贴进未关闭训练授权的在线对话框。
5. **垂直扩展专题**：如果您关注剧本策划、角色定妆、参考生视频与制作预算，请前往 [C-Creator AI 短剧与 AI 漫剧专题（40 款工具 + 9 步流程）→](/ai/short-drama/)。

## 三、八大分类 45 款 AI 工具全量静态档案与核心问答 {#all-45-ai}

__AI_CATS__

## 四、通用 AI 工具常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
ai_body = ai_body.replace("__AI_CATS__", "\n\n".join(ai_cats)).replace("__FAQ_BLOCK__", faq_block(ai_faqs))
write_md("ai/index.md", {
    "title": "通用AI工具大全（45款工具官方入口、地区限制与API/订阅详解）｜查机场",
    "description": "导入45款通用AI工具档案（ChatGPT、Claude、Gemini、Codex、Antigravity、Cursor、Midjourney、Runway、Ollama等），严格区分产品与模型、会员与API计费。",
    "h1": "通用 AI 工具知识中心（45 款工具）：官方入口、适用条件与限制核查",
    "breadcrumbTitle": "AI 工具库",
    "schemaType": "CollectionPage",
    "wide": True,
    "datePublished": "2026-12-09",
    "dateModified": "2026-12-11",
    "faqItems": ai_faqs,
}, ai_body)


# 2. /ai/short-drama/ (40 tools + 9-step + 14-step detail + asset schemas + demo prompts + 20 special QAs + tool QAs!)
sd_faqs = [
    {"q": "即梦AI短剧工作室与 Seedance 是同一个产品吗？Google Flow 与 Veo 呢？", "a": "都不是同一实体。即梦是创作工作室平台，Seedance 是视频生成模型系列；Google Flow 是创作工作室，Veo 是关联视频模型系列；剪映与 CapCut 的地区版本及商用条款也各自独立，绝不可错误合并。"},
    {"q": "只要随机种子（Seed）保持不变，AI 短剧的角色长相和衣服就能 100% 一致吗？", "a": "不能。模型版本更新、参考图权重、构图景别、动作幅度与光线提示词变化都会影响人物特征还原。工程上需要建立固定角色卡（三视图/服装/道具版本），按镜头复核并在粗剪阶段及时筛选重做。"},
    {"q": "制作 1 分钟成片的 AI 短剧，计费时只算 60 秒的生成成本吗？", "a": "绝不止 60 秒。因为包含废片抽卡、角色漂移返工、首尾帧衔接与剪辑丢弃余量，真实生成总秒数通常为成片时长的 2 至 5 倍（即返工系数 2–5×），可在成本计算器中按实际系数测算。"},
    {"q": "用免费 AI 视频或图像工具生成的素材，可以直接拿去商用发行短剧吗？", "a": "不一定。免费额度常带有非商用限制、不可去除水印、或对改编原著小说与真人肖像/声音克隆缺乏完整授权。发行前必须逐一审查版权台账与目标平台 AI 内容标识规范。"},
    {"q": "制作 AI 短剧必须先购买机场套餐才能使用这些工具吗？", "a": "不能这样断言。每款工具的官方服务地区、账户资格、系统硬件与付费规则相互独立，国内合规创作工具可直连访问，海外工具亦应遵守官方支持地区与账户条款。"},
]

sd_cats = []
seen_sd_cats = []
for s in sd_tools:
    if s["category"] not in seen_sd_cats:
        seen_sd_cats.append(s["category"])

for cat in seen_sd_cats:
    items = [s for s in sd_tools if s["category"] == cat]
    rows = []
    for s in items:
        s_qas = [q for q in questions if s["toolId"] in q["entityIds"] and q["category"] == "short-drama-tool"]
        qa_txt = "；".join(f"**{q['question']}** {q['answer']}" for q in s_qas[:2])
        dedup_note = f" ｜ 复用主库实体：`{s['existingEntityId']}`" if s.get("existingEntityId") else ""
        rows.append(
            f"#### {s['rawCode']} · {s['name']}（{s['productType']}）\n"
            f"- **实体 ID**：`{s['toolId']}`{dedup_note} ｜ **官方/候选入口**：[{s['officialUrl']}]({s['officialUrl']}){{target=\"_blank\" rel=\"noopener noreferrer\"}} ｜ **状态**：`{s['sourceStatus']}` / `未实测`\n"
            f"- **短剧环节研究定位**：{s['shortDramaRole']}\n"
            f"- **限制条件**：{s['limitations']}\n"
            f"- **核心问答**：{qa_txt}"
        )
    sd_cats.append(f"### {cat}（共 {len(items)} 款）\n\n" + "\n\n".join(rows))

special_20 = [q for q in questions if q["category"] == "short-drama-special"]
special_20_md = "\n".join(f"{idx}. **{q['question']}** {q['answer']}" for idx, q in enumerate(special_20, 1))

dedup_md_rows = "\n".join(
    f"| `{d['shortDramaId']}` | {d['name']} | `{d['reusedPrimaryId']}` | {d['sourceLibrary']} | [{d['canonicalUrl']}]({d['canonicalUrl']}) |"
    for d in dedup
)

sd_body = """# AI 短剧与 AI 漫剧制作大全：40 款工具档案、九步工作流与合规指南

> **Answer-First 核心结论：** **AI 短剧**是在剧本策划、角色设计、分镜图像、视频生成或后期环节使用生成式 AI 的短篇叙事视频；**AI 漫剧**则以漫画、插画或动画视觉连续叙事。本专题完整导入 **40 份短剧工具档案**（六大环节）、完成与通用 AI/免费资源库的 **17 项跨库实体去重**，并提供可落地的 **9 步/14 步标准化工作流、资产数据字段规范、原创示范分镜、故障排查、版权标识核查、成本计算器及 20 条专题问答**。**本专题完全独立于机场购买，不虚构任何播放量、收益或出片率保证。**

## 一、九步标准化制作流程（交互阶段浏览器） {#interactive-pipeline}

<ShortDramaPipeline />

## 二、40 款短剧工具六大分类交互检索表 {#interactive-sd-tools}

<EntityCatalogTable kind="short-drama" />

## 三、跨库实体去重与边界禁区（17 项复用 / 拒绝错误合并） {#deduplication}

为防止同一软件在不同栏目出现相互矛盾的价格与官网信息，本专题对跨库重叠的 17 款产品复用主实体 ID（短剧专题仅作为垂直角色关联）：

| 短剧 ID | 工具名称 | 复用主库实体 ID | 来源库 | 规范主页面 |
|---|---|---|---|---|
__DEDUP_ROWS__

- **严格禁止错误合并的独立实体**：① **即梦 AI 短剧工作室**（创作平台） ≠ **Seedance**（视频生成模型系列）；② **Google Flow**（创作工作室） ≠ **Veo**（视频模型系列）；③ **剪映** ≠ **CapCut**（不同区域产品的收费、素材池与商用协议独立）。

## 四、六大制作环节 40 款工具全量静态档案 {#all-40-sd-tools}

__SD_CATS__

## 五、从零制作 30–60 秒样片的工程化资产规范与原创提示词示范 {#asset-schemas}

### 5.1 五大核心资产管理台账字段
- **角色卡 (`characterCard`)**：`characterId`, `name`, `storyRole`, `visualFeatures`, `wardrobe`, `props`, `referenceAssetIds`, `voiceAssetId`, `consentId`, `version`。
- **分镜表 (`shotList`)**：`episodeId`, `sceneId`, `shotId`, `shotSize`, `cameraAngle`, `cameraMovement`, `subjectAction`, `durationEstimate`, `dialogue`, `referenceAssets`, `reviewStatus`。
- **生成日志 (`generationLog`)**：`toolId`, `modelVersion`, `inputs`, `seconds`, `resolution`, `credits`, `currencyCost`, `failureReason`, `accepted`, `rightsStatus`。
- **文件命名示范**：镜头 `SD01_E01_SC02_SH003_v02.mp4`；角色 `CH01_v03.png`；配音 `VO_CH01_E01_004.wav`。**原始资产只读保留，修订创建新版本，不覆盖历史证据。**

### 5.2 原创示范题材（仅作方法演示，非已生成成片）：《最后一班灯》
虚构主角“林禾”在准备关闭小书店时收到一张未署名的手绘书签，决定追查书签背后的故事。30 秒动态预演分镜示范：
1. `SH01 远景 5秒`：黄昏书店外景，室内灯光渐暗；
2. `SH02 中景 5秒`：林禾在木质书架前清点待打包旧书；
3. `SH03 特写 4秒`：一本精装旧书中突然滑落一张泛黄书签；
4. `SH04 近景 6秒`：林禾俯身拾起，看清书签上的手绘灯塔图案；
5. `SH05 中景 5秒`：林禾若有所思望向门口，伸手拿起椅背上的外套；
6. `SH06 特写 5秒`：门铃突然清脆响起，画面切黑留白过渡。

## 六、三种合规可行制作路线对比（待验证工作流，非性能排名） {#three-tracks}
- **方案 A（单人新手验证）**：剧本助手（ChatGPT / DeepSeek / 豆包） → 即梦短剧工作室或角色出图工具 → 单镜头视频生成 → 授权配音 → 剪映/CapCut 剪辑。先用低成本额度跑通 30 秒样片，不建议一次盲目购买五六个年费会员。
- **方案 B（连续 AI 漫剧）**：原创剧本/合法改编 → 固定角色三视图资产 → 静态分镜粗剪（Dynamic Storyboard）→ Vidu / Seedance / 可灵参考生视频 → 授权配音音效 → 精剪。核心核对人物表情、服饰与光线跨镜头连续性。
- **方案 C（小型工作室流水线）**：LTX Studio 或 ComfyUI 节点流 → 逐镜头生成账本 → 人工质检剔除穿帮帧 → Premiere / DaVinci Resolve 调色混音 → 版权合规与 AI 标识交付。

## 七、版权、肖像、声音授权与平台 AI 标识合规清单 {#copyright-governance}
1. **小说与剧本改编权**：公开可读的网文、漫画或剧本**不代表免费可做 AI 漫剧改编**，须核实书面改编与传播许可。
2. **肖像权与声线克隆**：严禁未经明确授权克隆真人演员肖像或他人声线，未成年人相关素材须格外审慎。
3. **发行平台规则与显式 AI 标识**：发布至抖音、快手、B 站、YouTube Shorts、TikTok 时，按各平台现行条款如实勾选/保留 AI 合成内容标识（不得恶意抹除元数据标识）。
4. **成本核算入口**：前往 [AI 短剧制作预算与单集成本计算器 →](/ai/short-drama/cost/)

## 八、AI 短剧与漫剧专题 20 问 (AEO 原版完整汇总) {#special-20-qas}

__SPECIAL_20__

## 九、核心专题常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
sd_body = (
    sd_body.replace("__DEDUP_ROWS__", dedup_md_rows)
    .replace("__SD_CATS__", "\n\n".join(sd_cats))
    .replace("__SPECIAL_20__", special_20_md)
    .replace("__FAQ_BLOCK__", faq_block(sd_faqs))
)
write_md("ai/short-drama/index.md", {
    "title": "AI短剧与AI漫剧制作大全（40款工具/9步流程/版权/成本/20问）｜查机场",
    "description": "C-Creator AI短剧与AI漫剧垂直支柱：完整导入40款工具档案（17项跨库去重）、九步制作工作流、资产命名规范、示范分镜、版权清单与20条AEO专题问答。",
    "h1": "AI 短剧与 AI 漫剧制作大全：40 款工具档案、九步工作流与合规指南",
    "breadcrumbTitle": "AI 短剧与漫剧",
    "schemaType": "Article",
    "wide": True,
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": sd_faqs,
}, sd_body)


# 3. /ai/short-drama/cost/ (3.5k-5k+ utility page)
sd_cost_faqs = [
    {"q": "计算器里的“生成及返工系数 = 3”是什么意思？", "a": "由于 AI 视频生成存在随机抽卡、动作穿帮、口型不同步与镜头衔接废片，成片 60 秒往往需要实际扣费生成 180 秒（即 3 倍）或更多原始片段。您可根据自己样片测试的实际废片率调整该系数（≥ 1）。"},
    {"q": "为什么默认每秒单价 0.5 元下方特意写着“纯属演示假设”？", "a": "不同视频平台有的按“积分/次”计费、有的按“1080p vs 720p 不同秒单价”或“美元汇率 API Token”计费，且价格随时调整。查机场绝不把假设默认值冒充某家平台的官方报价。"},
    {"q": "如果用的是平台“包月会员送积分”而不是按秒买，怎么算入本工具？", "a": "建议将当月实际会员费作为“会员订阅分摊费用”填入对应输入框（如单月仅做这 1 部短剧则全额分摊），若无额外超额买秒费用，将“单秒生成单价”设为 0 即可测算。"},
]

sd_cost_body = """# AI 短剧与 AI 漫剧制作预算计算器

> **Answer-First 核心结论：** 估算 AI 短剧项目资金门槛的最大误区是**只按最终成片分钟数算钱**，忽略了抽卡重生成本（通常 2×–5×）、会员分摊、配音音频授权与人工精剪工时。请在下方输入您核实后的**同币种真实单价**与返工系数（默认示例参数仅作演示，不构成平台实际报价或任何收益回本承诺）。

<ShortDramaCostCalculator />

## 一、核心成本公式与计费单位辨析 {#cost-formulas}
1. **预计总生成时长** ＝ `计划集数 × 每集成片目标秒数 × 生成及返工系数`（当返工系数 < 1 或集数 ≤ 0 时拒绝计算）。
2. **预计视频生成费用** ＝ `预计总生成时长 × 同币种单秒生成单价`。
3. **项目估算总预算** ＝ `视频生成费用 ＋ 会员分摊 ＋ 配音音频授权 ＋ 素材字体许可 ＋ 人工审校 ＋ 其他未重复计入费用`（**注意防重复计费**：如果视频生成已经全走会员包月赠送积分，则不要同时按单秒外购价重复累加）。
4. **有效镜头率** ＝ `最终验收镜头数 ÷ 实际总生成镜头数`（建议在 30 秒样片阶段先实测出您的真实有效镜头率，再推算长剧集预算）。

## 二、三大典型规模假设预算演练对照表（纯演示假设，非真实报价） {#demo-scenarios}

| 演示项目规模 | 集数 × 单集秒数 | 假设返工系数 | 总生成秒数 | 假设视频单价 | 假设配套杂项（会员/音频/人工） | 演示估算总预算 | 平均每集估算 |
|---|---|---:|---:|---:|---:|---:|---:|
| **30 秒合规样片试水** | 1 集 × 30 秒 | 3.0× | 90 秒 | 0.50 元/秒 | 仅自有免费额度/人工自剪 0 元 | 45.00 元 | 45.00 元 |
| **10 集轻量 AI 漫剧** | 10 集 × 60 秒 | 3.0× | 1,800 秒 | 0.50 元/秒 | 会员 150 + 配音 100 + 素材 50 + 人工 600 | 1,800.00 元 | 180.00 元 |
| **30 集高连续剧情短剧** | 30 集 × 90 秒 | 4.0× | 10,800 秒 | 0.60 元/秒 | 会员 500 + 配音 400 + 素材 200 + 人工 3,000 | 10,580.00 元 | 352.67 元 |

> **跨币种与积分提示：** 不同海外平台常以美元 (`USD`) 或平台专属积分 (`Credits`) 计费，而国内软件以人民币 (`CNY`) 计费。填入本计算器前请务必先按当天真实汇率与积分包单价换算成**同一币种**再行相加。

## 三、控制返工成本的三项工程习惯 {#cost-control}
1. **先做静态动态预演（Animatic）再花钱生成视频**：先用低成本图像出图搭配临时配音在剪映/Premiere 排完 30 秒粗剪，确认节奏与分镜无误后再逐镜送进视频生成模型，可大幅砍掉废镜头。
2. **锁定角色资产卡再批量出图**：避免边写边改人物发型服装导致整集前后不连贯而全部推翻重生成。
3. **分批短镜头生成（3–5 秒）**：优先生成关键起承转合镜头验证参考效果，不要幻想单次生成完整长镜头。

## 四、短剧预算常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
sd_cost_body = sd_cost_body.replace("__FAQ_BLOCK__", faq_block(sd_cost_faqs))
write_md("ai/short-drama/cost/index.md", {
    "title": "AI短剧制作成本与每集预算计算器（返工系数与全项拆分）｜查机场",
    "description": "输入集数、成片秒数、生成返工系数、单秒费用与会员/音频/素材/人工成本，实时测算 AI 短剧与 AI 漫剧项目总预算与每集平均成本。",
    "h1": "AI 短剧与 AI 漫剧制作预算计算器",
    "breadcrumbTitle": "成本预算工具",
    "schemaType": "WebApplication",
    "datePublished": "2026-12-11",
    "dateModified": "2026-12-11",
    "faqItems": sd_cost_faqs,
}, sd_cost_body)


# 4. /resources/ (48 Free Resources + license matrix + Q&As)
res_faqs = [
    {"q": "标注“免费公共服务”或“开源免费”的工具与素材，是不是一定能无条件商用？", "a": "不一定。例如开源软件（7-Zip、VLC、GIMP、Audacity）本身受 GPL/MIT/Apache 等开源许可证约束，而免费字体与免版税图库（Unsplash、Pexels、Pixabay）涉及品牌商标、人物肖像权与禁止单独打包转售条款。使用前均须按官方许可核查。"},
    {"q": "使用 Cloudflare Speed Test 或 FAST.com 测速会消耗我的机场流量吗？", "a": "会。如果您在开启代理连接的状态下打开测速网站，测速下载和上传产生的数百 MB 乃至数 GB 数据会直接计入您所连接机场套餐的流量消耗（若节点存在高倍率则会扣得更快）。"},
    {"q": "为什么免费资源中心不收录免费 SSR/Clash 订阅或激活码分享？", "a": "根据查机场安全与合规准则，严禁收录来历不明的免费机场订阅、盗版软件、破解激活码、共享付费账号及破解 API；本中心仅汇总官方可查的合法免费与开源生产力工具。"},
    {"q": "免费资源里的“免费 AI 资源（ChatGPT Free、Ollama 等）”和 AI 工具库有什么关系？", "a": "通用 AI 产品核心档案统一由 /ai/ 维护，免费资源中心在免费 AI 分类下聚焦免费基础计划与本地零 API 费推理工具（Ollama / LM Studio）的许可及硬件门槛，保持实体跨库一致。"},
]

fr_cats = []
seen_fr_cats = []
for r in resources:
    if r["category"] not in seen_fr_cats:
        seen_fr_cats.append(r["category"])

for cat in seen_fr_cats:
    items = [r for r in resources if r["category"] == cat]
    rows = []
    for r in items:
        r_qas = [q for q in questions if r["resourceId"] in q["entityIds"] and q["category"] == "resource"]
        qa_txt = "；".join(f"**{q['question']}** {q['answer']}" for q in r_qas[:2])
        rows.append(
            f"#### {r['rawCode']} · {r['name']}（{r['provider']}） {{#{r['resourceId']}}}\n"
            f"- **资源 ID**：`{r['resourceId']}` ｜ **适用平台**：{r['platform']} ｜ **免费类型**：**{r['freeType']}**\n"
            f"- **官方入口**：[{r['officialUrl']}]({r['officialUrl']}){{target=\"_blank\" rel=\"noopener noreferrer\"}} ｜ **状态**：`{r['sourceStatus']}`（{r['statusNote']}）\n"
            f"- **功能定位**：{r['answerFirst']}\n"
            f"- **许可与使用限制**：{r['limitations']}\n"
            f"- **核心问答**：{qa_txt}"
        )
    fr_cats.append(f"### {cat}（共 {len(items)} 项）\n\n" + "\n\n".join(rows))

resources_body = """# 免费资源分享中心（48 项）：合法入口、免费类型与许可核查

> **Answer-First 核心结论：** 本中心完整导入 **48 项合法免费与开源资源档案**（八大分类）及 **144 条原始问答**。每一项资源均严格区分 **开源桌面软件**、**免费公共网络与检测服务**、**免费基础计划 / 限时额度** 以及 **开放授权设计素材**。**查机场绝不收录任何盗版软件、破解激活码、共享付费账号或来历不明的免费机场订阅**，亦不强行将免费工具绑定机场购买。

## 一、交互式全库 48 项免费资源筛选表 {#interactive-resources}

<EntityCatalogTable kind="resources" />

## 二、九种“免费属性”与商用边界核查表 {#free-types-matrix}

| 免费类型标签 | 代表资源举例 | 常见隐藏边界与商用前必核项 |
|---|---|---|
| **开源桌面软件** | 7-Zip、VLC、OBS Studio、GIMP、Inkscape、Audacity、LibreOffice | 开源许可证不同（GPL/LGPL/MPL 等），二次分发源码与插件集成须合规 |
| **免费公共服务** | Cloudflare Speed Test、FAST.com、Google Public DNS、RIPEstat | 测速会耗费代理流量；公共 DNS 不等于加密 VPN 翻墙 |
| **免费站长与建站托管** | Google Search Console、Bing Webmaster Tools、GitHub Pages、Cloudflare Pages、VitePress、Astro、Pagefind | 受限于构建分钟数、月带宽配额与站点服务条款；Pagefind 完全离线纯静态运行 |
| **免费设计素材与字体** | Unsplash、Pexels、Pixabay、Google Fonts、Lucide、unDraw | 免费可下载 ≠ 拥有照片中人物肖像、商标或艺术品的无限制商业转售权 |
| **免费在线与办公工具** | PDF24 Tools、Squoosh、Photopea、draw.io、Excalidraw | 处理敏感合同或私人图片时优先选用本地版或纯浏览器端离线运算（如 Squoosh/Excalidraw） |
| **免费开源学习阅读** | MDN Web Docs、freeCodeCamp、MIT OCW、OpenStax、Project Gutenberg | 核对具体课程 CC 协议（如 CC BY-NC 非商用限制）与公版书跨司法辖区版权期 |
| **免费基础版网络/AI** | Proton VPN Free、Windscribe Free、ChatGPT Free、Perplexity | 免费 VPN 普遍存在节点地区极少、单月流量上限或限速限制，仅适合合规轻量测试 |
| **本地 AI 推理工具** | Ollama、LM Studio | 软件可本地免费跑，但所下载具体大模型权重（Llama/Qwen 等）各自带有独立商用许可上限 |

## 三、八大分类 48 项免费资源全量静态档案与问答 {#all-48-resources}

__FR_CATS__

## 四、免费资源常见问题 (FAQ) {#faq}

__FAQ_BLOCK__
"""
resources_body = resources_body.replace("__FR_CATS__", "\n\n".join(fr_cats)).replace("__FAQ_BLOCK__", faq_block(res_faqs))
write_md("resources/index.md", {
    "title": "免费资源分享大全（48项合法开源/测速/SEO/建站/设计/学习资源）｜查机场",
    "description": "完整导入48项合法免费资源档案（Cloudflare测速、GSC、VitePress、Pagefind、Unsplash、OBS、GIMP、MDN、Ollama等），核对开源协议与商用边界。",
    "h1": "免费资源分享中心（48 项）：合法入口、免费类型与许可核查",
    "breadcrumbTitle": "免费资源",
    "schemaType": "CollectionPage",
    "wide": True,
    "datePublished": "2026-12-09",
    "dateModified": "2026-12-11",
    "faqItems": res_faqs,
}, resources_body)
