# 上线前搜索引擎 SEO/GEO/AEO 基础设施最终交付报告（V6.0）

> **阶段定位**：`awaiting-approval`（本地开发验收 & 隔离生产候选构建验证均已通过，**未经您正式部署授权前默认不发布上线，仓库持续维持 `indexable: false`**）。

---

### 【网站】基础架构与多环境基线
- **正式规范域名**：`https://jichangc.homes`（基于项目总控 V31.0 固定配置；绝不混用 `localhost` 或其他站点域名）
- **中文 / 英文品牌**：查机场 / ChaJichang（第一主推：光速云）
- **实际技术框架**：VitePress `1.6.4` + Vue `3.5.13` + TypeScript `5.7.2` + Pagefind Extended（`zh-CN`）
- **包管理器与运行时**：`npm`（`.node-version` = `22`，`package.json` `engines.node >= 20`）
- **构建命令与输出目录**：`npm run build` → `docs/.vitepress/dist/`
- **托管方案准备**：Apache（首选，`deployment/apache/.htaccess.dev` / `.htaccess.prod`）与 Cloudflare Pages（备用，`_headers` / `_redirects`）
- **当前环境**：本地预览已启动（`http://localhost:4173/` · 开发保护 `indexable: false`），尚未正式上线部署。

### 【URL】规范化、尾斜杠与历史资产保护
- **目录型 URL**：除 `/` 与 `/404.html` 外，其余 80 个路由全部规范化为 `<path>/index.html`（尾斜杠统一）。
- **内部重定向消除**：`34` 个品牌页曾产生内部面包屑指向 `/brands/` 的 301/404 跳链，现已全面改由直连 `/archive/`（全站 `redirectHopsCount = 0`）；同时在 `.htaccess.prod` 与 `_redirects` 中保留外部访问 `/brands/` 至 `/archive/` 的 301 跳转规则。
- **历史资产保护**：4 家 `2026-08-09` 历史研究品牌（宇宙云、灵动云、浪网、边缘节点）保留原规范 URL 与真实历史日期，隔离排除出在售榜单。

### 【SEO Head】元数据、验证钩子与 JSON-LD
- **全站检查结果（82 HTML）**：唯一 `<title>` `82/82`（0 重复）、Meta Description `81/81`（0 重复）、唯一 `<h1>` `81/81`（`404.html` 水合壳运行时渲染）、`lang="zh-CN"` `82/82`、`viewport` `82/82`、Open Graph 与 `twitter:card` `82/82`、Canonical `82/82`。
- **零占位符多平台验证钩子**：[docs/.vitepress/config.ts](../docs/.vitepress/config.ts) 接入 `GOOGLE_SITE_VERIFICATION`、`BING_SITE_VERIFICATION`、`BAIDU_SITE_VERIFICATION`、`SHENMA_SITE_VERIFICATION`，未提供真实 Token 时不向 HTML 输出任何占位标签。
- **JSON-LD**：全站 `82` 页均解析通过零语法报错；`65` 个页面输出 `FAQPage` JSON-LD 且与页面可见 FAQ 一致，品牌页 `BreadcrumbList` 已同步修正为直指 `/archive/`。

### 【Sitemap】XML 地图、HTML 地图与 RSS
- **XML Sitemap**：`docs/.vitepress/dist/sitemap.xml`（共 **`80`** 条绝对 HTTPS 规范 URL），严格排除 `/404.html` 与 `/search/`，无重复 URL；`lastmod` 自动从每页 frontmatter `dateModified` 读取（区分 `2026-08-09`、`2026-08-11`、`2026-12-09`、`2026-12-11`）。
- **HTML 网站地图**：`/sitemap/` 涵盖全部 `80` 个公开页面并已在 `/about/` 与 `/archive/` `<main>` 正文区建立语义入链（`orphansMainCount = 0`）。
- **RSS 2.0**：`rss.xml` 收录核心品牌档案更新摘要。

### 【Robots/抓取】分环境策略与模拟爬虫实测
- **开发预览构建（当前仓库默认）**：`robots.txt` 输出 `User-agent: * / Disallow: /`；全部 `82` 页 HTML 与 `_headers`、`.htaccess` 同步输出 `noindex, nofollow`。
- **隔离生产候选构建（`INDEXABLE=true` 验证）**：于独立 scratch 目录验证，`robots.txt` 输出 `Allow: /` + `Sitemap: https://jichangc.homes/sitemap.xml`（**不屏蔽 `/search/`** 以便爬虫读取 `/search/` 的 `meta noindex, nofollow`），80 个正式公开页输出 `index, follow`，`404.html` 与 `/search/` 保持 `noindex, nofollow` 且 `_headers`/`.htaccess.prod` 补充 `X-Robots-Tag`；总校验 **`blockers=0, warnings=0`**。
- **模拟爬虫 UA 实测（`http://localhost:4173/`）**：`Googlebot`、`bingbot`、`Baiduspider`、`yisouspider` 访问 `/`（`55,754B`）、`/brands/guangsuyun/`（`71,551B`）、`/robots.txt`、`/sitemap.xml`、`/pagefind/pagefind.js` 均返回一致 HTTP `200`，不存在路径返回 HTTP `404`。*（注：本地模拟仅验证本机预览服务器响应一致性，不代表正式生产环境真实官方爬虫抓取验证）*。

### 【内容】分级深度、无 JS 可读性与实体去重
- **全站静态正文**：7 个一级专题、22 个二级群集页与光速云旗舰页（31 篇核心内容）全部达 `8,028 – 25,814` 非空白字符；4 个计算器页面达 `3,137 – 3,360` 字符；可信度中心 10 篇说明页全部扩写至实质治理深度；34 家品牌页 10-gram 高相似度对比清零（`highSimBrandsCount = 0`）。
- **禁用 JavaScript 可提取性**：8 个核心代表页禁用 JS 实测均 HTTP `200` 并完整输出 `3,533 – 24,580` 字符静态正文与数据表。
- **跨库去重与数据口径**：`34` 品牌、`231` 价表行、`243` 结构化套餐、`32` 家有码品牌优惠码/邀请码、`28` 客户端、`45` AI 工具、`48` 免费资源、`40` 短剧工具、`17` 项跨库共享实体（严格保持 `即梦≠Seedance`、`Flow≠Veo`、`剪映≠CapCut`）。

### 【内链】全站图谱、外链属性与 Pagefind
- **内链扫描（82 HTML）**：`brokenLinksCount = 0`、`brokenAnchorsCount = 0`、`redirectHopsCount = 0`、`orphansAllCount = 0`、`orphansMainCount = 0`。
- **外链安全与披露**：全站裸 URL 邻接中文问题归 `0`；核查 `141` 处推广相关链接 `affMissingRelCount = 0`（均具备 `nofollow sponsored noopener`），全站外链 `nonAffMissingNoopenerCount = 0`。
- **Pagefind 全文搜索**：`Indexed 80 pages` / `30,582 words`（`zh-CN`），仅索引正文（`data-pagefind-body`），排除 `/404.html` 与 `/search/`，不因 `noindex` 影响站内搜索。

### 【构建】命令、Chunk 优化与回归验收
- **构建与校验命令**：`npm run verify`（含 `typecheck`、`verify:data`、`build`、`verify:seo`、`audit:prelaunch`）全部 **退出码 0 通过**；Vite 分片优化后彻底消除原 `839K` 单体与 `> 500 kB` 告警；`verify:browser` 十组视口（`320px–1920px`）× `23` 页面、`0` 溢出、`0` 控制台错误；`npm run indexnow:dry-run` 演练通过（`80` 条规范 URL）。

### 【搜索平台】准备情况明细
- Google Search Console、Bing Webmaster Tools、百度搜索资源平台、神马站长平台与 IndexNow 的本地环境变量钩子与 `--dry-run` 工具均已就绪，官方接入说明见 `reports/search-platform-setup.md`；**因未部署上线及无站长账号授权，均处于待配置/待上线验证状态（`not-configured-pending-auth`）**。

### 【发布门槛】分环境四重结论
1. **本地开发预览（`docs/.vitepress/dist/`，`indexable: false`）**：**PASS**（`blockers=0, warnings=0`）。
2. **隔离生产候选（`INDEXABLE=true` 验证）**：**PASS**（`blockers=0, warnings=0`）。
3. **生产线上托管与内容人工终审**：**BLOCKED / 待用户确认**（需人工确认 `23` 份截图 `review-required → approved` 与抽核 `34` 家外部网址）。
4. **搜索平台验证与正式提交**：**NOT_RUN / 待上线后独立执行**。

### 【需要用户人工完成】（仅列真实必要操作）
1. **人工审核证据与商业入口**：确认 `23` 张实测截图（[data/evidence.json](../data/evidence.json)）对外公开授权，抽核 15 家主推品牌推广链接与优惠码当下可访问性。
2. **授权正式上线部署（Apache 或 Cloudflare Pages）**：
   - 配置真实 `.env`（如需站长验证 Meta / IndexNow Key），执行：
     ```bash
     INDEXABLE=true npm run build
     ```
   - 将生成的 `docs/.vitepress/dist/` 上传至支持 `.htaccess`（需 `mod_rewrite`/`mod_headers`/`mod_deflate`/`mod_expires`/`mod_mime` 与 HTTPS）的 Apache 站点根目录，或接入 Cloudflare Pages（构建命令 `INDEXABLE=true npm run build`，输出目录 `docs/.vitepress/dist`，绑定规范域名 `jichangc.homes`）。
3. **上线后平台验证与提交**：参考 `reports/search-platform-setup.md` 在 Google / Bing / 百度 / 神马官方后台完成所有权验证、提交 `https://jichangc.homes/sitemap.xml`、检查正式收录与真实字段性能数据（LCP/INP/CLS）。
