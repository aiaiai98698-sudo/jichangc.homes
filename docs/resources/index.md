---
title: "免费资源分享大全（48项合法开源/测速/SEO/建站/设计/学习资源）｜查机场"
description: "完整导入48项合法免费资源档案（Cloudflare测速、GSC、VitePress、Pagefind、Unsplash、OBS、GIMP、MDN、Ollama等），核对开源协议与商用边界。"
h1: "免费资源分享中心（48 项）：合法入口、免费类型与许可核查"
breadcrumbTitle: "免费资源"
schemaType: "CollectionPage"
wide: true
datePublished: "2026-12-09"
dateModified: "2026-12-11"
faqItems:
  - q: "标注“免费公共服务”或“开源免费”的工具与素材，是不是一定能无条件商用？"
    a: "不一定。例如开源软件（7-Zip、VLC、GIMP、Audacity）本身受 GPL/MIT/Apache 等开源许可证约束，而免费字体与免版税图库（Unsplash、Pexels、Pixabay）涉及品牌商标、人物肖像权与禁止单独打包转售条款。使用前均须按官方许可核查。"
  - q: "使用 Cloudflare Speed Test 或 FAST.com 测速会消耗我的机场流量吗？"
    a: "会。如果您在开启代理连接的状态下打开测速网站，测速下载和上传产生的数百 MB 乃至数 GB 数据会直接计入您所连接机场套餐的流量消耗（若节点存在高倍率则会扣得更快）。"
  - q: "为什么免费资源中心不收录免费 SSR/Clash 订阅或激活码分享？"
    a: "根据查机场安全与合规准则，严禁收录来历不明的免费机场订阅、盗版软件、破解激活码、共享付费账号及破解 API；本中心仅汇总官方可查的合法免费与开源生产力工具。"
  - q: "免费资源里的“免费 AI 资源（ChatGPT Free、Ollama 等）”和 AI 工具库有什么关系？"
    a: "通用 AI 产品核心档案统一由 /ai/ 维护，免费资源中心在免费 AI 分类下聚焦免费基础计划与本地零 API 费推理工具（Ollama / LM Studio）的许可及硬件门槛，保持实体跨库一致。"
---

# 免费资源分享中心（48 项）：合法入口、免费类型与许可核查

> **Answer-First 核心结论：** 本中心完整导入 **48 项合法免费与开源资源档案**（八大分类）及 **144 条原始问答**。每一项资源均严格区分 **开源桌面软件**、**免费公共网络与检测服务**、**免费基础计划 / 限时额度** 以及 **开放授权设计素材**。**查机场绝不收录任何盗版软件、破解激活码、共享付费账号或来历不明的免费机场订阅**，亦不强行将免费工具绑定机场购买。

## 一、交互式全库 48 项免费资源筛选表 {#interactive-resources}

<EntityCatalogTable kind="resources" />

## 二、九种“免费属性”与商用边界核查表 {#free-types-matrix}

| 免费类型标签 | 代表资源举例 | 常见隐藏边界与商用前必核项 |
|---|---|---|
| **开源桌面软件** | 7-Zip、VLC、OBS Studio、GIMP、Inkscape、Audacity、LibreOffice | 开源许可证不同（GPL/LGPL/MPL 等），二次分发源码与插件集成须合规 |
| **免费公共服务** | Cloudflare Speed Test、FAST.com、Google Public DNS、RIPEstat | 测速会耗费代理流量；公共 DNS 不等于加密 VPN 翻墙 |
| **免费站长与建站托管** | Google Search Console、Bing Webmaster Tools、GitHub Pages、Cloudflare Pages、VitePress、Astro、Pagefind | 受限于构建分钟数、月带宽配额与站点服务条款；Pagefind 完全离线纯静态运行 |
| **免费设计素材与字体** | Unsplash、Pexels、Pixabay、Google Fonts、Lucide、unDraw | 免费可下载 ≠ 拥有照片中人物肖像、商标或艺术品的无限制商业转售权 |
| **免费在线与办公工具** | PDF24 Tools、Squoosh、Photopea、draw.io、Excalidraw | 处理敏感合同或私人图片时优先选用本地版或纯浏览器端离线运算（如 Squoosh/Excalidraw） |
| **免费开源学习阅读** | MDN Web Docs、freeCodeCamp、MIT OCW、OpenStax、Project Gutenberg | 核对具体课程 CC 协议（如 CC BY-NC 非商用限制）与公版书跨司法辖区版权期 |
| **免费基础版网络/AI** | Proton VPN Free、Windscribe Free、ChatGPT Free、Perplexity | 免费 VPN 普遍存在节点地区极少、单月流量上限或限速限制，仅适合合规轻量测试 |
| **本地 AI 推理工具** | Ollama、LM Studio | 软件可本地免费跑，但所下载具体大模型权重（Llama/Qwen 等）各自带有独立商用许可上限 |

## 三、八大分类 48 项免费资源全量静态档案与问答 {#all-48-resources}

### 免费网络资源与检测（共 6 项）

#### FR-001 · Cloudflare Speed Test（Cloudflare） {#cloudflare-speed-test}
- **资源 ID**：`cloudflare-speed-test` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费公共服务。**
- **官方入口**：[https://speed.cloudflare.com/](https://speed.cloudflare.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：检测当前连接的下载、上传、延迟等网络指标，适合记录不同时间的网络表现。
- **许可与使用限制**：测量目标、设备、Wi-Fi环境及测试时段都会影响结果；不等于所有应用速度，也不是机场综合排名。
- **核心问答**：**Cloudflare Speed Test是什么？** 检测当前连接的下载、上传、延迟等网络指标，适合记录不同时间的网络表现。；**Cloudflare测速能代表所有机场的速度吗？** 不能。结果仅反映当前条件下到相应测试服务的连接表现。

#### FR-002 · FAST.com（Netflix） {#fast-com}
- **资源 ID**：`fast-com` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费公共服务。**
- **官方入口**：[https://fast.com/](https://fast.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供面向互联网连接的测速界面，可用于了解下载及更多连接指标。
- **许可与使用限制**：测速消耗流量；对Netflix测速基础设施的结果不等于Netflix账号可用性或视频解锁情况。
- **核心问答**：**FAST.com是什么？** 提供面向互联网连接的测速界面，可用于了解下载及更多连接指标。；**FAST测速成功意味着Netflix能观看吗？** 不意味着。测速与账号、内容授权及平台地区规则是不同事项。

#### FR-003 · Google Public DNS（Google） {#google-public-dns}
- **资源 ID**：`google-public-dns` ｜ **适用平台**：支持自定义DNS的设备及网络 ｜ **免费类型**：**免费公共服务。**
- **官方入口**：[https://developers.google.com/speed/public-dns](https://developers.google.com/speed/public-dns){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供公共递归DNS解析服务，用于了解域名解析及诊断DNS问题。
- **许可与使用限制**：DNS不等于VPN，不能保证隐藏IP、解决网络中断或解除服务限制；配置前记录原设置。
- **核心问答**：**Google Public DNS是什么？** 提供公共递归DNS解析服务，用于了解域名解析及诊断DNS问题。；**更换DNS就是更换出口IP吗？** 不是。DNS主要负责名称解析，通常不改变网络出口IP。

#### FR-004 · RIPEstat（RIPE NCC） {#ripestat}
- **资源 ID**：`ripestat` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费公共查询。**
- **官方入口**：[https://stat.ripe.net/](https://stat.ripe.net/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：查询IP地址、ASN及互联网路由相关数据，适合网络实体研究。
- **许可与使用限制**：注册地址、路由公告与真实服务器位置不是同一个概念；不应据此断言住宅IP或安全性。
- **核心问答**：**RIPEstat是什么？** 查询IP地址、ASN及互联网路由相关数据，适合网络实体研究。；**ASN能证明某个节点是住宅IP吗？** 不能。ASN提供网络归属等线索，住宅属性需额外可靠证据。

#### FR-005 · Proton VPN Free（Proton） {#proton-vpn-free}
- **资源 ID**：`proton-vpn-free` ｜ **适用平台**：官方支持平台 ｜ **免费类型**：**免费基础套餐。**
- **官方入口**：[https://protonvpn.com/free-vpn](https://protonvpn.com/free-vpn){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：官方提供的免费VPN产品，适合研究免费与付费VPN的服务差异。
- **许可与使用限制**：免费节点、设备、功能及地区条件以官方当前页面为准；不承诺平台解锁、匿名性或实际速度。
- **核心问答**：**Proton VPN Free是什么？** 官方提供的免费VPN产品，适合研究免费与付费VPN的服务差异。；**免费版是否等于付费版全部权益？** 不是。免费计划和付费计划的功能范围不同，需要查看当前官方对照表。

#### FR-006 · Windscribe Free（Windscribe） {#windscribe-free}
- **资源 ID**：`windscribe-free` ｜ **适用平台**：官方支持平台 ｜ **免费类型**：**免费基础套餐。**
- **官方入口**：[https://windscribe.com/features/use-for-free](https://windscribe.com/features/use-for-free){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：官方免费VPN计划，可作为免费额度、地区选择与账户条件研究对象。
- **许可与使用限制**：流量额度及验证条件可能变化；不写未经核验的固定GB数，不保证流媒体或AI平台可用。
- **核心问答**：**Windscribe Free是什么？** 官方免费VPN计划，可作为免费额度、地区选择与账户条件研究对象。；**免费额度是永久无限的吗？** 不应这样理解。免费计划的流量和使用条件以现行官方规则为准。

### 免费SEO与网站检测（共 6 项）

#### FR-007 · Google Search Console（Google） {#google-search-console}
- **资源 ID**：`google-search-console` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费站长工具。**
- **官方入口**：[https://search.google.com/search-console/about](https://search.google.com/search-console/about){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：查看Google搜索表现、索引及抓取相关信息，辅助网站维护。
- **许可与使用限制**：需要验证站点所有权；数据有延迟，提交URL及Sitemap不等于收录承诺。
- **核心问答**：**Google Search Console是什么？** 查看Google搜索表现、索引及抓取相关信息，辅助网站维护。；**提交Sitemap后是否一定收录？** 不一定。Sitemap帮助发现URL，最终索引由搜索引擎决定。

#### FR-008 · Bing Webmaster Tools（Microsoft） {#bing-webmaster-tools}
- **资源 ID**：`bing-webmaster-tools` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费站长工具。**
- **官方入口**：[https://www.bing.com/webmasters/](https://www.bing.com/webmasters/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`entry_visited`（入口已访问；细则待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：用于Bing搜索表现、站点管理和索引相关工作。
- **许可与使用限制**：官方入口为动态页面，本轮未读取完整功能说明；具体报告、配额及验证方式待核验。
- **核心问答**：**Bing Webmaster Tools是什么？** 用于Bing搜索表现、站点管理和索引相关工作。；**Google收录是否代表Bing也收录？** 不是。不同搜索引擎独立发现、抓取和索引网页。

#### FR-009 · PageSpeed Insights（Google） {#pagespeed-insights}
- **资源 ID**：`pagespeed-insights` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费检测工具。**
- **官方入口**：[https://pagespeed.web.dev/](https://pagespeed.web.dev/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：分析页面性能，并在有数据时展示实验室与真实用户体验指标。
- **许可与使用限制**：实验室分数不等同现场体验；缺少CrUX数据不代表网站故障。
- **核心问答**：**PageSpeed Insights是什么？** 分析页面性能，并在有数据时展示实验室与真实用户体验指标。；**性能100分是否保证排名第一？** 不能。性能是用户体验相关因素之一，不是搜索排名保证。

#### FR-010 · Rich Results Test（Google） {#rich-results-test}
- **资源 ID**：`rich-results-test` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费检测工具。**
- **官方入口**：[https://search.google.com/test/rich-results](https://search.google.com/test/rich-results){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：检查页面或代码是否符合Google支持的富媒体搜索结果类型相关要求。
- **许可与使用限制**：检测通过不保证获得富媒体结果；并非所有Schema类型都属于Google富结果支持范围。
- **核心问答**：**Rich Results Test是什么？** 检查页面或代码是否符合Google支持的富媒体搜索结果类型相关要求。；**富结果测试通过是否保证显示FAQ？** 不保证。展示取决于Google政策、资格及搜索系统判断。

#### FR-011 · Schema Markup Validator（Schema.org） {#schema-validator}
- **资源 ID**：`schema-validator` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费检测工具。**
- **官方入口**：[https://validator.schema.org/](https://validator.schema.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：检查网页中的Schema.org结构化标记及相关问题。
- **许可与使用限制**：语法正确不代表事实正确，也不代表获得搜索结果展示资格。
- **核心问答**：**Schema Markup Validator是什么？** 检查网页中的Schema.org结构化标记及相关问题。；**GEO需要特殊Schema吗？** 没有普遍必须使用的GEO专用Schema；应使用适合真实页面的标准标记。

#### FR-012 · W3C Markup Validator（W3C） {#w3c-validator}
- **资源 ID**：`w3c-validator` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费检测工具。**
- **官方入口**：[https://validator.w3.org/](https://validator.w3.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：检查网页标记，提供URL、上传文件或直接输入等方式。
- **许可与使用限制**：标记验证不能替代无障碍、浏览器、SEO和安全测试；现代HTML可另查官方Nu检查器。
- **核心问答**：**W3C Markup Validator是什么？** 检查网页标记，提供URL、上传文件或直接输入等方式。；**HTML没有错误是否等于全站SEO合格？** 不等于。仍需检查可索引性、内容质量、链接、规范URL与体验。

### 免费建站与开发资源（共 6 项）

#### FR-013 · GitHub（GitHub） {#github}
- **资源 ID**：`github` ｜ **适用平台**：网页、Git客户端 ｜ **免费类型**：**免费基础功能。**
- **官方入口**：[https://github.com/](https://github.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；现行权益待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：代码仓库及版本协作平台，可管理博客源代码与内容更新。
- **许可与使用限制**：免费账号不代表所有CI、存储及企业功能免费；公共仓库会公开内容。
- **核心问答**：**GitHub是什么？** 代码仓库及版本协作平台，可管理博客源代码与内容更新。；**公共仓库可以存订阅令牌吗？** 不可以公开私人令牌或账户密码；误提交应立即撤销并轮换凭据。

#### FR-014 · GitHub Pages（GitHub） {#github-pages}
- **资源 ID**：`github-pages` ｜ **适用平台**：静态HTML/CSS/JS ｜ **免费类型**：**免费托管条件适用。**
- **官方入口**：[https://pages.github.com/](https://pages.github.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；使用政策须另核；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：可从GitHub仓库发布静态网站，适合项目文档及符合政策的站点。
- **许可与使用限制**：免费账户公开仓库条件及使用政策需要遵守；不能默认适合作为商业交易或商业SaaS托管。
- **核心问答**：**GitHub Pages是什么？** 可从GitHub仓库发布静态网站，适合项目文档及符合政策的站点。；**GitHub Pages适合任意商业用途吗？** 不是。需先核对官方使用限制，选择符合项目性质的托管服务。

#### FR-015 · Cloudflare Pages（Cloudflare） {#cloudflare-pages}
- **资源 ID**：`cloudflare-pages` ｜ **适用平台**：静态站点及适用Functions ｜ **免费类型**：**免费额度。**
- **官方入口**：[https://pages.cloudflare.com/](https://pages.cloudflare.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供静态站点部署能力，可接入Git仓库或使用支持的上传方式。
- **许可与使用限制**：构建、文件、项目及Functions等资源限制随计划变化；域名注册并非随托管免费。
- **核心问答**：**Cloudflare Pages是什么？** 提供静态站点部署能力，可接入Git仓库或使用支持的上传方式。；**免费托管是否包含免费自定义域名？** 不必然。自定义域名通常需要另行取得，且遵守托管计划条件。

#### FR-016 · Astro（Astro项目） {#astro}
- **资源 ID**：`astro` ｜ **适用平台**：Node.js开发环境 ｜ **免费类型**：**开源软件。**
- **官方入口**：[https://astro.build/](https://astro.build/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；版本待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：面向内容网站的Web框架，适用于Markdown博客、静态内容与按需交互。
- **许可与使用限制**：开源框架不包含域名、服务器、外部API的全部成本；版本和Node要求需核对。
- **核心问答**：**Astro是什么？** 面向内容网站的Web框架，适用于Markdown博客、静态内容与按需交互。；**Astro必须部署服务器吗？** 静态构建可以发布到合适的静态托管；动态渲染则需对应运行环境。

#### FR-017 · VitePress（VitePress项目） {#vitepress}
- **资源 ID**：`vitepress` ｜ **适用平台**：Node.js开发环境 ｜ **免费类型**：**开源软件。**
- **官方入口**：[https://vitepress.dev/](https://vitepress.dev/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；版本待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：基于Vite与Vue的静态站点生成器，适合知识库、技术文档及自定义主题博客。
- **许可与使用限制**：不是开箱即用的所有商业博客功能集合；需按实际配置实现SEO和路由。
- **核心问答**：**VitePress是什么？** 基于Vite与Vue的静态站点生成器，适合知识库、技术文档及自定义主题博客。；**VitePress可用于普通博客吗？** 可以，但需要根据博客需求实现内容布局、导航及搜索等功能。

#### FR-018 · Pagefind（Pagefind项目） {#pagefind}
- **资源 ID**：`pagefind` ｜ **适用平台**：静态HTML及浏览器 ｜ **免费类型**：**开源软件。**
- **官方入口**：[https://pagefind.app/](https://pagefind.app/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；版本待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：在构建后索引静态HTML，提供无需常驻搜索服务器的站内全文检索。
- **许可与使用限制**：中文分词、语言支持、索引大小及版本行为需确认；不等于Google/Bing索引。
- **核心问答**：**Pagefind是什么？** 在构建后索引静态HTML，提供无需常驻搜索服务器的站内全文检索。；**Pagefind能让网站自动被Google收录吗？** 不能。它提供站内搜索，不负责外部搜索引擎索引。

### 免费设计素材与字体（共 6 项）

#### FR-019 · Unsplash（Unsplash） {#unsplash}
- **资源 ID**：`unsplash` ｜ **适用平台**：网页 ｜ **免费类型**：**免费授权素材与付费内容并存。**
- **官方入口**：[https://unsplash.com/](https://unsplash.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供摄影素材，适合编辑插图、博客封面及背景研究。
- **许可与使用限制**：区分免费授权和Unsplash+；不得把原图无实质修改转售或复制图库；人物肖像和商标权需另核。
- **核心问答**：**Unsplash是什么？** 提供摄影素材，适合编辑插图、博客封面及背景研究。；**免费图片可以直接转售原图吗？** 不能据免费授权作此推断。须遵守相应素材许可的再销售限制。

#### FR-020 · Pexels（Pexels） {#pexels}
- **资源 ID**：`pexels` ｜ **适用平台**：网页 ｜ **免费类型**：**免费授权素材。**
- **官方入口**：[https://www.pexels.com/](https://www.pexels.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供图片及视频素材，适合博客配图、视频及视觉设计。
- **许可与使用限制**：免费许可不自动覆盖商标、肖像或暗示代言；不得不加修改转售素材。
- **核心问答**：**Pexels是什么？** 提供图片及视频素材，适合博客配图、视频及视觉设计。；**能把素材人物当成机场真实客户吗？** 不能。素材图片不是实际客户证明，也不应暗示人物代言。

#### FR-021 · Pixabay（Pixabay） {#pixabay}
- **资源 ID**：`pixabay` ｜ **适用平台**：网页 ｜ **免费类型**：**免费授权素材。**
- **官方入口**：[https://pixabay.com/](https://pixabay.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：涵盖图像、视频、音乐、音效等内容，适合多媒体资源研究。
- **许可与使用限制**：不同作品可能涉及第三方权利；不得将单独素材当作可自由转售资源包，音乐还需考虑平台权利声明。
- **核心问答**：**Pixabay是什么？** 涵盖图像、视频、音乐、音效等内容，适合多媒体资源研究。；**免版税是否等于没有版权？** 不是。免版税描述授权方式，仍有版权及使用限制。

#### FR-022 · Google Fonts（Google Fonts） {#google-fonts}
- **资源 ID**：`google-fonts` ｜ **适用平台**：网页、字体文件 ｜ **免费类型**：**开放字体资源。**
- **官方入口**：[https://fonts.google.com/](https://fonts.google.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`entry_visited`（入口已访问；许可证细则待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：用于选择网站字体、排版及字体自托管研究。
- **许可与使用限制**：本轮许可证页面未返回可读正文；逐字体核对许可，改名、再分发及商标条件不能概括。
- **核心问答**：**Google Fonts是什么？** 用于选择网站字体、排版及字体自托管研究。；**Google Fonts字体都可任意修改再分发吗？** 不应概括，须遵循选定字体的具体许可证及名称限制。

#### FR-023 · Lucide（Lucide项目） {#lucide}
- **资源 ID**：`lucide` ｜ **适用平台**：SVG及前端组件 ｜ **免费类型**：**开源图标。**
- **官方入口**：[https://lucide.dev/](https://lucide.dev/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供一致的线性图标体系，可用于导航、工具及数据界面。
- **许可与使用限制**：遵循图标及软件许可证、保留要求的声明；不把第三方品牌图标冒充认证。
- **核心问答**：**Lucide是什么？** 提供一致的线性图标体系，可用于导航、工具及数据界面。；**图标能替代按钮文字或可访问名称吗？** 不能一概替代。仅图标按钮也需要明确的可访问名称。

#### FR-024 · unDraw（unDraw） {#undraw}
- **资源 ID**：`undraw` ｜ **适用平台**：SVG及网页 ｜ **免费类型**：**免费授权插画。**
- **官方入口**：[https://undraw.co/](https://undraw.co/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供可用于项目的插画，适合知识专题、空状态及使用指南。
- **许可与使用限制**：许可禁止复制其服务、素材包再分发及特定机器学习用途；具体以官方条款为准。
- **核心问答**：**unDraw是什么？** 提供可用于项目的插画，适合知识专题、空状态及使用指南。；**能把unDraw素材打包做自己的资源下载站吗？** 不能默认允许，官方许可明确限制素材包再分发与复制服务。

### 免费在线与办公工具（共 6 项）

#### FR-025 · PDF24 Tools（PDF24） {#pdf24}
- **资源 ID**：`pdf24` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费在线工具。**
- **官方入口**：[https://tools.pdf24.org/](https://tools.pdf24.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供PDF合并、拆分、转换、压缩等工具，适合普通文档处理。
- **许可与使用限制**：在线处理可能上传文件；含身份证、合同、账号或订阅信息的文件优先使用可信离线方案。
- **核心问答**：**PDF24 Tools是什么？** 提供PDF合并、拆分、转换、压缩等工具，适合普通文档处理。；**敏感PDF适合直接上传吗？** 不建议默认上传。先核对隐私和处理方式，敏感材料优先离线。

#### FR-026 · Squoosh（Squoosh项目） {#squoosh}
- **资源 ID**：`squoosh` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费在线图像工具。**
- **官方入口**：[https://squoosh.app/](https://squoosh.app/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：用于图像压缩、编码格式及质量对照，适合博客图片性能优化。
- **许可与使用限制**：有损压缩可能损失细节；不能把压缩后的图像当作未修改原始证据。
- **核心问答**：**Squoosh是什么？** 用于图像压缩、编码格式及质量对照，适合博客图片性能优化。；**压缩越小是否越好？** 不是。需要在画质、可读性和页面性能之间权衡。

#### FR-027 · Photopea（Photopea） {#photopea}
- **资源 ID**：`photopea` ｜ **适用平台**：浏览器 ｜ **免费类型**：**免费基础功能。**
- **官方入口**：[https://www.photopea.com/](https://www.photopea.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供浏览器图像编辑能力，适合简单封面、图层和设计文件处理。
- **许可与使用限制**：免费功能和付费权益需核对；第三方PSD模板及素材有独立授权。
- **核心问答**：**Photopea是什么？** 提供浏览器图像编辑能力，适合简单封面、图层和设计文件处理。；**使用免费编辑器就能商用任意模板吗？** 不能。软件使用权与模板、字体和图片的版权是不同事项。

#### FR-028 · diagrams.net / draw.io（draw.io项目） {#drawio}
- **资源 ID**：`drawio` ｜ **适用平台**：浏览器及官方桌面版本 ｜ **免费类型**：**免费基础工具。**
- **官方入口**：[https://app.diagrams.net/](https://app.diagrams.net/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；具体版本权益待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：用于流程图、架构图及技术关系图制作。
- **许可与使用限制**：集成产品可能有独立费用；示意架构不等于真实测试线路。
- **核心问答**：**diagrams.net / draw.io是什么？** 用于流程图、架构图及技术关系图制作。；**能用示意图证明某品牌真实线路吗？** 不能。真实线路需要独立证据；示意图应明确标注。

#### FR-029 · Excalidraw（Excalidraw项目） {#excalidraw}
- **资源 ID**：`excalidraw` ｜ **适用平台**：浏览器 ｜ **免费类型**：**开源组件及在线基础功能。**
- **官方入口**：[https://excalidraw.com/](https://excalidraw.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`entry_visited`（入口已访问；细则待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：适合手绘风白板、概念图、文章解释图及早期界面草图。
- **许可与使用限制**：本轮应用入口未返回完整正文；同步、团队及商业服务条件需另核；分享前检查内容。
- **核心问答**：**Excalidraw是什么？** 适合手绘风白板、概念图、文章解释图及早期界面草图。；**手绘图能代替完整技术文档吗？** 不能。应同时提供概念、条件及事实说明。

#### FR-030 · LibreOffice（The Document Foundation） {#libreoffice}
- **资源 ID**：`libreoffice` ｜ **适用平台**：Windows/macOS/Linux等官方支持系统 ｜ **免费类型**：**开源办公软件。**
- **官方入口**：[https://www.libreoffice.org/](https://www.libreoffice.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供文档、电子表格及演示文稿等办公编辑能力。
- **许可与使用限制**：复杂Office格式、宏与字体不一定完全兼容；模板与插件需单独核对。
- **核心问答**：**LibreOffice是什么？** 提供文档、电子表格及演示文稿等办公编辑能力。；**能保证所有Office文档完全一致吗？** 不能，尤其复杂排版、宏及字体需逐份验证。

### 免费开源桌面软件（共 6 项）

#### FR-031 · 7-Zip（7-Zip项目） {#7zip}
- **资源 ID**：`7zip` ｜ **适用平台**：Windows及官方提供的其他构建 ｜ **免费类型**：**免费开源软件。**
- **官方入口**：[https://www.7-zip.org/](https://www.7-zip.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；版本待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：用于压缩与解压缩多种归档格式。
- **许可与使用限制**：不同格式及平台支持有差异；密码保护压缩包不等于文件安全，来源不明文件不要运行。
- **核心问答**：**7-Zip是什么？** 用于压缩与解压缩多种归档格式。；**压缩文件加密能证明内容安全吗？** 不能。加密保护访问不等于内容无恶意软件。

#### FR-032 · VLC media player（VideoLAN） {#vlc}
- **资源 ID**：`vlc` ｜ **适用平台**：桌面及官方支持移动平台 ｜ **免费类型**：**免费开源软件。**
- **官方入口**：[https://www.videolan.org/vlc/](https://www.videolan.org/vlc/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；版本待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：本地及支持来源的媒体播放工具，适合媒体格式及字幕知识。
- **许可与使用限制**：不是免费影视版权来源；播放能力不意味着合法获取任意付费内容。
- **核心问答**：**VLC media player是什么？** 本地及支持来源的媒体播放工具，适合媒体格式及字幕知识。；**VLC能免费提供所有电影吗？** 不能。它是播放器，不是影视版权服务。

#### FR-033 · OBS Studio（OBS Project） {#obs}
- **资源 ID**：`obs` ｜ **适用平台**：Windows/macOS/Linux ｜ **免费类型**：**免费开源软件。**
- **官方入口**：[https://obsproject.com/](https://obsproject.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；版本待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：用于录屏、视频采集和直播制作，适合制作真实教程。
- **许可与使用限制**：直播平台服务、插件和素材可能收费；录制应有权限并避免泄露订阅、密码和个人信息。
- **核心问答**：**OBS Studio是什么？** 用于录屏、视频采集和直播制作，适合制作真实教程。；**录屏可以公开账号和订阅链接吗？** 不应公开。制作教程时应遮盖账户凭据及私人订阅。

#### FR-034 · GIMP（GIMP项目） {#gimp}
- **资源 ID**：`gimp` ｜ **适用平台**：Windows/macOS/Linux等 ｜ **免费类型**：**免费开源软件。**
- **官方入口**：[https://www.gimp.org/](https://www.gimp.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；版本待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：本地图像编辑工具，可用于裁剪、图层、图像调整及网页配图。
- **许可与使用限制**：与其他编辑器的专有格式及插件兼容性需验证；不能将修图结果冒充原始测试截图。
- **核心问答**：**GIMP是什么？** 本地图像编辑工具，可用于裁剪、图层、图像调整及网页配图。；**能用GIMP改测速数字作为实际证据吗？** 不能。测试证据只能作清晰标注及必要脱敏，不得篡改测量值。

#### FR-035 · Inkscape（Inkscape项目） {#inkscape}
- **资源 ID**：`inkscape` ｜ **适用平台**：Windows/macOS/Linux等 ｜ **免费类型**：**免费开源软件。**
- **官方入口**：[https://inkscape.org/](https://inkscape.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；版本待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：以矢量图形编辑为核心，适合原创Logo、图标及网络概念插图。
- **许可与使用限制**：字体与导入素材各有授权；品牌标识不能伪造官方认证。
- **核心问答**：**Inkscape是什么？** 以矢量图形编辑为核心，适合原创Logo、图标及网络概念插图。；**SVG是否适合所有照片？** 不一定。照片通常适合栅格格式，SVG适合矢量形状和图标。

#### FR-036 · Audacity（Audacity项目） {#audacity}
- **资源 ID**：`audacity` ｜ **适用平台**：Windows/macOS/Linux等 ｜ **免费类型**：**免费开源软件。**
- **官方入口**：[https://www.audacityteam.org/](https://www.audacityteam.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；版本待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：本地音频录制与编辑工具，适合教程旁白及音频基础知识。
- **许可与使用限制**：音乐、配音、插件及可选云服务有独立条款；不得录制或传播无权使用的音频。
- **核心问答**：**Audacity是什么？** 本地音频录制与编辑工具，适合教程旁白及音频基础知识。；**免费编辑软件是否给音乐商用权？** 不会。音频内容版权与编辑软件许可相互独立。

### 免费学习、文档与电子书（共 6 项）

#### FR-037 · MDN Web Docs（MDN / Mozilla） {#mdn}
- **资源 ID**：`mdn` ｜ **适用平台**：网页 ｜ **免费类型**：**免费公共技术文档。**
- **官方入口**：[https://developer.mozilla.org/](https://developer.mozilla.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；版本待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：Web标准、HTML、CSS、JavaScript及浏览器API学习资料。
- **许可与使用限制**：浏览器支持与标准演进需查阅当前兼容表；引用和代码复用遵守页面许可。
- **核心问答**：**MDN Web Docs是什么？** Web标准、HTML、CSS、JavaScript及浏览器API学习资料。；**MDN中的所有API都能在所有浏览器使用吗？** 不能，需要查看对应兼容性、版本及实验性状态。

#### FR-038 · freeCodeCamp（freeCodeCamp） {#freecodecamp}
- **资源 ID**：`freecodecamp` ｜ **适用平台**：网页 ｜ **免费类型**：**免费学习资源。**
- **官方入口**：[https://www.freecodecamp.org/](https://www.freecodecamp.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；课程待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供编程课程和练习，适合从基础向实际项目学习。
- **许可与使用限制**：课程、证书规则及语言覆盖会更新；学习证书不等同学位或工作保证。
- **核心问答**：**freeCodeCamp是什么？** 提供编程课程和练习，适合从基础向实际项目学习。；**完成课程保证找到工作吗？** 不能保证。课程能提供学习路径，但就业还取决于能力和市场条件。

#### FR-039 · MIT OpenCourseWare（Massachusetts Institute of Technology） {#mit-ocw}
- **资源 ID**：`mit-ocw` ｜ **适用平台**：网页及课程提供的下载方式 ｜ **免费类型**：**开放课程材料。**
- **官方入口**：[https://ocw.mit.edu/](https://ocw.mit.edu/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：公开MIT课程材料，可用于自主学习及研究。
- **许可与使用限制**：并非正式入学、学位或导师服务；课程资源内第三方内容许可可能不同。
- **核心问答**：**MIT OpenCourseWare是什么？** 公开MIT课程材料，可用于自主学习及研究。；**学习OCW能获得MIT学位吗？** 不能仅凭自主学习OCW获得MIT学位。

#### FR-040 · Khan Academy（Khan Academy） {#khan-academy}
- **资源 ID**：`khan-academy` ｜ **适用平台**：网页及官方应用 ｜ **免费类型**：**免费学习资源。**
- **官方入口**：[https://www.khanacademy.org/](https://www.khanacademy.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`candidate`（入口候选；收费条件待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供基础学科的讲解和练习资源，适合巩固知识。
- **许可与使用限制**：额外产品可能有不同收费规则；语言、地区和课程覆盖需核验。
- **核心问答**：**Khan Academy是什么？** 提供基础学科的讲解和练习资源，适合巩固知识。；**所有扩展服务都永久免费吗？** 不应这样推断，需区别主要学习资源与其他产品。

#### FR-041 · OpenStax（OpenStax / Rice University） {#openstax}
- **资源 ID**：`openstax` ｜ **适用平台**：网页及对应教材格式 ｜ **免费类型**：**开放教材。**
- **官方入口**：[https://openstax.org/](https://openstax.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`entry_visited`（入口已访问；许可证及价格待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供开放教材资源，适合系统学习及课堂参考。
- **许可与使用限制**：本轮入口需JavaScript；各教材许可证、印刷版费用及补充服务需逐项核对。
- **核心问答**：**OpenStax是什么？** 提供开放教材资源，适合系统学习及课堂参考。；**开放教材的纸质版也一定免费吗？** 不一定。数字阅读、印刷和附加服务可能有不同成本。

#### FR-042 · Project Gutenberg（Project Gutenberg） {#project-gutenberg}
- **资源 ID**：`project-gutenberg` ｜ **适用平台**：网页、电子阅读器 ｜ **免费类型**：**公共领域及授权电子书。**
- **官方入口**：[https://www.gutenberg.org/](https://www.gutenberg.org/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供大量合法可访问的电子书，以公版作品为重要组成。
- **许可与使用限制**：美国公版状态不自动适用于所有国家；每本书的版权声明及商标使用条件须核对。
- **核心问答**：**Project Gutenberg是什么？** 提供大量合法可访问的电子书，以公版作品为重要组成。；**古登堡计划所有作品在全球都无版权吗？** 不能这样认定。版权期限和权利状态可能因国家及作品而异。

### 免费AI资源（共 6 项）

#### FR-043 · ChatGPT Free（OpenAI） {#chatgpt-free}
- **资源 ID**：`chatgpt-free` ｜ **适用平台**：官方支持的网页及应用 ｜ **免费类型**：**免费基础计划。**
- **官方入口**：[https://chatgpt.com/](https://chatgpt.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；额度待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：可用于对话、写作、学习及资料处理，具体功能受免费计划限制。
- **许可与使用限制**：免费计划不是无限模型额度、免费API或所有功能；地区与账号资格按官方政策。
- **核心问答**：**ChatGPT Free是什么？** 可用于对话、写作、学习及资料处理，具体功能受免费计划限制。；**免费ChatGPT等于免费API吗？** 不等于。聊天产品和API是独立产品及计费体系。

#### FR-044 · Claude Free（Anthropic） {#claude-free}
- **资源 ID**：`claude-free` ｜ **适用平台**：官方支持的网页及应用 ｜ **免费类型**：**免费基础计划。**
- **官方入口**：[https://claude.ai/](https://claude.ai/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：用于对话、文本分析和写作等，官方提供零价基础计划。
- **许可与使用限制**：有使用限制；API、付费功能与地区支持分别核验，不公布未经确认的模型额度。
- **核心问答**：**Claude Free是什么？** 用于对话、文本分析和写作等，官方提供零价基础计划。；**Claude免费版是否无限制使用？** 不是。官方免费计划有使用条件及额度限制。

#### FR-045 · Gemini（Google） {#gemini-free}
- **资源 ID**：`gemini-free` ｜ **适用平台**：官方支持的网页及应用 ｜ **免费类型**：**免费基础入口候选。**
- **官方入口**：[https://gemini.google.com/](https://gemini.google.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`entry_visited`（入口已访问；免费权益待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：Google的AI助手，可用于问答、学习和创作等任务。
- **许可与使用限制**：本轮入口仅返回登录界面；免费模型、功能、地区及账号要求须核实。
- **核心问答**：**Gemini是什么？** Google的AI助手，可用于问答、学习和创作等任务。；**Gemini登录失败一定是网络问题吗？** 不是，还可能涉及账户、地区、权限、服务状态或客户端条件。

#### FR-046 · Perplexity（Perplexity） {#perplexity-free}
- **资源 ID**：`perplexity-free` ｜ **适用平台**：官方支持的网页及应用 ｜ **免费类型**：**免费基础入口候选。**
- **官方入口**：[https://www.perplexity.ai/](https://www.perplexity.ai/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`entry_visited`（入口已访问；权益待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：面向信息检索及问答的AI工具，适合研究来源引用。
- **许可与使用限制**：本轮入口未返回可读完整正文；免费检索额度及高级功能条件待核实；引用仍可能错误。
- **核心问答**：**Perplexity是什么？** 面向信息检索及问答的AI工具，适合研究来源引用。；**AI答案附带引用就一定正确吗？** 不一定。需要检查引用是否真正支持结论，并核对来源可靠性。

#### FR-047 · Ollama（Ollama项目） {#ollama}
- **资源 ID**：`ollama` ｜ **适用平台**：官方支持的计算机系统 ｜ **免费类型**：**本地工具与可选云服务。**
- **官方入口**：[https://ollama.com/](https://ollama.com/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；本地许可与云计划待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：用于本地运行支持的AI模型，并提供相关云端产品。
- **许可与使用限制**：本地运行需硬件、磁盘和电力；模型有独立许可证，云端功能不默认免费。
- **核心问答**：**Ollama是什么？** 用于本地运行支持的AI模型，并提供相关云端产品。；**本地AI是否完全零成本？** 不是。即使软件不收费，也有硬件、电力及模型许可等成本。

#### FR-048 · LM Studio（LM Studio） {#lm-studio}
- **资源 ID**：`lm-studio` ｜ **适用平台**：官方支持的计算机系统 ｜ **免费类型**：**本地工具免费条件待核验。**
- **官方入口**：[https://lmstudio.ai/](https://lmstudio.ai/){target="_blank" rel="noopener noreferrer"} ｜ **状态**：`verified_docs`（正文已查阅；免费权益待核验；整理日期2026-12-09；实际安装/使用测试：未执行。）
- **功能定位**：提供本地模型相关的桌面使用体验，适合研究图形化本地AI工作流。
- **许可与使用限制**：现有产品包含其他工作及代码功能；免费条件、商用许可、云端功能与硬件要求需重新核验。
- **核心问答**：**LM Studio是什么？** 提供本地模型相关的桌面使用体验，适合研究图形化本地AI工作流。；**本地模型能随意用于商业项目吗？** 不能默认允许，软件条款和具体模型许可证都需要检查。

## 四、免费资源常见问题 (FAQ) {#faq}

**Q1：标注“免费公共服务”或“开源免费”的工具与素材，是不是一定能无条件商用？**  
不一定。例如开源软件（7-Zip、VLC、GIMP、Audacity）本身受 GPL/MIT/Apache 等开源许可证约束，而免费字体与免版税图库（Unsplash、Pexels、Pixabay）涉及品牌商标、人物肖像权与禁止单独打包转售条款。使用前均须按官方许可核查。

**Q2：使用 Cloudflare Speed Test 或 FAST.com 测速会消耗我的机场流量吗？**  
会。如果您在开启代理连接的状态下打开测速网站，测速下载和上传产生的数百 MB 乃至数 GB 数据会直接计入您所连接机场套餐的流量消耗（若节点存在高倍率则会扣得更快）。

**Q3：为什么免费资源中心不收录免费 SSR/Clash 订阅或激活码分享？**  
根据查机场安全与合规准则，严禁收录来历不明的免费机场订阅、盗版软件、破解激活码、共享付费账号及破解 API；本中心仅汇总官方可查的合法免费与开源生产力工具。

**Q4：免费资源里的“免费 AI 资源（ChatGPT Free、Ollama 等）”和 AI 工具库有什么关系？**  
通用 AI 产品核心档案统一由 /ai/ 维护，免费资源中心在免费 AI 分类下聚焦免费基础计划与本地零 API 费推理工具（Ollama / LM Studio）的许可及硬件门槛，保持实体跨库一致。
