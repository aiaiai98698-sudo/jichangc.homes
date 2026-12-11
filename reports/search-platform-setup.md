# 搜索平台接入与所有权验证操作清单（Google / Bing / 百度 / 神马 / IndexNow）

> **重要提醒**：当前网站处于本地开发预览状态（`indexable: false`），**请勿在正式部署切换 `INDEXABLE=true` 前执行以下提交动作**。本站严禁在代码或 HTML 中写入任何示例占位符验证码。

---

## 一、环境变量统一接入机制（零占位符设计）

[docs/.vitepress/config.ts](../../docs/.vitepress/config.ts) 与 [scripts/postbuild.mjs](../../scripts/postbuild.mjs) 已支持在生产构建时读取以下本地 `.env`（已加入 `.gitignore`）或托管商 CI 环境变量（仅当变量值非空且非占位符时才会写入正式 HTML/文件）：

| 环境变量名 | 对应平台 | 输出形态（仅在提供真实值时生效） |
|---|---|---|
| `INDEXABLE` | 全站索引总开关 | 设 `true` 开启 `index, follow`、放行 `robots.txt` 与生产 `.htaccess` |
| `GOOGLE_SITE_VERIFICATION` | Google Search Console | `<meta name="google-site-verification" content="..." />` |
| `BING_SITE_VERIFICATION` | Bing Webmaster Tools | `<meta name="msvalidate.01" content="..." />` |
| `BAIDU_SITE_VERIFICATION` | 百度搜索资源平台 | `<meta name="baidu-site-verification" content="..." />` |
| `SHENMA_SITE_VERIFICATION` | 神马站长平台 | `<meta name="shenma-site-verification" content="..." />`（仅平台实际分配时填入） |
| `INDEXNOW_KEY` | IndexNow 协议（Bing 等） | 在 `INDEXABLE=true` 构建时自动于根目录生成 `<KEY>.txt` |

---

## 二、正式上线后的四平台分步接入流程

### 1. Google Search Console
- **官方入口**：`https://search.google.com/search-console`
- **推荐验证**：DNS TXT 记录验证（网域资源，推荐），或将 Meta Token 写入 `GOOGLE_SITE_VERIFICATION` 后以 `INDEXABLE=true` 重建部署并通过网址前缀方式验证。
- **提交 Sitemap**：`https://jichangc.homes/sitemap.xml`（不要对普通文章使用特定内容类型的 Batch Indexing API）。
- **上线抽检**：使用「网址检查」确认 `/`、`/brands/guangsuyun/`、`/recommend/`、`/prices/` 返回真实收录可用状态。

### 2. Bing Webmaster Tools 与 IndexNow
- **官方入口**：`https://www.bing.com/webmasters/`
- **验证方式**：可使用 GSC 一键导入、DNS CNAME/TXT 验证，或配置 `BING_SITE_VERIFICATION` 后重建验证。
- **提交 Sitemap**：`https://jichangc.homes/sitemap.xml`
- **IndexNow 演练与正式推送**：
  ```bash
  # 1. 本地模拟预览（不发外部请求）
  npm run indexnow:dry-run

  # 2. 正式上线且根目录 https://jichangc.homes/<KEY>.txt 返回 200 后，手动触发实际提交
  INDEXABLE=true INDEXNOW_KEY=<真实密钥> node scripts/submit-indexnow.mjs --live
  ```

### 3. 百度搜索资源平台
- **官方入口**：`https://ziyuan.baidu.com/`
- **验证方式**：按当前账号页面菜单选择 HTTPS 站点 `https://jichangc.homes`，优先采用文件验证或将平台分配代码写入 `BAIDU_SITE_VERIFICATION` 重新构建部署。
- **提交能力**：待验证通过后，按账号实际开通权限在后台提交 `https://jichangc.homes/sitemap.xml`。

### 4. 神马站长平台 / UC / 夸克发现检查
- **官方入口**：`https://zhanzhang.sm.cn/`（具体可提交能力以登录平台时页面开放条目为准）。
- **处理口径**：本地模拟 `yisouspider` UA 访问预览页已返回一致 HTTP 200 HTML；仅当您在平台后台确认可用且获取真实验证码时，再按需写入 `SHENMA_SITE_VERIFICATION`，不臆测或承诺 UC/夸克 收录结果。
