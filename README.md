<div align="center">
  <img src="docs/public/brand/logo.svg" alt="查机场 ChaJichang Logo" width="240" />
  <h1>查机场 ChaJichang</h1>
  <p><strong>查清每一项，连接更明白。</strong></p>
  <p>中文机场品牌查询、套餐价格审计、事实来源溯源与网络技术研究门户 · <a href="https://jichangc.homes">https://jichangc.homes</a></p>

  <p>
    <img src="https://img.shields.io/badge/Node-%3E%3D20%20(22)-174C48?style=flat-square" alt="Node 22" />
    <img src="https://img.shields.io/badge/VitePress-1.6.4-538B7B?style=flat-square" alt="VitePress 1.6.4" />
    <img src="https://img.shields.io/badge/Indexable-true%20(Production%20Default)-1F6E5C?style=flat-square" alt="Indexable true" />
    <img src="https://img.shields.io/badge/SEO%20Audit-P0%3D0%20%7C%20P1%3D0-174C48?style=flat-square" alt="SEO Audit P0=0 P1=0" />
    <img src="https://img.shields.io/badge/Pagefind-zh--CN%20%C2%B7%2030%2C582%20Words-213431?style=flat-square" alt="Pagefind zh-CN" />
    <img src="https://img.shields.io/badge/Deploy-Cloudflare%20Pages%20%7C%20Apache-538B7B?style=flat-square" alt="Cloudflare Pages and Apache" />
  </p>
</div>

---

## 项目定位与视觉体系

**查机场（ChaJichang · C-Insight）** 不是普通的榜单聚合站或简单推广落地页，而是一套面向真实决策的 **数字档案研究系统**（采用原创 `Archive Intelligence · 科技档案研究风` 与 `Dark Network Observatory` 图表研究面板），把品牌价格口径、来源依据、版本差异、客户端兼容性与历史风险证据置于统一数据结构中独立核验。

### 八大原创工程体系
| 模块代号 | 规范入口 | 核心定位与实用工具 |
|---|---|---|
| **C-Archive** | [`/archive/`](docs/archive/index.md) | 34 家机场品牌完整数字档案库、15 家固定商业推荐顺序与光速云旗舰档案（`/brands/guangsuyun/`） |
| **C-Trace** | [`/facts/`](docs/facts/index.md) | 374 条事实溯源工作台与 23 份测速/解锁原始截图证据中心（`/evidence/`），支持一键引用 |
| **C-Timeline** | [`/timeline/`](docs/timeline/index.md) | 历史价格与资料版本变化轴（`/prices/history/`），严格隔离单快照数据不虚构涨跌趋势 |
| **C-Check** | [`/check/`](docs/check/index.md) | 28 款代理客户端 × 6 大平台 × 协议/内核规则核查与兼容矩阵（`/compatibility/`） |
| **C-Compare** | [`/compare/`](docs/compare/index.md) | 2–4 家品牌同台只看差异比较工作台，联动预算/流量/单 GB 成本计算器（`/tools/`） |
| **C-Intel** | [`/intel/`](docs/intel/index.md) | 全库 14 项已审计数据冲突台账、服务风险模型与历史档案替代研究 |
| **C-Creator** | [`/ai/short-drama/`](docs/ai/short-drama/index.md) | 45 款通用 AI 工具、40 款 AI 短剧/漫剧工具库、九步制作流程与成本核算器（`/ai/short-drama/cost/`） |
| **C-Library** | [`/clients/`](docs/clients/index.md) | 代理客户端百科、IEPL/IPLC 专项、安装教程、规则式故障诊断与 48 项免费开源资源（`/resources/`） |

---

## 经核实的数据底座与站点规模

| 数据集合 / 指标 | 实测规模 | 说明 |
|---|---|---|
| **机场品牌实体** | `34` 家 | `01–15` 固定商业推荐（第 `01` 位：**光速云**）+ `19` 家普通与 `2026-08-09` 历史归档 |
| **套餐与价格记录** | `231` 原始表行 / `243` 条结构化 | 严格区分月付、季付、年付实付总额、年付折合月价与一次性总流量 |
| **品牌优惠/邀请码** | `32` 家已登记 | 首页、`/offers/`、`/recommend/`、`/compare/` 与各品牌页支持一键复制 |
| **实测截图证据** | `23` 份原档图 | `2026-08-11` (16 PNG) + `2026-07-18` 无忧链接 (2 JPG) + `2026-08-19` 光速云 (5 JPG) |
| **扩展知识库实体** | `195` 原始 / `178` 去重 | `28` 客户端 + `45` AI 工具 + `48` 免费资源 + `40` 短剧工具（`17` 项跨库去重） |
| **知识资产与搜索** | `374` 事实 · `707` 问答 · `2,748` 候选词 | 构建输出 `82` 个静态 HTML 页、`80` 条 Sitemap URL、`65` 页 `FAQPage` JSON-LD |

---

## 目录架构

```text
.
├── .node-version                 # 锁定 Node 22（Cloudflare Pages 零配置识别）
├── package.json                  # scripts 与 engines.node >= 20
├── data/                         # 唯一结构化 JSON 数据源（brands/plans/facts/evidence/conflicts...）
├── docs/
│   ├── .vitepress/
│   │   ├── config.ts             # SEO Head、JSON-LD、Twitter Card、环境变量验证钩子与分包配置
│   │   └── theme/                # Archive Intelligence 原创主题、Vue 交互组件与 SVG 图表
│   ├── public/                   # robots.txt、_headers、_redirects、brand SVG 与 evidence 实测图
│   └── ...                       # 7 大一级专题、22 项二级群集、34 家品牌规范页与 11 项可信度中心页
├── deployment/
│   ├── apache/                   # 首选 Apache 生产/预览 .htaccess 与 vhost 示例
│   └── cloudflare/               # 备用 Cloudflare Pages 构建与头部/重定向规则
├── scripts/                      # 数据导入、完整性检查、Postbuild、Prelaunch 审计与 IndexNow
└── reports/                      # 预防性 V2.0 与上线前 V6.0 只读审计交付台账
```

---

## 本地开发、全量构建与自动化验收

```bash
# 1. 安装依赖（Node >= 20，推荐 Node 22）
npm install

# 2. 本地开发实时预览
npm run dev

# 3. 生产静态构建（默认开启 indexable=true，输出至 docs/.vitepress/dist）
npm run build

# 4. 如需临时锁定内部测试构建，通过环境变量关闭收录：
INDEXABLE=false npm run build

# 5. 全链路自动化验收（TypeScript + 数据泄露扫描 + 构建 + SEO + 预上线检查）
npm run verify

# 6. Playwright 10 组响应式视口（320px–1920px）与 Pagefind 全文搜索端到端测试
npm run verify:browser

# 7. IndexNow 增量通知演练（默认 --dry-run，不发外部请求）
npm run indexnow:dry-run
```

---

## 生产部署指南

### 方案 A：Cloudflare Pages（零配置就绪）
- **仓库默认兼容性**：已内置 `.node-version`（`22`）及 `package.json` `"engines": { "node": ">=20" }`，连接 GitHub 仓库后无需手填额外环境参数即可启用 Node 22 构建。
- **构建命令**：`npm run build`
- **输出目录**：`docs/.vitepress/dist`
- **安全头与重定向**：自动读取构建输出的 `_headers`（全局安全头、`/sitemap.xml` 零缓存、`/assets/*` 永久缓存、`/404.html` 与 `/search/*` `X-Robots-Tag: noindex, nofollow`）及 `_redirects`（`/brands/ → /archive/` 301）。
- **自定义站点验证**：在 Pages 环境变量设置 `GOOGLE_SITE_VERIFICATION`、`BING_SITE_VERIFICATION`、`BAIDU_SITE_VERIFICATION`、`SHENMA_SITE_VERIFICATION` 或 `INDEXNOW_KEY`（未配置时不生成占位符）。

### 方案 B：Apache 静态托管（首选配置）
- 详见 [`deployment/apache/README.md`](deployment/apache/README.md)。
- 构建产物 `docs/.vitepress/dist/` 已自动随 `INDEXABLE` 开关生成对应 `.htaccess`（开启 HTTPS 强制规范域名、真实 `404.html`、Gzip 压缩、Pagefind MIME 支持与 `cleanUrls` 路由规则）。

---

## 许可与使用边界声明

- 本项目所收录套餐报价、优惠码与测速截图均附带记录日期与来源属性，最终购买条款以对应官方结算页为准。
- 页面展示的商业推荐顺位与推广链接均严格披露并绑定 `rel="nofollow sponsored noopener"`，不构成服务稳定性或速度认证。
- 官方唯一联系入口：Telegram `@XXFF555333`（[t.me/XXFF555333](https://t.me/XXFF555333)）。
