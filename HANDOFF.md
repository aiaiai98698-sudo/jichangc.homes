# HANDOFF｜查机场 ChaJichang 交付交接文档

## 1. 交付成果总览
- **站点品牌与域名**：查机场 ChaJichang（`https://jichangc.homes` · 第一主推：光速云 · Telegram：`@XXFF555333`）
- **静态构建产物**：`docs/.vitepress/dist/`（共 82 个静态 HTML 页面、80 条 Sitemap URL、`65` 页 `FAQPage` JSON-LD、Pagefind 中文检索包 28,912 词、RSS 2.0、Robots、Apache `.htaccess`、Cloudflare `_headers` 与 `_redirects`）
- **原创源码与视觉资产**：
  - 主题：`docs/.vitepress/theme/`（`Archive Intelligence` 雾瓷白 `#F7FAF9` / 深松绿 `#174C48` / 青玉绿 `#538B7B` + `Dark Network Observatory` `#101827`）
  - Logo 资产：`docs/public/brand/`（`logo.svg`、`logo-dark.svg`、`mark.svg`、`favicon.svg`、`og-cover.svg`）
  - 实测证据图集：`docs/public/evidence/`（23 张保留原始时间戳的只读副本）
- **全部交互工作台**：C-Archive (`/archive/`)、C-Trace (`/facts/`, `/evidence/`)、C-Timeline (`/timeline/`, `/prices/history/`)、C-Check (`/check/`, `/compatibility/`)、C-Compare (`/compare/`)、消费预算计算 (`/tools/` 含 budget/traffic/cost)、故障诊断 (`/diagnostics/`)、C-Creator 短剧流程与成本计算 (`/ai/short-drama/`, `/ai/short-drama/cost/`)、Pagefind 全文搜索 (`/search/`)。

## 2. 本地运行与预览命令
```bash
npm run dev            # 启动本地开发服务
npm run preview        # 本地预览 docs/.vitepress/dist 静态构建产物
npm run verify         # 依次运行 typecheck -> verify:data -> build -> verify:seo
npm run verify:browser # 运行 10 视口无头 Chrome 与 Pagefind 浏览器验收
```

## 3. 上线后与持续维护确认事项
1. **默认公网索引已开启 (`indexable: true`)**：仓库默认配置已改为 `process.env.INDEXABLE !== 'false'`，正式构建输出 `Allow: /`、`Sitemap: https://jichangc.homes/sitemap.xml` 与 `index, follow`（仅 `/404.html` 与 `/search/` 保持 `noindex, nofollow`）。若需临时回退私有测试锁定，可在对应预览环境注入 `INDEXABLE=false`。
2. **证据图片人工终审 (`review-required` → `approved`)**：可在上线运营期结合官方复核逐步将 `data/evidence.json` 中的 `可信云-节点测速实测.png`、`光速云` 四批次测速截图与 `无忧链接` 2026-07-18 额外截图转为 `approved`。
3. **推广入口与站长平台接入**：完成托管域名解析后，按 `reports/search-platform-setup.md` 配置站长验证环境变量并向 Google Search Console、Bing Webmaster Tools 等平台提交 `https://jichangc.homes/sitemap.xml`。
