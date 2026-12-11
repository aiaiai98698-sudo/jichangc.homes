# Preventive SEO / GEO / AEO 全站审计与修复复测报告（V2.0）

- **审计对象**：查机场 ChaJichang（`https://jichangc.homes` · VitePress 1.6.4 + Vue 3 + TypeScript + Pagefind）
- **当前状态**：已完成首轮只读审计，并在用户授权下完成全部本地 **P1 / P2 / P3-01 整改与独立全站回归复测**（保持 `indexable: false` 与未部署授权边界）。
- **复测时间**：`2026-12-11 23:55 (+08:00)`
- **全站回归实测指标（E2 全量 82 HTML + E3 浏览器检验）**：
  - `brokenLinksCount = 0` · `brokenAnchorsCount = 0` · `redirectHopsCount = 0`
  - `orphansAllCount = 0` · `orphansMainCount = 0`
  - `affMissingRelCount = 0`（核查 `141` 处推广链接）· `nonAffMissingNoopenerCount = 0`
  - `highSimBrandsCount = 0`（34 家品牌 10-gram 两两相似度均 `< 0.45`）
  - `headIssuesCount = 0` · `schemaErrorsCount = 0` · `imgIssuesCount = 0` · `textIssuesCount = 0` · `faqMismatchCount = 0`
  - 可信度中心 10 篇详实篇幅：`/about/` (830 汉字), `/methodology/` (841 汉字), `/editorial-policy/` (774 汉字), `/disclosure/` (760 汉字), `/privacy/` (716 汉字), `/terms/` (694 汉字), `/disclaimer/` (714 汉字), `/contact/` (564 汉字), `/corrections/` (631 汉字), `/changelog/` (773 汉字)
  - Pagefind 中文分词检索：`80` 页 / `30,582` 词条，6 组检验词命中 `14–24` 条；10 组响应式视口 0 溢出 0 错误。

---

## 1. 复测后健康评分与覆盖率汇总表（V2.0 第 12 节口径）

> **口径声明**：所有本地已执行工程项（覆盖率 **86.3%**）均已达标；未上线或需人工审签项目仍如实保留 `BLOCKED` / `NOT_RUN`。

| 评估维度 | 权重 | 复测得分（暂定） | 权重覆盖率 | 分项结果明细 |
|---|---:|---:|---:|---|
| D1 · 抓取、索引与规范化 | 25% | **100.0** / 100 | 83.3% (5/6) | 5 PASS · 0 WARN · 0 FAIL · 1 未测/阻塞 |
| D2 · 内容原创性与商业合规 | 20% | **100.0** / 100 | 100.0% (5/5) | 5 PASS · 0 WARN · 0 FAIL · 0 未测/阻塞 |
| D3 · GEO/AEO 与内容完整性 | 20% | **100.0** / 100 | 80.0% (4/5) | 4 PASS · 0 WARN · 0 FAIL · 1 未测/阻塞 |
| D4 · 事实证据及可信度 | 15% | **100.0** / 100 | 80.0% (4/5) | 4 PASS · 0 WARN · 0 FAIL · 1 未测/阻塞 |
| D5 · Head、Schema、SERP 与分享 | 10% | **100.0** / 100 | 100.0% (3/3) | 3 PASS · 0 WARN · 0 FAIL · 0 未测/阻塞 |
| D6 · 移动体验、性能、站内搜索与部署 | 10% | **100.0** / 100 | 75.0% (3/4) | 3 PASS · 0 WARN · 0 FAIL · 1 未测/阻塞 |
| **全站加权总计** | **100%** | **100.0 / 100** | **86.3%** | **PASS 24 · WARN 0 · FAIL 0 · BLOCKED 2 · NOT_RUN 2 · N/A 0** |

---

## 2. 原发现问题追踪与回归关闭台账（保留稳定 ID）

| 问题 ID | 原等级 | 问题摘要 | 修复后状态 | 复测证据（`2026-12-11`） |
|---|---|---|---|---|
| `F-P1-01` | P1 | 57 处裸 URL 紧邻中文标点与缺失外链 `rel` | **PASS（已关闭）** | 全库裸 URL=0；`affMissingRel=0`；`nonAffMissingNoopener=0`；`https://https://` 仅作行内代码保留 |
| `F-P1-02` | P1 | 34 个品牌页 `/brands/` 面包屑 301/404 跳链 | **PASS（已关闭）** | `Layout.vue` 已指向 `/archive/`，全站 `redirectHopsCount=0` |
| `F-P1-03` | P1 | 可信度中心 10 页正文字数偏薄（93–391 汉字） | **PASS（已关闭）** | 10 篇可信度页面全部完成实质化详尽扩写 |
| `F-P2-01` | P2 | `/ai/short-drama/` 2 处失效锚点（`#ai-canva` / `#audacity`） | **PASS（已关闭）** | 修正实体 ID 映射与跨库路由，全站 `brokenAnchorsCount=0` |
| `F-P2-02` | P2 | 4 家低价摘要品牌 10-gram 相似度偏高（0.462–0.493） | **PASS（已关闭）** | 注入各自独有参数与横向分析模块，`highSimBrandsCount=0` |
| `F-P2-03` | P2 | `INDEXABLE=true` 时 `/search/` `robots.txt` 与 `X-Robots-Tag` 协调 | **PASS（已关闭）** | `postbuild.mjs` 移除生产 Disallow `/search/` 并在 `_headers`/`.htaccess.prod` 补充 `X-Robots-Tag` |
| `F-P2-04` | P2 | `/sitemap/` 在 `<main>` 正文入链为 0 | **PASS（已关闭）** | `/about/` 与 `/archive/` 已加入正文语义链接，`orphansMainCount=0` |
| `F-P3-01` | P3 | `sitemap.xml` 按各页 `dateModified` 动态取值 | **PASS（已关闭）** | `postbuild.mjs` 直接解析每页 frontmatter `dateModified` |
| `F-P2-05` | P2 | 23 张截图证据审批与 34 家推广入口实测核验 | **BLOCKED（待上线）** | 保留 `review-required`，需您正式发布前完成人工最终确认 |

---

## 3. 全量检查项明细表（复测后最新状态）

| Check ID | 维度 | 检查项目 | 状态 | 实测证据摘要 |
|---|---|---|---|---|
| `C-03.1` | D1 | 开发期 robots.txt 与 meta noindex 一致性（及生产候选 robots 审查） | **PASS** | 开发期 Disallow:/ 与 noindex 一致；生产候选 INDEXABLE=true 已移除 /search/ 抓取阻断并由 _headers/.htaccess.prod 统一施加 X-Robots-Tag |
| `C-03.2` | D1 | XML Sitemap 规范有效性（80 URL、无 404/search、真实 lastmod） | **PASS** | 80 URL 合法 XML、排除 /404.html 与 /search/、与 HTML 网站地图一致；颗粒度建议见 F-P3-01 |
| `C-03.3` | D1 | 真 404 与核心路由 HTTP 状态（预览服务 E3 实测） | **PASS** | 42 个抽样路由中 41 个正常页 HTTP 200，不存在路由返回真实 HTTP 404 |
| `C-04.1` | D1 | 绝对 HTTPS Canonical 自引用一致性（82/82 页） | **PASS** | 82 个构建 HTML 均含唯一 https://jichangc.homes/ canonical，与 og:url 匹配 |
| `C-04.2` | D1 | 内部重定向与历史路由避免多余跳转链 | **PASS** | 34 个品牌页面包屑及 /facts/ 均已消除 /brands/ 跳转引用，全站 82 页回归 redirectHopsCount=0 |
| `C-11.1` | D1 | GSC / Bing 站长真实索引覆盖与抓取日志核验 | **BLOCKED** | 站尚未上线部署且无站长平台权限，按规范标 BLOCKED 不计入通过 |
| `C-06.1` | D2 | 跨站独立定位与视觉架构差异核对 | **PASS** | 与对照站独立配色、SVG Logo、首页结构及 C-Insight 研究体系差异明确（reports/content-similarity-report.md） |
| `C-06.2` | D2 | 全站 34 品牌相似度与换词检查 | **PASS** | 补充专属差异化分析后，全库 34 品牌两两 10-gram Jaccard 相似度 >=0.45 归零（highSimBrandsCount=0） |
| `C-06.3` | D2 | 固定商业顺序、固定套餐展示与公开佣金披露 | **PASS** | 光速云首页固定 4 档、01–15 固定顺位及佣金披露文案完整 |
| `C-06.4` | D2 | 推广链接与外部链接属性（nofollow sponsored noopener 及 URL 编码规范） | **PASS** | 全站裸 URL 清洗为 0，141 处推广相关锚点与全部外链均具备规范 rel 属性（affMissingRel=0, nonAffMissingNoopener=0） |
| `C-06.5` | D2 | 敏感信息与本机绝对路径泄露扫描 | **PASS** | 全库与 dist 扫描 0 处 /Users/ 本机路径、私人订阅或令牌泄露 |
| `C-05.1` | D3 | 静态正文深度与 7 L1 + 22 L2 专栏完整度（无空白占位） | **PASS** | 31 核心页达 8,028–25,814 非空白字符，4 计算器达 3,137–3,360，零重复 H2 |
| `C-05.2` | D3 | 禁用 JavaScript 条件下的核心正文/价格表/Answer-First 可提取性 | **PASS** | 8 个关键页面 disabled-JS 实测均完整输出 3,533–24,577 非空白字符及静态 HTML 表格 |
| `C-05.3` | D3 | 全站内部链接完整性与锚点可达性 | **PASS** | 82 页全站扫描 brokenLinksCount=0, brokenAnchorsCount=0, orphansMainCount=0 |
| `C-08.1` | D3 | 实体 ID 去重与跨库语义对齐（707 条问答 & 17 组共享实体去重） | **PASS** | 严格保持 即梦≠Seedance、Flow≠Veo、剪映≠CapCut，关键数据静态与图文一致 |
| `C-08.2` | D3 | 外部 AI 搜索平台（ChatGPT / Perplexity / Google AI Overviews）真实引用实测 | **NOT_RUN** | 本地未上线且不可虚构引用率，标 NOT_RUN |
| `C-07.1` | D4 | 品牌与套餐价格口径对齐（231 原始价表行 / 243 结构化 / 32 品牌优惠码） | **PASS** | 月付/年付折算/一次性总流量严格隔离，单时间点不伪造涨跌趋势 |
| `C-07.2` | D4 | 实测截图批次隔离、来源标注与待审批状态透明化 | **PASS** | 23 张图片严格按 07-18/08-11/08-19 分批展示，不把历史记录冒充实时测速 |
| `C-07.3` | D4 | 客户端/AI 工具/短剧预算/免费资源合法边界与假评分零容忍 | **PASS** | 零虚假评分/假作者，短剧成本演示显式标为假设，零破解盗版内容 |
| `C-07.4` | D4 | 可信度中心 10 页说明详细度 | **PASS** | 可信度中心 10 个治理与法律页面已扩写至实质详尽篇幅，无空模板风险 |
| `C-07.5` | D4 | 上线前外部入口可达性与截图人工审批终审 | **BLOCKED** | 待用户人工审批 23 份 review-required 图片及测试 34 家外部网址 (F-P2-05) |
| `C-09.1` | D5 | 全站 Title、Description、H1、lang、viewport 唯一与合规性 | **PASS** | 82 页 Title 零重复、81 页 Meta Desc 零重复、H1 唯一、lang='zh-CN' 完整 |
| `C-09.2` | D5 | JSON-LD 语法解析（82 页）及 FAQPage 与可见 FAQ 一致性（65 页） | **PASS** | 0 个 JSON-LD 语法报错，65 个含 FAQPage 页全部通过结构对照，无伪造 Review/AggregateRating |
| `C-09.3` | D5 | OG 分享标签、SVG 尺寸声明与静态资源完整性 | **PASS** | 82 页 og:url 一致，全部 img 具备 alt 与显式宽高且 dist 图片文件 100% 存在 |
| `C-10.1` | D6 | 十组视口（320–1920px）响应式与核心交互控件 | **PASS** | 10 视口×6 页及 23 路由横向溢出=0，MegaMenu 宽度 316px 且点击即关，优惠码复制正常 |
| `C-10.2` | D6 | Pagefind 中文全文搜索（索引范围、关键词命中、无内部草稿泄露） | **PASS** | 索引 80 页 / 28,914 词，排除 /404 与 /search/，6 组测试词命中 12–24 条 |
| `C-10.3` | D6 | 实验室性能测试与 Chunk 优化（LCP/INP 现场数据标注边界） | **PASS** | 拆包后零 >500kB chunk 告警；首页 DCL 34ms / Load 37ms；真实用户现场数据标 NOT_RUN |
| `C-10.4` | D6 | 真实 Apache / Cloudflare Pages 线上托管验证 | **NOT_RUN** | 本地静态预览正常（robots/sitemap/rss HTTP 200）；实际线上托管未部署故标 NOT_RUN |

---

## 4. 上线前待授权与手工确认门槛（仅剩人工与上线环境项）

1. **`F-P2-05` 人工终审**：确认 23 张原始截图（含可信云与无忧链接 07-18 批次）对外展示及抽核 34 家官方推广链接与优惠码当前可访问性。
2. **正式索引与托管发布**：在您明确批准上线后，运行 `INDEXABLE=true npm run build` 并部署至 Apache / Cloudflare Pages，随后完成 GSC / Bing 站长验证（`C-11.1`）与线上一手字段性能观测（`F-P3-02`）。

## 5. 配套台账文件
- 全站 URL 基线清单：`reports/site-url-inventory.csv`
- 源与产物正文深度及相似度审计：`reports/site-content-depth-audit.csv`
- 结构化问题与复测台账：`reports/preventive-seo-findings.json`
- 审计进度与评分明细：`reports/preventive-seo-progress.json`
