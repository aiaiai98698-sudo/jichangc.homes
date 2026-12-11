# 上线前 SEO/GEO/AEO 基础设施基线与遗传审计说明（V6.0）

- **项目**：查机场 ChaJichang（`https://jichangc.homes` · VitePress 1.6.4 + Vue 3 + TypeScript + Pagefind）
- **继承前置报告**：`reports/Preventive_SEO_Audit_Report.md`（V2.0 审计与全站修复闭环）、`reports/site-url-inventory.csv`、`reports/site-content-depth-audit.csv`、`reports/preventive-seo-findings.json`
- **基线环境**：本地尚未部署上线，仓库保持 `indexable: false`（输出 `noindex, nofollow` 与 `robots.txt: Disallow: /`）

## 1. 基线对照：升级前发现 vs V6.0 工程就绪状态

| 检查维度 | 前置 V2.0 基线状况 | V6.0 基础设施就绪后状况 |
|---|---|---|
| 多平台验证钩子 | 仅预留说明，无 Head Env 注入接口 | 已在 `docs/.vitepress/config.ts` 接入 Google / Bing / 百度 / 神马零占位符环境变量钩子（未设值不输出空标签） |
| 分享卡片与 JSON-LD | 缺 `twitter:card`，34 品牌 `BreadcrumbList` 含 `/brands/` | 全站 `82` 页补齐 `twitter:card`/`title`/`description`/`image`，JSON-LD `BreadcrumbList` 直连 `/archive/` |
| IndexNow 与自动化检验 | 缺少独立 V6.0 CLI 预检工具与 `--dry-run` 提交脚本 | 已交付 `scripts/audit-prelaunch-seo.mjs`（支持隔离生产候选校验）与 `scripts/submit-indexnow.mjs`（默认 `--dry-run`） |
| 生产候选隔离验证 | 仅测过 `indexable=false` 开发包 | 已于独立临时目录构建并全检 `INDEXABLE=true` 生产候选产物（`blockers=0, warnings=0`），不污染预览目录 |
| 模拟爬虫 UA 兼容 | 未记录专项 UA 对照 | 已用 `Googlebot` / `bingbot` / `Baiduspider` / `yisouspider` 实测本地预览返回一致内容（见 `prelaunch-final-report.md`） |

## 2. 仍需上线后验证或人工确认事项
- `23` 张实测截图人工审核（`review-required` -> `approved`）；
- `34` 家品牌推广入口与优惠码现行可用性人工抽检；
- 生产服务器托管（Apache / Cloudflare Pages）实际部署及四平台官方站长后台验证提交。
