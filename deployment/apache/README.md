# Apache 静态部署说明（首选方案）

## 1. 构建输出目录
运行 `npm run build` 后，全部静态资源（含 Pagefind 中文索引、`robots.txt`、`sitemap.xml`、`rss.xml` 与 `.htaccess`）输出至：
`docs/.vitepress/dist/`

## 2. 生产默认与测试锁索引切换
- **默认正式构建** (`npm run build`)：默认 `indexable: true`（使用 `process.env.INDEXABLE !== 'false'`），自动采用 `.htaccess.prod`（移除全局 `noindex`、开启 HTTPS 规范域名 301 重定向、保留 `404.html` 与 `/search/` 的 `X-Robots-Tag: noindex, nofollow`）。
- **临时预览/锁测试环境** (`INDEXABLE=false npm run build`)：切换为 `.htaccess.dev`（全站附带 `X-Robots-Tag: noindex, nofollow` 与 `robots.txt: Disallow: /`），防止预发布测试站被提前收录。

## 3. 重点校验项
- 确保 Apache 已启用 `mod_rewrite`、`mod_headers`、`mod_deflate`、`mod_expires`、`mod_mime`。
- 确保站点目录配置了 `AllowOverride All`。
- 未知路径必须返回真实 HTTP 404，严禁设置全局 Fallback 回写首页返回 200。
- Pagefind 索引片段（`.pf_meta` / `.pf_index` / `.pf_fragment` / `.wasm`）须确保正常 MIME 与 200 读取。
