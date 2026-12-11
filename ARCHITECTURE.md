# ARCHITECTURE｜查机场 ChaJichang 工程架构

## 1. 技术栈
- **框架**：VitePress 1.6+ / Vue 3.5+ / TypeScript 5.7+
- **搜索引擎**：Pagefind 1.3+（中文全站静态索引）
- **图表与交互**：原生 SVG（Dark Network Observatory）+ 轻量 Vue 3 客户端组件（SSR 兼容，关键事实与表格均在静态 HTML 中可读）
- **部署目标**：Apache HTTP Server（首选，`deployment/apache/`）与 Cloudflare Pages（备用，`docs/public/_headers` + `_redirects`）

## 2. 一级导航与核心路由体系
七大一级导航（含桌面端 Mega Menu 与移动端折叠抽屉）：
1. **机场推荐** `/recommend/`（含 `/recommend/ranking/`）
2. **品牌档案** `/archive/`（全品牌查询；34 家规范详情 `/brands/{slug}/`；`/brands/` 重定向或复用统一索引）
3. **价格查询** `/prices/`（`/prices/yearly/`、`/prices/one-time/`、`/prices/ranking/`、`/prices/history/`）
4. **技术核查** `/check/`（`/compatibility/` 客户端兼容核查）
5. **网络知识** `/knowledge/`（`/clients/` 客户端中心、`/network/` 网络百科、`/network/iepl-iplc/`、`/guides/` 使用教程、`/diagnostics/` 故障诊断）
6. **AI与资源** `/ai/`（`/ai/short-drama/` AI 短剧漫剧支柱、`/ai/short-drama/cost/` 短剧成本计算器、`/resources/` 免费资源中心）
7. **数据研究** `/research/`（`/facts/` 事实溯源、`/evidence/` 证据中心、`/timeline/` 版本时间轴、`/compare/` 品牌对比、`/lab/` 数据研究报告、`/intel/` 公开情报、`/tools/` 消费工具聚合与预算/流量/成本计算器）

**可信度中心与全站辅助页**：
`/about/`、`/methodology/`、`/editorial-policy/`、`/disclosure/`、`/privacy/`、`/terms/`、`/disclaimer/`、`/contact/`、`/corrections/`、`/changelog/`、`/sitemap/`、`/search/`、`/offers/`。

## 3. 统一数据底座 (`data/`)
所有页面、组件、图表、计算器与 SEO/JSON-LD 单一数据源：
- `data/brands.json`：34 家品牌主数据（含固定商业顺序 1–15 + 普通收录 16–34、affiliate 链接、固定展示套餐、节点、协议、线路、状态）。
- `data/plans.json`：全量套餐记录（含 231 条原始含价格符号表行与非表结构化条目、去重状态、在售状态、冲突标记）。
- `data/facts.json` & `data/sources.json` & `data/evidence.json`：统一事实 ID (`factId`)、来源 (`sourceId`)、23 张原始截图证据 (`evidenceId`)、状态分类与限制条件。
- `data/price-history.json` & `data/snapshots.json` & `data/change-records.json`：价格快照、版本变更记录与真实差异比较数据。
- `data/clients.json` & `data/compatibility.json`：28 款代理客户端、6 大平台、内核/协议/格式与品牌兼容规则。
- `data/ai-tools.json`、`data/resources.json`、`data/short-drama.json`、`data/entity-dedup.json`：45 款 AI 工具 + 48 项免费资源 + 40 款短剧工具及跨库去重关系。
- `data/questions.json` & `data/keywords.json`：707 条原始问答归类映射与 2748 组候选关键词台账。
- `data/data-conflicts.json`：附录 A 及跨文件全部事实冲突审计记录。
