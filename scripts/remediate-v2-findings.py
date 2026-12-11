#!/usr/bin/env python3
"""Apply V2.0 Preventive SEO/GEO/AEO Audit P1/P2 fixes across docs Markdown cleanly."""

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DATA = ROOT / "data"

affiliates = json.load(open(DATA / "affiliate-links.json", encoding="utf-8"))
ai_tools = json.load(open(DATA / "ai-tools.json", encoding="utf-8"))
resources = json.load(open(DATA / "resources.json", encoding="utf-8"))

AFF_HOSTS = set()
for a in affiliates:
    u = a.get("url") or ""
    m = re.match(r"https?://([^/#?]+)", u)
    if m:
        AFF_HOSTS.add(m.group(1).lower())


def is_affiliate_url(url: str) -> bool:
    m = re.match(r"https?://([^/#?]+)", url)
    if not m:
        return False
    return m.group(1).lower() in AFF_HOSTS


# 1. Enrich the 10 Credibility Center pages (F-P1-03 + F-P2-04)
TRUST_PAGES = {
    "about/index.md": """---
title: 关于查机场（ChaJichang · C-Insight）｜中文机场品牌研究门户
description: 了解查机场 ChaJichang（jichangc.homes）的品牌定位、查有所据理念、八大原创数据工程、全站架构地图及非官方监管边界。
h1: 关于查机场 ChaJichang：查清每一项，连接更明白
breadcrumbTitle: 关于我们
schemaType: Article
datePublished: 2026-12-11
dateModified: 2026-12-11
---

# 关于查机场 ChaJichang：查清每一项，连接更明白

**查机场（ChaJichang · C-Insight）** 是一个专注于中文网络订阅服务品牌档案查询、套餐价格口径核对、事实来源溯源与客户端兼容研究的独立技术资料门户（规范域名：`https://jichangc.homes`）。本站致力于用可复查的资料库结构替代碎片化的推荐榜单，让每一位读者在购买或升级网络服务前都能先把关键条款“查有所据”。

## 一、为什么需要“档案研究型”的查机场？

中文代理与网络服务资讯圈长期存在三项结构性痛点：**第一，定价口径混杂**——很多文章把“折合 5.6 元/月的年付均值”直接写成入门价，或者将“365 天总量包”误标为每月重置流量；**第二，性能证据脱节**——单次非晚高峰或特定运营商截图常被夸大为全天候承诺，缺乏对时间戳、并发线程与失败节点（例如 `0B` 节点）的客观保留；**第三，商业顺序与事实混排**——商业推广顺序往往与软件兼容性、退款局限和风险记录缠绕在一起，读者难以辨清哪一项来自官方条款、哪一项只是口碑转述。

为解决上述痛点，查机场建构了彼此独立的三大内容与数据支柱，并拆解为 **八大可交互原创研究工程**：
- **C-Archive（[品牌数字档案](/archive/)）**：统一归档 34 家机场品牌的实体编号、套餐目录、节点宣称与 4 家 `2026-08-09` 历史快照。
- **C-Trace（[事实溯源工作台](/facts/) 与 [证据中心](/evidence/)）**：为 374 条品牌核心字段绑定 `factId`、`sourceType`、`sourceDate` 与 `limitations`，支持一键复制标准化引文。
- **C-Timeline（[价格与版本轴](/timeline/)）**：明确划分“单时间点无趋势记录”与“多版本真实修订记录（`change-records`）”，拒绝捏造虚假价格曲线。
- **C-Check（[兼容核查](/check/) 与 [技术矩阵](/compatibility/)）**：对 28 款六大平台代理客户端、底层内核（Mihomo / Xray / sing-box）与协议栈做规则式映射，严禁把“支持 VLESS”等同于“兼容全部机场”。
- **C-Compare（[品牌事实比较](/compare/)）** 与 **C-Tools（[消费计算工具](/tools/)）**：支持 2–4 家品牌同台只看差异字段，并提供可手工复算的预算、流量周期与单 GB 成本测算。
- **C-Intel（[公开情报与风险](/intel/)）**、**C-Creator（[AI 与短剧工坊](/ai/short-drama/)）**、**C-Library（[客户端、教程与免费资源](/resources/)）**：同步覆盖 45 款通用 AI 工具、40 款短剧工具及 48 项合法开源免费资源。

## 二、全站导航指引与独立身份边界

您可以通过顶部导航栏快速切换七大主区，或直接访问 [全站 HTML 索引地图（查看全部 80 个规范页面入口 →）](/sitemap/) 与 [Pagefind 全文搜索工作台](/search/) 精确定位任意实体。

查机场不是任何官方监管机构、网络安全认证机构，亦不提供实时穿透拨测系统，不控制任何第三方机场服务端节点，亦不经手或担保用户交易资金。本站商业推荐顺序（#01 光速云至 #15 Roxi）在 [商业推广说明](/disclosure/) 中公开披露，绝不因为商业顺序而篡改未知字段、历史错误或测速图中的异常节点行。如需交流或提交新线索，请通过 [联系方式](/contact/) 与唯一官方 Telegram `@XXFF555333` 取得联系。
""",
    "methodology/index.md": """---
title: 研究方法与数据口径说明｜查机场 ChaJichang
description: 详述查机场的事实状态治理体系（来源类别、核验状态、时间状态）、价格计算公式、测速证据规则与客户端兼容性判定边界。
h1: 查机场研究方法、统计口径与核验状态治理规范
breadcrumbTitle: 研究方法
schemaType: Article
datePublished: 2026-12-11
dateModified: 2026-12-11
---

# 查机场研究方法、统计口径与核验状态治理规范

查机场在构建全站 `195` 份原始实体档案、`231` 条原始价表行与 `374` 条事实字段的过程中，严格禁止采用模糊的“亲测推荐”或单一“已认证”标签，而是以工程化的数据治理规范作为所有正文、图表与对比工具的唯一底座。

## 一、三维独立状态治理模型

每一条入库事实与每一家品牌档案都必须同时声明以下三个彼此正交的状态字段，互不替代：
1. **来源类别（`sourceType`）**：明确划分 `measured`（留存带时间戳原始图片）、`vendor_reported`（品牌资料或控制台说明）、`user_supplied`（用户提交文字记录，如 2026-10-19 光速云非晚高峰文字样本）、`editorial`（编辑基于多份公开资料交叉整理）与 `historical`（2026-08-09 旧版快照资料）。“已读取文件”只证明文档存在，不等于当前线上权益已经实测验证。
2. **核验状态（`verificationStatus`）**：区分为 `pending`（已按原档导入待发布前独立复核）、`conflict`（多份原始资料数值或条件存在冲突，已在 `data/data-conflicts.json` 与 [C-Intel](/intel/) 逐条立档保留正反证据）、`historical`（停留在历史时间点的档案）与 `unknown / not_tested`（未见可靠资料或未实测，**绝不用其他品牌均值填充**）。
3. **证据审核标志（`reviewStatus`）**：针对 `23` 份原始截图（包含 `2026-08-11` 16 份 PNG、`2026-07-18` 无忧链接 2 份 JPG 及 `2026-08-19` 光速云 5 份 JPG），当前全部保持 `review-required` 状态并在前端保留完整测试日期、并发线程数、失败节点 (`0B`) 与跨批次口径差异提示，未经人工最终确认绝不改为永久性认证标志。

## 二、消费财务与流量周期计算准则

为防止常见计算误导，[消费计算中心](/tools/) 与 [价格库](/prices/) 统一执行五条刚性算式：
- **年付折算月价** `=` 已知官方年付实付总额 ÷ 12；当某档案仅记载折合月价（如大佬云等 7 家标注约 `5.6–14 元/月`）而缺失官方收银台总价时，系统强制将总价留空并拒绝用 `折算价 × 12` 反推。
- **月付连续年度预算** `=` 单月实付金额 × 12（显式注明假设连续 12 个月购买且商家未调价）。
- **周期名义流量成本** `=` 周期实际支付总额 ÷ 周期明确可用的名义总流量（例如年付月重置 `69GB/月` 按全年 `828GB` 名义流量分摊，未考虑实际用不完作废与高倍率扣除）。
- **一次性套餐预计可用月数** `=` 一次性总流量 ÷ 用户输入的月均估算用量（纯数学估算，不代表商家运营年限担保）。
- **AI 短剧预算公式** `=` 成片总秒数 × 生成及返工系数 × 每秒估算单价 + 未重复计入的会员、音频与人力摊销；全部默认数字均为纯教学示例。

## 三、兼容性判定与跨时间点历史记录边界

在 [C-Check 核查台](/check/) 中，任何“支持某协议”的记录都不直接等同于“支持某客户端的任意旧版本或某品牌的全部套餐”；只有同时满足协议层、订阅格式层与套餐层依据才标为支持。在 [C-Timeline 时间轴](/timeline/) 中，若某价格字段仅有单一快照时间点，界面强制标记 `single_point_no_trend`，严禁绘制涨跌曲线或编造升降幅结论。
""",
    "editorial-policy/index.md": """---
title: 编辑原则与内容质量标准｜查机场 ChaJichang
description: 公开查机场的内容生产准则：Answer-First 直接回答、实体跨库去重、拒绝机械换词与虚假评分、历史档案严格隔离。
h1: 查机场编辑原则与事实真实性准则
breadcrumbTitle: 编辑原则
schemaType: Article
datePublished: 2026-12-11
dateModified: 2026-12-11
---

# 查机场编辑原则与事实真实性准则

查机场（ChaJichang）的全部评测、百科百科条目、专题指南与故障诊断文档均受同一套公开编辑准则约束，以确保人工读者、站内 Pagefind 索引以及现代搜索引擎对同一实体的理解保持一致与诚实。

## 一、Answer-First 与直接可验证结论

所有深度品牌页与核心技术专题（包括 [网络百科](/network/)、[IEPL/IPLC 专项](/network/iepl-iplc/)、[故障诊断](/diagnostics/) 与 [预算研究](/prices/)）均要求在页面首屏醒目区块用一句话给出直接答案，必须包含五项核心要素：**明确主体名称**、**具体数值与货币/流量单位**、**付款或重置周期**、**原始资料日期/来源属性** 以及 **明确局限条件**（例如是否含未核验条款、是否排除历史数据）。

## 二、五条“零虚构”编辑红线

1. **禁止虚构综合评分或推荐星级**：本站不给 34 家机场打任何主观“8.9 分”“稳定性 5 星”标签；衡量信息是否充分只看事实覆盖数量，而资料覆盖完整度绝不作为服务质量或安全背书。
2. **禁止编造“亲自购买下单或长期使用体验”**：除非取得并保留带时间戳、测试工具与网络环境的真实测速证据，否则所有内容只陈述“原始档案记载”“资料对比”或“公开技术原理”，绝不以第一人称假冒亲身长期消费体验。
3. **禁止机械批量换词**：对于 34 家品牌与 4 类延伸库，每篇独立文章均须突出该实体真实存在的区别点（例如光速云 7 档与多批次截图、快狸一次性套餐订阅限制、小明 Cloud 365 天总量口径、神行加速新客 7 折不保续费），绝不套用同一模板替换品牌名称批量铺页。
4. **禁止将历史档案与在售榜混排**：`2026-08-09` 的 4 家历史归档（宇宙云、灵动云、浪网、边缘节点）只用于价格历史与版本对比，绝不混入现行月付/年付推荐榜。
5. **禁止发布绕过平台合规限制与盗版内容**：在 [AI 工具中心](/ai/)、[AI 短剧工坊](/ai/short-drama/) 与 [免费资源中心](/resources/) 中，只提供官方合法入口与公开许可证说明，明确拒绝任何共享账号、破解客户端、伪造资质或规避平台风控教程。

## 三、跨库实体去重与冲突并列展示规则

跨软件库产品（如出现在 AI 工具、免费资源与 AI 短剧中的 Canva AI、Audacity、Runway、ElevenLabs、Kling 等 `17` 项实体）在底层共享稳定 ID 与规范页面，而严格禁止错误合并性质不同的产品与服务层（例如 **即梦 AI ≠ Seedance 底层模型**、**Google Flow ≠ Veo 模型**、**剪映 ≠ CapCut 国际版权益**）。当两份资料发生数字矛盾（全库已审计 `14` 项冲突）时，编辑团队采取“详细结构化价格表优先于旧短句摘要，同时在页面保留旧口径证据与修正说明”的双轨展示策略。
""",
    "disclosure/index.md": """---
title: 商业推广与联盟佣金披露声明｜查机场 ChaJichang
description: 详细披露查机场商业推荐顺序、联盟推广链接属性（rel=nofollow sponsored noopener）、佣金关系及与客观研究完全隔离的原则。
h1: 商业推广关系与联盟佣金透明披露
breadcrumbTitle: 商业推广说明
schemaType: Article
datePublished: 2026-12-11
dateModified: 2026-12-11
---

# 商业推广关系与联盟佣金透明披露

为了维持长期的数据核查、服务器静态托管与站点编辑研发成本，**查机场（ChaJichang）** 在部分品牌页面与指定推荐位中使用了商业联盟推广链接。本站将商业合作规则、排序边界与读者资金利益完全公开披露如下：

## 一、固定商业推荐顺位与独立性边界

- **指定商业顺位（#01–#15）**：首页与 [机场推荐专题](/recommend/) 中的前 15 家展示列表属于本站预设的商业推广排序，其中 **第 01 位固定为第一主推品牌光速云**，其余顺序依次为暮光加速（#02）、飞猫云（#03）、微风网络（#04）、大佬云（#05）、星岛梦（#06）、极连云（#07）、速界（#08）、隐形人（#09）、U1S1（#10）、唯兔云（#11）、光年梯（#12）、快狸（#13）、二猫云（#14）与 Roxi（#15）。
- **明确边界声明**：该商业顺序 **不构成** 节点速度、稳定性、安全系数、售后服务或性价比的客观排名；第 16 至第 30 位普通收录品牌（以及 4 家 `2026-08-09` 历史归档）同样完整建立数字档案并参与客观结构化检索。
- **用户计算与筛选隔离**：当您在 [C-Archive](/archive/)、[价格库](/prices/) 或 [预算计算器](/tools/) 中主动筛选或排序时，站内绝不根据商业佣金比例动态改变价格排名或篡改计算公式。

## 二、推广链接规范属性、原始码保留与披露标识

- **外链标准 HTML 属性**：站内全部指向被推广品牌的商业外链均严格绑定 `target="_blank"` 与 `rel="nofollow sponsored noopener"`，并在 [优惠与注册入口总表](/offers/) 及每个品牌 CTA 附近明确标注：**“含推广链接，通过链接注册可能为本站带来佣金。”**
- **原始 URL 与优惠码原貌保留**：查机场完整保留了原始档案提供的推广链接域名、Hash 路由、查询参数、大小写邀请码及品牌优惠码（例如光速云 `AMM`、暮光 `muguang5555`、Roxi 邀请码 `leon`），**绝不私自篡改参数，亦不沿用其他站点过期代码**。对于存在历史语法错误（如 `https://https://`）或属于 `2026-08-09` 历史归档的品牌，本站已主动暂停商业购买按钮（CTA），只保留溯源记录。
- **对读者定价的影响**：通过联盟推广入口注册通常不会抬高服务商对普通用户公开标示的套餐价格；但若您发现结账实付金额异常或某优惠码失效，请以品牌官方结算界面为准，切勿强行下单。

## 三、绝不因商业关系作出的五项承诺

查机场承诺绝不会因为任何品牌的商业推荐地位而：（1）隐藏其测速截图中的 `0B` 故障节点或高延迟节点；（2）将“部分高价档 IPLC”夸大成“全站最低价套餐标配”；（3）删改其适用限制与资料冲突记录；（4）为未提供测试证据的品牌伪造测速图表；（5）擅自替服务商承诺“7 天无条件退款”“绝对零记录隐私”或“100% 永不断流”。
""",
    "privacy/index.md": """---
title: 隐私政策与本地数据说明｜查机场 ChaJichang
description: 说明查机场纯静态架构的隐私处理原则：零用户账号收集、零私人订阅地址读取、localStorage本地存储仅用于搜索与比较暂存。
h1: 隐私政策与浏览器本地存储说明
breadcrumbTitle: 隐私政策
schemaType: Article
datePublished: 2026-12-11
dateModified: 2026-12-11
---

# 隐私政策与浏览器本地存储说明

**查机场（ChaJichang · `https://jichangc.homes`）** 高度重视访客的浏览隐私与网络凭据安全。本站整体基于 VitePress 构建为纯粹的前端静态网页，不设用户注册登录系统，亦不建立自建后端用户数据库。

## 一、本站主动避免采集的五类敏感信息

在您使用查机场全站文章、筛选工具、兼容核查与故障诊断功能期间，本站 **绝不索取、亦不具备后端通道收集** 以下信息：
1. **私人机场订阅地址（Subscribe URL / Clash YAML 原文）**、节点密钥、代理账号与登录密码；
2. **手机号码、真实姓名、身份证件、微信号或支付银行卡号**；
3. **本机局域网配置文件、路由器管理凭据或本地软件运行日志**；
4. **个人访问历史与预算计算参数上传**：所有在 [预算与单价计算器](/tools/) 及 [AI 短剧成本计算器](/ai/short-drama/cost/) 中输入的数字全部只在您当前浏览器的内存中即时运算，刷新即止，绝不向外部 API 或服务器提交；
5. **跨站行为画像追踪**：本站严格不植入用于跨站广告追踪或用户画像定价（“大数据杀熟”）的脚本。

## 二、浏览器本地存储（`localStorage`）的最小化用途

为提升工具交互体验，部分前端工作台会在您主动操作时读取或写入浏览器原生的 `localStorage`（这些数据仅保存在您自己的电脑或手机浏览器中，本站管理员完全无法查看）：
- **最近检索历史**：在全局 [Pagefind 中文搜索](/search/) 中暂存您最近输入过的站内关键词，方便二次点击回溯；您在搜索弹窗或搜索页中可随时点击 **「清除记录」** 一键彻底删除。
- **对比品牌组合**：在 [C-Compare 品牌对比工作台](/compare/) 中点击 **「保存当前组合」** 后，浏览器会记录您勾选举列的 `ci_compare_slugs` 数组，便于下次访问快速恢复同一组品牌对照。

## 三、外部链接、开源仓库与第三方平台说明

当您点击站内包含的外部参考入口——包括服务商推广注册页面、GitHub 代理客户端开源仓库（如 Clash Verge Rev / v2rayN / sing-box）或国际 AI 工具官网时，您将被安全引导至独立的第三方域名（均配备 `rel="noopener noreferrer"` 或 `rel="nofollow sponsored noopener"` 阻止新开标签页通过 `window.opener` 反向访问当前页面）。一旦进入第三方网站，您的访问安全、Cookie 与账户资料即由该第三方服务商自身的隐私政策约束，查机场无法干预或承担第三方平台的隐私处理责任。如您通过 Telegram `@XXFF555333` 提交纠错或证据图片，请务必提前对订单号、订阅地址及个人昵称进行充分打码脱敏。
""",
    "terms/index.md": """---
title: 服务条款与使用规范｜查机场 ChaJichang
description: 使用查机场ChaJichang资讯、计算工具、兼容矩阵及公开文档的合法边界、内容复用原则与权利声明。
h1: 查机场服务条款与网站使用规范
breadcrumbTitle: 服务条款
schemaType: Article
datePublished: 2026-12-11
dateModified: 2026-12-11
---

# 服务条款与网站使用规范

欢迎访问 **查机场（ChaJichang · `https://jichangc.homes`）**。继续浏览或使用本站提供的文档检索、价格对照、兼容查询与预算测算功能，即表示您理解并同意遵守以下基于客观资料研究与合规安全的使用规范：

## 一、站点信息服务性质界定

1. **资料研究而非产品经销**：查机场是第三方网络信息检索与科普研究平台，**既不直接出售任何网络代理节点与软件授权**，亦不代管任何机场订阅账户或 AI 平台会员账户。
2. **工具输出结果性质**：本站提供的 [C-Check 兼容核查](/check/) 属于基于既定品牌与客户端规则表的静态规则推理工具，而非实时设备探测程序；消费预算与 AI 短剧成本计算器输出的所有数值均为数学公式演示或基于既有档案的辅助参考，最终交易金额与产品适用性必须以第三方服务商官网实时结账页与服务条款为准。

## 二、合法合规使用红线（禁止用途）

本站明确要求所有访客严格在合法合规框架下参考技术与资源资料，严禁将本站文档及工具用于或衍生出以下行为：
- 绕过政府法律法规、监管限制或网络平台明确的区域、账户、年龄、人机验证（CAPTCHA）与付费授权屏障；
- 从事盗版软件破解分发、共享/倒卖他人苹果 ID 或 AI 会员凭据、未经授权批量采集与滥用网络服务；
- 将本站展示的第三方开源项目描述或短剧工具教程用于生成侵权、虚假仿冒、未授权人声克隆或侵犯他人肖像权/原著著作权的商业作品。

## 三、站内原创研究、引用规则与外部链接责任

查机场站内由编辑与工程团队原创整理的 34 篇品牌研究正文、12 专题长文、对比分析矩阵、`Archive Intelligence` 视觉徽标及结构化事实汇总，允许读者、技术博主或研究人员以规范引用形式（注明实体名称、来源标签、资料日期及本站规范 URL，可直接在 [C-Trace](/facts/) 一键复制）进行合法摘要与学习交流；禁止对全站进行未授权的镜像克隆、商业兜售或抹除数据源属性后以“本站官方实测”名义误导他人。本站保留依据核查新证据对站内任何历史记录、链接有效性、优惠状态及页面结构进行随时修订、标注冲突或下线整理的权利。
""",
    "disclaimer/index.md": """---
title: 免责声明与风险提示｜查机场 ChaJichang
description: 明确说明查机场套餐价格时效性、历史测试截图边界、第三方运行稳定性风险、以及 AI/短剧预算与版权免责范围。
h1: 免责声明与消费风险特别提示
breadcrumbTitle: 免责声明
schemaType: Article
datePublished: 2026-12-11
dateModified: 2026-12-11
---

# 免责声明与消费风险特别提示

在参考 **查机场（ChaJichang）** 提供的品牌数字档案、套餐价表、客户端兼容性说明及 AI/免费资源资料作出任何消费、下载或技术部署决策之前，请务必逐条阅读并充分理解以下免责声明：

## 一、套餐在售状态与价格动态变动免责

- **档案非实时爬虫同步**：本站收录的 `231` 条原始含价表格记录与 `243` 条结构化套餐主要来源自归档资料与公开页面核对，分别记录于 `2026-08-09`（历史库）与 `2026-12-09`—`2026-12-11`。由于代理服务商与国际 AI 平台均可能随时下架促销套餐、修改流量倍率、重置规则或停用优惠码，本站展示的价格、折合月价及优惠码（含 `AMM`、`muguang5555` 等）仅反映对应记录时点状态，**购买时务必以服务商官方网站实时结算页面为准**。
- **一次性与年付周期风险**：“永久流量 / 不限时”套餐在行业内仅指所购额度不按自然月清零，绝不构成对商家永久持续运营的法律或资金保证；部分标注 `2026-08-09` 历史档案的 4 家品牌已被暂停站内购买引导。

## 二、测速截图、节点数与解锁能力免责

- **单次快照局限性**：全库留存的 23 张原始节点测速与流媒体解锁截图（含 `2026-08-11` 与 `2026-08-19` 批次）以及 2026-10-19 光速云非晚高峰文字记录，均受限于当时的测试节点池、特定宽带运营商（如长沙电信/广西移动）、本地硬件并发线程数及目标平台瞬时风控策略。任何历史吞吐速度或 OpenAI/Gemini/Netflix 解锁状态，**均不能保证您当前所在地、宽带线路或未来时段的实际访问体验**。
- **节点标称端口不等于个人独占带宽**：资料中的 `2.5Gbps` 端口或节点数量仅反映服务商对外公布的硬件集群规格，多人并发使用下的真实体验会存在客观波动。

## 三、第三方服务安全、资金交易与软件安装免责

查机场对第三方机场服务商提供的服务可用性、隐私政策、售后退款执行及突发停运不承担任何直接或连带经济赔偿责任；您与服务商之间发生的所有购买与客服沟通均属您与对应服务商之间的独立行为。同时，针对代理客户端与免费开源软件，请务必通过官方代码仓库或正版应用商店核对文件签名后安装，因下载来源不明第三方篡改包导致的设备数据损坏或凭据泄露风险由下载方自行承担。
""",
    "contact/index.md": """---
title: 联系我们与官方联络渠道｜查机场 ChaJichang
description: 查机场唯一官方联系入口：Telegram @XXFF555333（支持品牌资料更新提交、原始证据投稿、内容纠错与商业披露核对）。
h1: 联系查机场 ChaJichang
breadcrumbTitle: 联系方式
schemaType: Article
datePublished: 2026-12-11
dateModified: 2026-12-11
---

# 联系查机场 ChaJichang

**查机场（ChaJichang · C-Insight）** 为保障信息核对渠道的单一性与可追溯性，目前只设立一个公开授权的官方即时通讯入口，未在其他社交平台委托私人代理或开设多个同名人头账号：

- **唯一指定 Telegram 联系方式**：`@XXFF555333`
- **直达对话入口**：[https://t.me/XXFF555333](https://t.me/XXFF555333){target="_blank" rel="noopener noreferrer"}

## 一、四类欢迎联系的官方事务

1. **品牌公开资料提交与版本修正**：如果某品牌的官方域名迁移、套餐价格增减、折扣条件明晰或客户端支持范围发生官方更新，欢迎提供官网控制台截图或官方发布链接，本站核查后将同步写入 `data/change-records.json` 与对应品牌 [C-Timeline 时间轴](/timeline/)。
2. **原始测试截图与真实环境证据补充**：若希望补充具备明确网络环境描述（地区、宽带运营商、客户端工具、测试协议及完整日期时间戳）的测速与平台解锁截图，经脱敏与真实性核对后可按独立批次入库归档，并保留原始提供者署名口径。
3. **页面事实错误、断链与翻译纠错**：请参阅 [内容纠错反馈指南](/corrections/) 附上规范 URL、事实 ID 与公开佐证，我们会优先处理事实准确性反馈。
4. **商业推广信息与披露合规核对**：仅限于已有或拟定商业展示位的基础资料准确度确认与合规披露沟通，本站不接受通过付费要求删除既有冲突记录或隐藏历史 `0B` 测试节点的要求。

## 二、安全联络防骗提示（必读）

为保护您的隐私与财产安全，请牢记以下原则：
- 在与 `@XXFF555333` 发送任何截图或文字描述前，**请务必提前涂抹或删除您的个人邮箱、账户 ID、订单流水号及私人订阅配置链接（URL Token）**；
- 查机场官方人员绝不会主动向您私信索要代理订阅地址、支付密码、苹果 ID 密码或推荐向私人账户转账代购套餐；
- 站点自身与官方沟通通道完全分开，任何非通过 `@XXFF555333` 与官方仓库发出的“查机场认证证明”均属冒充。
""",
    "corrections/index.md": """---
title: 内容纠错与事实修订机制｜查机场 ChaJichang
description: 提交查机场页面错误、过时套餐、失效推广链接或客户端版本变更的标准流程与 SLA 处理准则，保留前后修订快照。
h1: 内容纠错与事实修订反馈机制
breadcrumbTitle: 内容纠错
schemaType: Article
datePublished: 2026-12-11
dateModified: 2026-12-11
---

# 内容纠错与事实修订反馈机制

网络订阅服务套餐、代理客户端开源仓库、国际 AI 工具地区政策及免费软件许可证均处于高频动态演变中。为确保站内 `34` 家品牌档案、`28` 款客户端与 `195` 份原始实体保持最高真实度，**查机场（ChaJichang）** 设立公开、可留痕的内容纠错与增量修订机制，绝不静默篡改或销毁既有版本线索。

## 一、纠错报告建议包含的五项核心信息

为避免无效沟通并加快核验速度，请您在向我们提交错误修正时尽量提供：
1. **发生错误的页面规范地址与事实 ID**：例如某品牌档案页 URL（如 `/brands/guangsuyun/`），或直接在 [C-Trace 事实工作台](/facts/) 点击「复制事实引用」直接粘贴完整 `factId`。
2. **明确指出的问题类别**：是价格数值与官网不符、已停售套餐未标注历史、新旧入口域名变更、客户端官方仓库迁移，还是文档公式/锚点排版错误。
3. **可被独立查证的公开证据**：官网定价页截屏、开发者 GitHub Release 发布页链接、或附带清晰网络环境与日历年份日期的脱敏实测图。
4. **问题观察时间点与适用范围**：例如明确注明变更仅影响“季付套餐”，还是涉及“全平台所有客户端”。
5. **发送通道**：直接发往唯一指定 Telegram 账号 [@XXFF555333](https://t.me/XXFF555333){target="_blank" rel="noopener noreferrer"}。

## 二、审核处理与版本留痕规则

- **先入冲突记录，再统一覆盖更新**：一旦发现可靠新证据与站内旧档案不符但尚待进一步交叉确认时，我们会第一时间将矛盾点登记进 `data/data-conflicts.json` 与对应品牌“档案冲突与核查特别记录”模块，并将状态标为 `conflict`；确认无误后正式更新当前展示值。
- **保留历史快照与公开变更日志**：任何真实发生的套餐价位变更、仓库迁移（参考 `FlClash` 从原仓库迁移至 `github.com/concord-net/FlClash` 的先例）都会在 [C-Timeline 时间轴](/timeline/)、[历史价格](/prices/history/) 与 [站点更新记录](/changelog/) 同步新增一条结构化修订日志，方便后续读者追溯前因后果。
- **拒绝非公开证据干预**：任何仅以“口头声称已升级更好”而无法提供公开控制台或书面说明的删改请求均不予受理；本站亦不因商业合作而隐瞒客观存在的历史错误记录。
""",
    "changelog/index.md": """---
title: 更新记录与资料版本日志｜查机场 ChaJichang
description: 查机场真实资料更新日志：记录原始母档案导入、数据冲突审计、品牌表修订、内容深度扩写及预防性审计修复里程碑。
h1: 更新记录与站点版本日志
breadcrumbTitle: 更新记录
schemaType: Article
datePublished: 2026-12-11
dateModified: 2026-12-11
---

# 更新记录与站点版本日志

> **真实日期守则：** 本页面仅记录在库内真实发生的数据导入、结构化修订与工程质量里程碑；查机场严禁每次运行构建脚本时自动将全部页面的更新日期刷成构建当天，确保每一条日期变更都具备真实的修改记录支撑。

## 一、2026-12-11 工程与资料里程碑清单

### 阶段 C｜预防性 SEO/GEO/AEO 审计与工程质量加固
- **34 家全库优惠码完整对齐**：修正原始导入器提取逻辑，从 C 节事实表补充归档 `32` 家品牌真实优惠码与邀请码（含光速云 `AMM`、暮光 `muguang5555`、Roxi `leon` 等），覆盖首页、`/offers/`、`/recommend/`、`/compare/` 与各品牌详情页并上线一键复制功能。
- **前端性能拆包与长 URL 表格防护**：将 15 个互动组件改造为异步按需分包并在 `vite.config` 中拆分大型 JSON 数据分片，彻底消除 `> 500 kB` 单体块；规范桌面端 `316px` Mega Menu 宽度与点击即时收起交互；优化 `/offers/` 长域名表格防止序/品牌列折行挤压。
- **技术链接与信任页面合规整改**：清除跨库实体锚点失效（`/ai/#ai-canva-ai` 与 `/resources/#audacity`）、将 34 个品牌页中间面包屑直接指向 `/archive/`、全量清洗邻接中文标点的裸 URL 并补全外链 `rel` 属性，同时扩充可信度中心 10 篇实质治理文档。

### 阶段 B｜全站一级与二级专题内容矩阵万字级扩充
- 完成全站 `7` 个一级专题、`22` 个二级群集页及光速云旗舰页（共 `31` 篇核心内容）的深度实务改写（达 `8,028–25,814` 非空白字符）与 `4` 个预算成本计算器页面扩充（`3,137–3,360` 字符），全部核心数据表格、28 客户端、45 AI 工具、48 免费资源与 40 短剧工具同步落盘为无需 JavaScript 即可完整读取的静态 HTML，同步将 `FAQPage` JSON-LD 覆盖至 `65` 个页面。

### 阶段 A｜统一数据底座与八大原创研究工程初始化（`indexable: false`）
- 完整导入 `34` 家机场品牌（`15` 商业推荐 + `19` 其他收录，含 `4` 家 `2026-08-09` 历史归档）、`231` 条原始价表行、`243` 条结构化套餐、`374` 条品牌事实、`707` 条原生问答与 `2,748` 组候选关键词。
- 分批入库 `23` 份实测与解锁截图证据（`2026-08-11` 16 份 PNG、`2026-07-18` 无忧链接 2 份 JPG、`2026-08-19` 光速云 5 份 JPG），统一标记 `review-required`。

## 二、已审计的档案内容修订明细（`data/change-records.json`）

| 修订记录 ID | 实体名称 | 变更属性 | 修订前口径 | 当前归档口径 | 修订原因 |
|---|---|---|---|---|---|
| `chg-guangsuyun-01` | [光速云](/brands/guangsuyun/) | 套餐目录完整度 | 专项文档 4 档摘要 | 完整归档 7 档（含流光/量子/无界）+ 首页固定 4 档 | 双原始资料交叉核对 |
| `chg-breezenet-01` | [微风网络](/brands/breezenet/) | 基础年付/月付价表 | 旧摘要口径 | 详细价表 `137元/年 (100GB/月)` 与 `27元/月 (200GB)` | 以完整价表覆盖旧摘要并保留历史溯源 |
| `chg-invisible-01` | [隐形人](/brands/invisible/) | 入门月付流量 | 旧摘要 `100GB/月` | 详细价表 `24元/月 · 144GB/月` | 详细价表口径修正 |
| `chg-civetnet-01` | [灵猫网络](/brands/civetnet/) | 入门月付价格与流量 | 旧摘要 `19元` 档 | 详细价表 `25元/月 · 150GB/月` | 详细价表核对更新 |
| `chg-flclash-01` | [FlClash](/clients/#flclash) | 官方仓库迁移 | `chen08209/FlClash` | `concord-net/FlClash` | `2026-12-09` 核验原仓库跳转新地址 |
""",
}

for rel, content in TRUST_PAGES.items():
    p = DOCS / rel
    p.write_text(content.strip() + "\n", encoding="utf-8")

# 2. Ensure docs/ai/index.md and docs/resources/index.md have explicit {#entityId} heading IDs
def add_heading_ids(md_path: pathlib.Path, items: list, id_key: str):
    txt = md_path.read_text(encoding="utf-8")
    by_code = {it["rawCode"]: it[id_key] for it in items}
    new_lines = []
    for line in txt.splitlines():
        m = re.match(r"^(####\s+(AI-\d{3}|FR-\d{3})\s+·\s+.+?)(?:\s+\{#[^}]+\})?\s*$", line)
        if m and m.group(2) in by_code:
            line = f"{m.group(1)} {{#{by_code[m.group(2)]}}}"
        new_lines.append(line)
    md_path.write_text("\n".join(new_lines) + "\n", encoding="utf-8")

add_heading_ids(DOCS / "ai/index.md", ai_tools, "toolId")
add_heading_ids(DOCS / "resources/index.md", resources, "resourceId")

# 3. Clean ALL bare URLs across every docs/**/*.md outside frontmatter, fenced code, inline code, and existing []() links
def sanitize_markdown_line(line: str) -> str:
    # Protect https://https:// literal conflict example in prose
    line = re.sub(r"(?<!`)https://https://", "`https://https://`", line)
    line = re.sub(r"(?<!`)https://jichangc\.homes/brands/\{slug\}/", "`https://jichangc.homes/brands/{slug}/`", line)

    # Split line into protected spans (`...`, [...](...){...}, [...](...), <...>) and plain prose spans
    token_re = re.compile(r"(`[^`]+`|\[[^\]]+\]\([^)]+\)(?:\{[^}]+\})?|<[^>\s]+>)")
    parts = token_re.split(line)
    url_re = re.compile(r"https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+")
    out = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            # Check if existing [url](url) is missing {target="_blank" ...}
            m_link = re.match(r"^(\[[^\]]+\]\((https?://[^)]+)\))$", part)
            if m_link and not m_link.group(2).startswith("https://jichangc.homes"):
                u = m_link.group(2)
                rel = "nofollow sponsored noopener" if is_affiliate_url(u) else "noopener noreferrer"
                out.append(f'{m_link.group(1)}{{target="_blank" rel="{rel}"}}')
            else:
                out.append(part)
            continue

        # Plain prose: replace any bare http(s)://... cleanly
        def _repl(m):
            u = m.group(0)
            # Strip trailing ASCII punctuation that shouldn't belong unless part of valid URL
            while u.endswith((".", ",", ";", ")", "]", ":")):
                u = u[:-1]
            rel = "nofollow sponsored noopener" if is_affiliate_url(u) else "noopener noreferrer"
            return f' [{u}]({u}){{target="_blank" rel="{rel}"}} '

        replaced = url_re.sub(_repl, part)
        replaced = re.sub(r":\s+\[", ": [", replaced)
        replaced = re.sub(r"：\s+\[", "：[", replaced)
        replaced = re.sub(r"(\S) {2,}(\S)", r"\1 \2", replaced)
        out.append(replaced)
    return "".join(out)


md_updated = 0
for md in sorted(DOCS.rglob("*.md")):
    raw = md.read_text(encoding="utf-8")
    m_fm = re.match(r"^(---\n.*?\n---\n)(.*)$", raw, flags=re.S)
    if m_fm:
        fm_part, body_part = m_fm.group(1), m_fm.group(2)
    else:
        fm_part, body_part = "", raw

    in_fence = False
    new_body_lines = []
    for line in body_part.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            new_body_lines.append(line)
            continue
        if in_fence or line.lstrip().startswith("<"):
            new_body_lines.append(line)
            continue
        new_body_lines.append(sanitize_markdown_line(line))

    new_raw = fm_part + "\n".join(new_body_lines) + "\n"
    if new_raw != raw:
        md.write_text(new_raw, encoding="utf-8")
        md_updated += 1

print(f"Remediation complete: enriched 10 Trust pages, added AI/FR heading IDs, sanitized {md_updated} Markdown files.")
