# SEO-AUDIT｜查机场 ChaJichang SEO/GEO/AEO 全站审计报告

## 1. 审计概况与执行口径
- **审计对象**：`docs/.vitepress/dist/`（共 `82` 个静态 HTML 文件，含 `404.html`、`search/index.html` 与 `80` 个公开内容页）
- **当前索引策略**：`indexable: true`（生产默认 `process.env.INDEXABLE !== 'false'`；可通过 `INDEXABLE=false` 临时锁定测试构建）
- **自动化验证脚本**：`scripts/verify-seo.mjs` 与 `scripts/audit-prelaunch-seo.mjs`
- **注**：后续已完整接收并执行《高级预防性 SEO / GEO / AEO 全站审计 V2.0》及《上线前搜索引擎 SEO/GEO/AEO 基础设施初始化 V6.0》，详情见 `reports/Preventive_SEO_Audit_Report.md` 与 `reports/prelaunch-final-report.md`。

## 2. 技术 SEO 与索引状态检查表

| 检查项 | 预期规则 | 实测结果 | 状态 |
|---|---|---|---|
| `<title>` 唯一性 | 全站 82 页均含有效独立 `<title>` | 82 / 82 通过 | PASS |
| `<meta name="description">` | 81 公开及搜索页均含准确描述 | 81 / 81 通过 | PASS |
| 唯一 `<h1>` | 81 个正文档案与支柱页各 1 个 `<h1>`（`404.html` 为 VitePress 客户端水合壳，运行时渲染 `<h1>`） | 81 / 81 静态通过；`404.html` 浏览器验证通过 | PASS |
| 重复 `<h2>` 检查 | 同一页面内 `<h2>` 标题不得重复 | 0 重复 | PASS |
| 未解析 `**` 标记 | 渲染 HTML 正文不得残留未解析 `**` | 已清洗 `facts.json` 与 `guangsuyun` 标点邻接标记，复测为 0 | PASS |
| Canonical URL | 指向 `https://jichangc.homes{route}` | 82 / 82 规范一致 | PASS |
| 生产索引默认生效 | 80 公开页输出 `index, follow`，`404.html` 与 `/search/` 保持 `noindex, nofollow`；`robots.txt` 为 `Allow: /` + `Sitemap` | 82 / 82 HTML + `robots.txt` + `_headers` + `.htaccess` 一致 | PASS |
| Sitemap 规范 | `sitemap.xml` 仅包含规范公开 URL，排除 `404.html` 与 `/search/`，带真实 `lastmod` | 共 80 条有效 URL（`2026-08-09` / `2026-08-11` / `2026-12-11`） | PASS |
| RSS 订阅 | `rss.xml` 有效 XML | 已生成 15 条品牌更新条目 | PASS |
| Pagefind 中文全文检索 | 仅索引正文 (`data-pagefind-body`)，排除重复导航/Footer 与 `/search/` | 80 页 / 30,582 词索引，6 组测试词均命中（14–24 条） | PASS |
| 全站 `FAQPage` JSON-LD | `faqItems` frontmatter 与页面可见 FAQ 问答一致生成 Schema | `65` 个公开 HTML 页面已注入 `FAQPage` JSON-LD（含品牌档案与一/二级专题） | PASS |
| 商业推广披露与属性 | `rel="nofollow sponsored noopener"` + 佣金披露 | 已全站落实 | PASS |
| 真实 404 状态 | 未知路径返回 HTTP 404，不回写首页返回 200 | Playwright 访问 `/non-existent-archive-page/` 实测 HTTP `404` | PASS |
| 外部搜索引擎提交 | 未经授权不提交 GSC / Bing / IndexNow | 未执行外部提交 | NOT_RUN (按授权保留) |

## 3. 已发现并修复的问题清单（P0–P3）
- **P1-01（已修复）**：初版构建中 `data/facts.json` 部分字段携带原始 `**基础数据**` Markdown 符号，且后续全专题扩写期间 `network/iepl-iplc/index.md` 出现一处引号邻接 `**“...”**` 与 `research/index.md` 一处 `{{#aeo-sample}}`。均已清洗修正，全站 82 页复测 `P0=0, P1=0`。
- **P1-02（已修复）**：Pagefind 初次构建未指定 `data-pagefind-body` 导致索引了全站头部与页脚导航。已在 `Layout.vue` 添加 `data-pagefind-body` 并排除 `/search/` 与 `404.html`，复测精确索引 `80` 页。
- **P2-01（待上线前处理）**：`23` 张实测截图证据（含可信云日期复核备注）当前保留 `reviewStatus: review-required`，待人工审批转为 `approved` 后再切换 `INDEXABLE=true` 发布。
- **P3-01（长期建议）**：待授权上线并接入 Google Search Console / Bing Webmaster Tools 后，再针对真实高曝光低点击查询词开展增量页面扩展。
