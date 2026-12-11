# Cloudflare Pages 部署说明

## 1. 零配置构建设置
- **Node 版本**：仓库根目录 `.node-version` 已指定 `22`，`package.json` 已设置 `"engines": { "node": ">=20" }`，Cloudflare Pages 可自动选择 Node 22 无需手动设置。
- **构建命令**：
  - 正式生产部署（默认开启公网索引 `indexable: true`）：`npm run build`
  - 临时测试/私有预览锁定：设置环境变量 `INDEXABLE=false` 后执行 `npm run build`
- **构建输出目录**：`docs/.vitepress/dist`

## 2. 静态路由、404 与头部控制
- `docs/.vitepress/dist/_headers`（由 `docs/public/_headers` 与 `scripts/postbuild.mjs` 保持同步）：包含全站安全头、`robots.txt` 短缓存、`/sitemap.xml` 与 `/rss.xml` 零缓存、`/assets/*` 永久不可变缓存、`/evidence/*` 与 `/brand/*` 30 天缓存；生产态绝不设置全局 `X-Robots-Tag: noindex`，仅保留 `/404.html` 与 `/search/*` 的 `noindex, nofollow`。
- `docs/.vitepress/dist/_redirects`：将 `/brands` 与 `/brands/` 301 重定向至规范品牌档案页 `/archive/`。
- **404 状态**：VitePress 生成真实 `404.html`，Cloudflare Pages 会自动对未命中路径返回 `404.html` 及 HTTP 404 状态。
- **预览分支保护**：如需对 Git Preview 分支限制公开索引，请在 Cloudflare Pages Preview 环境变量填入 `INDEXABLE=false`。
