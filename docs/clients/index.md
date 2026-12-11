---
title: "全平台代理客户端大全（28款官方入口、内核与84条问答）｜查机场"
description: "完整导入28款代理客户端档案（Clash Verge Rev、v2rayN、Shadowrocket、FlClash、Hiddify、Karing、OpenClash等），覆盖六大平台官方安全入口与84条常见问答。"
h1: "全平台代理客户端大全（28 款）：官方项目入口、内核与平台条件"
breadcrumbTitle: "代理客户端"
schemaType: "CollectionPage"
wide: true
datePublished: "2026-12-09"
dateModified: "2026-12-11"
faqItems:
  - q: "代理客户端收费和机场套餐收费是一回事吗？"
    a: "不是。第三方通用客户端是本地配置与连接软件（例如 Shadowrocket、Stash、Quantumult X、Surge 在美区 App Store 属独立付费应用），软件授权不含任何服务器节点；机场服务是您另行向网络服务商购买的订阅流量。"
  - q: "为什么老牌 Clash for Windows 已经不推荐新手再去搜索下载？"
    a: "原 Clash for Windows 早已停止维护并删库，不仅无法支持新版 VLESS/Hysteria 2 等协议，网上流传的第三方修改版安装包更存在极高的木马投毒风险。桌面端请优先使用持续维护的 Clash Verge Rev、FlClash 或 v2rayN。"
  - q: "FlClash 的官方 GitHub 仓库地址为什么有两个写法？"
    a: "2026-12-09 核验记录确认：原仓库地址 github.com/chen08209/FlClash 访问后已跳转至新地址 github.com/concord-net/FlClash，档案同时保留旧地址以方便识别历史教程。"
  - q: "Android 端安装 NekoBox 有什么官方风险警告？"
    a: "NekoBox for Android 官方项目页面明确提示维护资源有限，并特别警告用户切勿下载和使用 Google Play 商店中已被第三方控制的同名 NekoBox 应用。"
  - q: "macOS 与 OpenWrt 选择安装包前必须确认哪些硬件参数？"
    a: "macOS 必须确认芯片是 Apple Silicon (arm64) 还是 Intel (x86_64) 或 Universal 通用包；OpenWrt 软路由必须确认固件大版本（如 Nikki 要求 OpenWrt 24.10+）、CPU 架构、包管理器 (opkg/apk) 与 firewall4 防火墙依赖。"
---

# 全平台代理客户端大全（28 款）：官方项目入口、内核与平台条件

> **Answer-First 核心结论：** 本百科完整导入 **28 份独立代理客户端档案** 与 **84 条专属 AEO 问答**，覆盖 **Windows、macOS、Android、iOS/iPadOS、Linux 与 OpenWrt** 六大平台。查机场严禁收录任何破解版、来历不明 APK 或共享 App Store 账号，全部下载渠道仅链接核实后的官方 GitHub 开源仓库、官方文档或苹果应用商店页。

## 一、交互式全平台客户端检索与过滤表 {#interactive-clients}

<EntityCatalogTable kind="clients" />

## 二、六大操作系统平台选型核心要点 {#platform-guides}

1. **Windows 桌面端**：主流推荐 `Clash Verge Rev`（Mihomo 内核、规则与 TUN）、`v2rayN`（Xray/sing-box 多核心）、`FlClash`（Flutter 跨平台简洁界面）、`Clash Nyanpasu`、`Hiddify`、`Karing`、`Clash Mi`、`Clash Party`。安装前核对 x64 vs ARM64 架构与数字签名。
2. **macOS 苹果电脑**：同样覆盖上述跨平台端，外加 `Surge Mac`（高级规则与网络调试，官网独立授权）与 `sing-box for macOS (SFM)`。下载 DMG/PKG 时务必区分 Apple Silicon 与 Intel。
3. **Android 安卓手机**：重点研究 `v2rayNG`、`FlClash`、`Clash Meta for Android`、`sing-box for Android (SFA)`、`Hiddify`、`Karing`、`Clash Mi`。注意检查官方 APK 包名与签名，避开第三方控制的 Play 同名包（特别是 `NekoBox`）。
4. **iOS / iPadOS**：`Shadowrocket`（小火箭）、`Stash`、`Quantumult X`（圈 X）、`Surge 5` 在美区等 App Store 属付费软件，实际价格以各地区商店为准；免费合规方向包括 `sing-box (SFI)`、`Hiddify`、`Karing`、`Clash Mi`、`Streisand`、`Potatso`、`OneClick`。
5. **Linux 桌面与服务器**：按发行版区分 `.deb` / `.rpm` / `AppImage` 包，无传统桌面环境的主机与网关可重点考察 `v2rayA`（Web 控制台透明代理）与 `sing-box for Desktop`。
6. **OpenWrt 软路由**：`OpenClash`（Mihomo 系）、`PassWall2`（Xray/sing-box 多核心）、`Nikki`（明确要求 OpenWrt 24.10+ 与 firewall4）、`HomeProxy`（基于 sing-box）。刷入插件前务必备份配置并检查路由器剩余 Flash 空间。

## 三、全部 28 款代理客户端独立静态档案与 84 条 AEO 问答全录 {#all-28-clients}

### 01. Clash Verge Rev (`clash-verge-rev`)

- **支持平台**：Windows、macOS、Linux ｜ **官方项目/商店入口**：[https://github.com/clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Clash Verge Rev是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究Mihomo、Clash YAML、系统代理与TUN，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。桌面图形客户端，项目说明支持Windows、macOS与Linux；原资料记录Mihomo、规则及TUN。
- **核心与协议线索**：内核 `Mihomo, Clash` · 协议 `HTTP` · 研究主轴：**Mihomo、Clash YAML、系统代理与TUN**
- **专属 AEO 问答**：
  - **开启系统代理是否就等于开启TUN？** 不是。系统代理依赖应用遵循代理设置，TUN是另一类流量接管机制；具体权限、路由及行为取决于系统和客户端版本。
  - **Clash Verge Rev官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Clash Verge Rev能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Verge Rev当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 02. v2rayN (`v2rayn`)

- **支持平台**：Windows、macOS、Linux ｜ **官方项目/商店入口**：[https://github.com/2dust/v2rayN](https://github.com/2dust/v2rayN){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：v2rayN是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究多核心、节点管理与配置格式，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明支持Xray、sing-box等核心及三大桌面平台；具体协议按选用核心与版本核对。
- **核心与协议线索**：内核 `Xray, sing-box` · 协议 `HTTP` · 研究主轴：**多核心、节点管理与配置格式**
- **专属 AEO 问答**：
  - **为什么同一节点换核心后可能无法连接？** 核心实现、传输参数与版本能力可能不同；应核对节点协议、TLS及传输配置，不能认为所有核心完全兼容。
  - **v2rayN官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/2dust/v2rayN](https://github.com/2dust/v2rayN){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **v2rayN能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayN当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 03. FlClash (`flclash`)

- **支持平台**：Windows、Android、macOS、Linux ｜ **官方项目/商店入口**：[https://github.com/concord-net/FlClash](https://github.com/concord-net/FlClash){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：FlClash是面向Windows、Android、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台规则管理与Clash配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原仓库chen08209/FlClash本次访问跳转至concord-net/FlClash；保留原地址供历史教程识别。项目基于ClashMeta。
- **核心与协议线索**：内核 `ClashMeta, Clash` · 协议 `HTTP` · 研究主轴：**跨平台规则管理与Clash配置**
- **专属 AEO 问答**：
  - **旧版下载链接是否需要更新？** 需要检查项目迁移后的发布页与安装包签名；旧仓库跳转不代表任意镜像或同名安装包都可信。
  - **FlClash官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/concord-net/FlClash](https://github.com/concord-net/FlClash){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **FlClash能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及FlClash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 04. Clash Nyanpasu (`clash-nyanpasu`)

- **支持平台**：Windows、macOS、Linux ｜ **官方项目/商店入口**：[https://github.com/LibNyanpasu/clash-nyanpasu](https://github.com/LibNyanpasu/clash-nyanpasu){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Clash Nyanpasu是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究桌面配置增强、内核与迁移，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原资料记录桌面配置管理及多内核；各核心与平台的具体发行资产以项目版本为准。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `HTTP` · 研究主轴：**桌面配置增强、内核与迁移**
- **专属 AEO 问答**：
  - **能直接复用其他Clash客户端的全部设置吗？** 不能保证。订阅内容、应用偏好、覆写脚本与内核设置是不同层次，迁移时须分别核对。
  - **Clash Nyanpasu官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/LibNyanpasu/clash-nyanpasu](https://github.com/LibNyanpasu/clash-nyanpasu){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Clash Nyanpasu能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Nyanpasu当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 05. Hiddify (`hiddify`)

- **支持平台**：Windows、Android、iOS/iPadOS、macOS、Linux ｜ **官方项目/商店入口**：[https://github.com/hiddify/hiddify-app](https://github.com/hiddify/hiddify-app){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Hiddify是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台多协议及配置导入，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。
- **核心与协议线索**：内核 `Xray, sing-box` · 协议 `HTTP` · 研究主轴：**跨平台多协议及配置导入**
- **专属 AEO 问答**：
  - **自动选择节点是否保证最快？** 不保证。选择逻辑依赖测试目标、网络波动与配置；一次探测的结果不等于长期体验。
  - **Hiddify官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/hiddify/hiddify-app](https://github.com/hiddify/hiddify-app){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Hiddify能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Hiddify当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 06. Karing (`karing`)

- **支持平台**：Windows、Android、iOS/iPadOS、macOS、Linux ｜ **官方项目/商店入口**：[https://github.com/KaringX/karing](https://github.com/KaringX/karing){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Karing是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究多订阅、路由规则与sing-box生态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明支持Clash/sing-box路由规则；原资料将其列为sing-box系跨平台客户端。
- **核心与协议线索**：内核 `Clash, sing-box` · 协议 `HTTP` · 研究主轴：**多订阅、路由规则与sing-box生态**
- **专属 AEO 问答**：
  - **支持Clash规则是否意味着所有Clash YAML都能直接使用？** 不是。规则支持、配置解析与节点协议兼容性分别核对，不能以其中一项推断全部兼容。
  - **Karing官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/KaringX/karing](https://github.com/KaringX/karing){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Karing能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Karing当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 07. Clash Mi (`clash-mi`)

- **支持平台**：Windows、Android、iOS/iPadOS、macOS、Linux ｜ **官方项目/商店入口**：[https://github.com/KaringX/clashmi](https://github.com/KaringX/clashmi){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Clash Mi是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台Mihomo与YAML配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目名称及说明明确覆盖上述五类系统；具体发布包和系统要求以版本为准。
- **核心与协议线索**：内核 `Mihomo` · 协议 `HTTP` · 研究主轴：**跨平台Mihomo与YAML配置**
- **专属 AEO 问答**：
  - **Clash Mi和Karing是同一个软件吗？** 不是。它们是不同软件实体；应分别记录内核、配置能力、发行渠道与适用条件。
  - **Clash Mi官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/KaringX/clashmi](https://github.com/KaringX/clashmi){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Clash Mi能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Mi当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 08. Clash Party (`clash-party`)

- **支持平台**：Windows（原资料）；macOS、Linux安装包需按发行版核对 ｜ **官方项目/商店入口**：[https://github.com/mihomo-party-org/clash-party](https://github.com/mihomo-party-org/clash-party){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Clash Party是面向Windows（原资料）；macOS、Linux安装包需按发行版核对的网络配置与连接管理软件档案。本文重点研究项目更名、配置迁移及覆写，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。
- **核心与协议线索**：内核 `Clash` · 协议 `HTTP` · 研究主轴：**项目更名、配置迁移及覆写**
- **专属 AEO 问答**：
  - **Mihomo Party是不是停更了？** 不能仅凭旧名称判断。原项目已以Clash Party名称发布；旧教程须标注对应版本，升级前备份配置。
  - **Clash Party官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/mihomo-party-org/clash-party](https://github.com/mihomo-party-org/clash-party){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Clash Party能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Party当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 09. v2rayNG (`v2rayng`)

- **支持平台**：Android ｜ **官方项目/商店入口**：[https://github.com/2dust/v2rayNG](https://github.com/2dust/v2rayNG){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：v2rayNG是面向Android的网络配置与连接管理软件档案。本文重点研究Android节点管理、Xray与v2fly，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为Android客户端，支持Xray及v2fly核心；不要与桌面v2rayN混同。
- **核心与协议线索**：内核 `Xray` · 协议 `HTTP` · 研究主轴：**Android节点管理、Xray与v2fly**
- **专属 AEO 问答**：
  - **v2rayNG和v2rayN有什么区别？** 前者面向Android，后者是桌面客户端，核心、界面及配置导入能力须按各自版本判断。
  - **v2rayNG官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/2dust/v2rayNG](https://github.com/2dust/v2rayNG){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **v2rayNG能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayNG当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 10. Clash Meta for Android (`clash-meta-for-android`)

- **支持平台**：Android ｜ **官方项目/商店入口**：[https://github.com/MetaCubeX/ClashMetaForAndroid](https://github.com/MetaCubeX/ClashMetaForAndroid){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Clash Meta for Android是面向Android的网络配置与连接管理软件档案。本文重点研究Android规则配置、VPN权限及订阅，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方仓库说明为Android规则隧道应用；包名com.github.metacubex.clash.meta。
- **核心与协议线索**：内核 `Clash` · 协议 `HTTP` · 研究主轴：**Android规则配置、VPN权限及订阅**
- **专属 AEO 问答**：
  - **与旧Clash for Android是什么关系？** 两者不能仅凭名称视为相同发行包。应核实项目仓库、包名、维护状态与配置能力，旧教程单独标注。
  - **Clash Meta for Android官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/MetaCubeX/ClashMetaForAndroid](https://github.com/MetaCubeX/ClashMetaForAndroid){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Clash Meta for Android能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Meta for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 11. NekoBox for Android (`nekobox-android`)

- **支持平台**：Android ｜ **官方项目/商店入口**：[https://github.com/MatsuriDayo/NekoBoxForAndroid](https://github.com/MatsuriDayo/NekoBoxForAndroid){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`archived_note`）
- **核心特性与定位**：NekoBox for Android是面向Android的网络配置与连接管理软件档案。本文重点研究历史客户端、维护归档及迁移，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原项目于2026-11-21归档；原资料亦记录其同名Google Play版本被第三方控制的警告。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `HTTP` · 研究主轴：**历史客户端、维护归档及迁移**
- **专属 AEO 问答**：
  - **现在还适合把NekoBox列为首选吗？** 不宜无条件推荐原归档项目。可保留历史资料与合法迁移指南，其他同名或分叉项目须单独验证。
  - **NekoBox for Android官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/MatsuriDayo/NekoBoxForAndroid](https://github.com/MatsuriDayo/NekoBoxForAndroid){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **NekoBox for Android能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及NekoBox for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 12. sing-box for Android (`sing-box-android`)

- **支持平台**：Android ｜ **官方项目/商店入口**：[https://sing-box.sagernet.org/clients/](https://sing-box.sagernet.org/clients/){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：sing-box for Android是面向Android的网络配置与连接管理软件档案。本文重点研究官方图形客户端与原生配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方客户端目录确认Android入口；配置与协议应按sing-box文档及实际版本核对。
- **核心与协议线索**：内核 `sing-box` · 协议 `HTTP` · 研究主轴：**官方图形客户端与原生配置**
- **专属 AEO 问答**：
  - **SFA能否导入任意机场订阅？** 不能保证。原生配置、节点URI及其他客户端订阅格式不是同一概念，应核实当前客户端实际解析能力。
  - **sing-box for Android官方下载入口在哪里？** 本次核对的项目或产品页为 [https://sing-box.sagernet.org/clients/](https://sing-box.sagernet.org/clients/){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **sing-box for Android能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 13. Shadowrocket (`shadowrocket`)

- **支持平台**：iOS/iPadOS（原资料）；其他Apple设备以商店为准 ｜ **官方项目/商店入口**：[https://apps.apple.com/us/app/shadowrocket/id932747118](https://apps.apple.com/us/app/shadowrocket/id932747118){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Shadowrocket是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究Apple设备规则代理、订阅及购买条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；软件是网络工具，不附送机场服务或节点。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `HTTP` · 研究主轴：**Apple设备规则代理、订阅及购买条件**
- **专属 AEO 问答**：
  - **购买小火箭后还需要购买机场吗？** 如果没有已有的兼容网络服务或服务器配置，仍需要另行取得合法可用的服务；软件购买与服务订阅不是同一费用。
  - **Shadowrocket官方下载入口在哪里？** 本次核对的项目或产品页为 [https://apps.apple.com/us/app/shadowrocket/id932747118](https://apps.apple.com/us/app/shadowrocket/id932747118){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Shadowrocket能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Shadowrocket当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 14. Stash (`stash`)

- **支持平台**：iOS/iPadOS（原资料）；Apple TV等以商店为准 ｜ **官方项目/商店入口**：[https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Stash是面向iOS/iPadOS（原资料）；Apple TV等以商店为准的网络配置与连接管理软件档案。本文重点研究Clash风格规则、策略组与覆写，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；具体协议、覆写及平台支持参考对应版本。
- **核心与协议线索**：内核 `Clash` · 协议 `HTTP` · 研究主轴：**Clash风格规则、策略组与覆写**
- **专属 AEO 问答**：
  - **Stash支持Clash配置是否代表完全兼容Mihomo？** 不能如此推断。配置字段、策略组、覆写和协议实现存在版本差异，须核对文档与实际配置。
  - **Stash官方下载入口在哪里？** 本次核对的项目或产品页为 [https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Stash能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Stash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 15. Quantumult X (`quantumult-x`)

- **支持平台**：iOS/iPadOS（原资料）；其他Apple设备以商店为准 ｜ **官方项目/商店入口**：[https://apps.apple.com/us/app/quantumult-x/id1443988620](https://apps.apple.com/us/app/quantumult-x/id1443988620){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Quantumult X是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究规则、请求重写、脚本与DNS，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；原资料记录高级规则、重写、脚本功能。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `HTTP` · 研究主轴：**规则、请求重写、脚本与DNS**
- **专属 AEO 问答**：
  - **Quantumult X能直接使用所有Clash订阅吗？** 不保证。应区分专用配置格式、节点订阅及规则资源，第三方脚本或证书须审慎审核。
  - **Quantumult X官方下载入口在哪里？** 本次核对的项目或产品页为 [https://apps.apple.com/us/app/quantumult-x/id1443988620](https://apps.apple.com/us/app/quantumult-x/id1443988620){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Quantumult X能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Quantumult X当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 16. Surge 5 (`surge-ios`)

- **支持平台**：iOS/iPadOS ｜ **官方项目/商店入口**：[https://apps.apple.com/us/app/surge-5/id1442620678](https://apps.apple.com/us/app/surge-5/id1442620678){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Surge 5是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究移动端网络诊断、规则与授权，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；原资料记录应用内购买，具体授权和功能按地区与版本核对。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `HTTP` · 研究主轴：**移动端网络诊断、规则与授权**
- **专属 AEO 问答**：
  - **购买iOS版本是否自动获得Mac授权？** 不能假定。不同平台及授权类型可能具有不同购买条件，以官方授权说明为准。
  - **Surge 5官方下载入口在哪里？** 本次核对的项目或产品页为 [https://apps.apple.com/us/app/surge-5/id1442620678](https://apps.apple.com/us/app/surge-5/id1442620678){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Surge 5能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Surge 5当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 17. sing-box for iOS (`sing-box-ios`)

- **支持平台**：iOS/iPadOS ｜ **官方项目/商店入口**：[https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：sing-box for iOS是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究Apple官方客户端、配置及分发状态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `HTTP` · 研究主轴：**Apple官方客户端、配置及分发状态**
- **专属 AEO 问答**：
  - **找不到旧名称的sing-box应用怎么办？** 先检查项目官方Apple分发文档及当前商店入口；不能仅凭名称安装同名应用，也不建议使用来历不明的安装包。
  - **sing-box for iOS官方下载入口在哪里？** 本次核对的项目或产品页为 [https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **sing-box for iOS能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for iOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 18. Streisand (`streisand`)

- **支持平台**：iOS/iPadOS ｜ **官方项目/商店入口**：[https://apps.apple.com/us/app/streisand/id6450534064](https://apps.apple.com/us/app/streisand/id6450534064){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Streisand是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究多协议节点及Apple端版本条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；原资料列举VLESS、VMess、Trojan及Hysteria等，具体版本支持需确认。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `VLESS, VMess, Trojan, Hysteria 2, Hysteria, HTTP` · 研究主轴：**多协议节点及Apple端版本条件**
- **专属 AEO 问答**：
  - **是否支持所有Hysteria版本？** 不能只凭协议家族名称确认。Hysteria与Hysteria 2以及传输参数应按当前版本逐项核对。
  - **Streisand官方下载入口在哪里？** 本次核对的项目或产品页为 [https://apps.apple.com/us/app/streisand/id6450534064](https://apps.apple.com/us/app/streisand/id6450534064){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Streisand能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Streisand当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 19. Potatso (`potatso`)

- **支持平台**：iOS/iPadOS（原资料） ｜ **官方项目/商店入口**：[https://apps.apple.com/us/app/potatso/id1239860606](https://apps.apple.com/us/app/potatso/id1239860606){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Potatso是面向iOS/iPadOS（原资料）的网络配置与连接管理软件档案。本文重点研究协议兼容、产品变化及软件付费，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次商店资料称其兼容Mihomo(Clash)，并列出月订阅、年订阅或一次性购买；原旧协议描述作为历史资料。
- **核心与协议线索**：内核 `Mihomo, Clash` · 协议 `Shadowsocks, SOCKS, HTTP` · 研究主轴：**协议兼容、产品变化及软件付费**
- **专属 AEO 问答**：
  - **Potatso还是只支持旧版Shadowsocks吗？** 不是可靠的当前概括。当前商店说明已涉及Mihomo兼容，具体协议与收费规则应按版本及地区重新核对。
  - **Potatso官方下载入口在哪里？** 本次核对的项目或产品页为 [https://apps.apple.com/us/app/potatso/id1239860606](https://apps.apple.com/us/app/potatso/id1239860606){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Potatso能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Potatso当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 20. OneClick (`oneclick`)

- **支持平台**：iOS/iPadOS（原资料）；其他Apple设备以商店为准 ｜ **官方项目/商店入口**：[https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197](https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：OneClick是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究轻量客户端与软件身份辨别，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。商店资料列出Shadowsocks、Trojan、VMess等；原资料还记录订阅链接能力，须按版本核对。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `VMess, Shadowsocks, Trojan, SOCKS, HTTP` · 研究主轴：**轻量客户端与软件身份辨别**
- **专属 AEO 问答**：
  - **OneClick是否代表所有同名应用都兼容？** 不是。必须根据App Store产品ID及开发者身份确定软件，不能按同名搜索结果随意下载安装。
  - **OneClick官方下载入口在哪里？** 本次核对的项目或产品页为 [https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197](https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **OneClick能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及OneClick当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 21. Surge Mac (`surge-mac`)

- **支持平台**：macOS ｜ **官方项目/商店入口**：[https://nssurge.com/support/mac/release-notes/](https://nssurge.com/support/mac/release-notes/){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Surge Mac是面向macOS的网络配置与连接管理软件档案。本文重点研究桌面网络调试、授权及版本迁移，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方网站提供Mac版本发布说明，官方购买FAQ明确Mac版并非Mac App Store分发。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `HTTP` · 研究主轴：**桌面网络调试、授权及版本迁移**
- **专属 AEO 问答**：
  - **Surge Mac应该去哪里下载？** 从开发者官网的发布与下载入口核对适用版本；不要把iOS应用商店版本与Mac独立安装程序混为一谈。
  - **Surge Mac官方下载入口在哪里？** 本次核对的项目或产品页为 [https://nssurge.com/support/mac/release-notes/](https://nssurge.com/support/mac/release-notes/){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Surge Mac能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Surge Mac当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 22. sing-box for macOS (`sing-box-macos`)

- **支持平台**：macOS ｜ **官方项目/商店入口**：[https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：sing-box for macOS是面向macOS的网络配置与连接管理软件档案。本文重点研究Apple原生配置与独立安装包，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方Apple平台文档列出SFM，具体安装方式与CPU架构以官方文档和发布资产为准。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `HTTP` · 研究主轴：**Apple原生配置与独立安装包**
- **专属 AEO 问答**：
  - **SFM与sing-box命令行内核相同吗？** 不是同一交付形态。图形客户端提供平台管理功能，命令行核心侧重配置执行；版本及安装包须分别核对。
  - **sing-box for macOS官方下载入口在哪里？** 本次核对的项目或产品页为 [https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **sing-box for macOS能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for macOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 23. v2rayA (`v2raya`)

- **支持平台**：Linux、部分路由与网关（原资料）；项目亦列Windows、macOS ｜ **官方项目/商店入口**：[https://github.com/v2rayA/v2rayA](https://github.com/v2rayA/v2rayA){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：v2rayA是面向Linux、部分路由与网关（原资料）；项目亦列Windows、macOS的网络配置与连接管理软件档案。本文重点研究Web管理、Linux主机及透明代理，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为Web客户端，涉及Xray系核心及Linux、Windows、macOS；各平台透明代理能力需按文档确认。
- **核心与协议线索**：内核 `Xray` · 协议 `HTTP` · 研究主轴：**Web管理、Linux主机及透明代理**
- **专属 AEO 问答**：
  - **没有桌面环境的Linux设备能使用v2rayA吗？** 原资料将其列为适合无传统桌面的场景。需核对服务运行环境、权限、管理界面访问范围与网络配置。
  - **v2rayA官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/v2rayA/v2rayA](https://github.com/v2rayA/v2rayA){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **v2rayA能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayA当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 24. sing-box for Desktop (`sing-box-desktop`)

- **支持平台**：Linux（原资料）；官方目录另列Windows ｜ **官方项目/商店入口**：[https://sing-box.sagernet.org/clients/](https://sing-box.sagernet.org/clients/){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：sing-box for Desktop是面向Linux（原资料）；官方目录另列Windows的网络配置与连接管理软件档案。本文重点研究官方桌面客户端与核心程序区分，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次官方图形客户端目录已明确列出Windows及Linux的Desktop入口。
- **核心与协议线索**：内核 `独立/见官方` · 协议 `HTTP` · 研究主轴：**官方桌面客户端与核心程序区分**
- **专属 AEO 问答**：
  - **sing-box Desktop和命令行版本需要分别写教程吗？** 可以合并在一个软件实体下分章节，明确图形版及核心程序的安装、配置方式差异，不应混用安装命令。
  - **sing-box for Desktop官方下载入口在哪里？** 本次核对的项目或产品页为 [https://sing-box.sagernet.org/clients/](https://sing-box.sagernet.org/clients/){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **sing-box for Desktop能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for Desktop当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 25. OpenClash (`openclash`)

- **支持平台**：OpenWrt ｜ **官方项目/商店入口**：[https://github.com/vernesong/OpenClash](https://github.com/vernesong/OpenClash){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：OpenClash是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究路由器规则代理与依赖核查，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为OpenWrt的Clash客户端；原资料记录Mihomo/Clash规则代理及透明代理。
- **核心与协议线索**：内核 `Mihomo, Clash` · 协议 `HTTP` · 研究主轴：**路由器规则代理与依赖核查**
- **专属 AEO 问答**：
  - **为什么路由器能安装插件却可能无法正常联网？** 插件、核心、CPU架构、固件、防火墙和DNS配置分别影响运行；应依据日志定位，不宜盲目替换网络规则。
  - **OpenClash官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/vernesong/OpenClash](https://github.com/vernesong/OpenClash){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **OpenClash能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及OpenClash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 26. PassWall2 (`passwall2`)

- **支持平台**：OpenWrt ｜ **官方项目/商店入口**：[https://github.com/Openwrt-Passwall/openwrt-passwall2](https://github.com/Openwrt-Passwall/openwrt-passwall2){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：PassWall2是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究LuCI、多核心及访问控制，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为OpenWrt LuCI代理应用；原资料记录Xray、sing-box及访问控制。
- **核心与协议线索**：内核 `Xray, sing-box` · 协议 `HTTP` · 研究主轴：**LuCI、多核心及访问控制**
- **专属 AEO 问答**：
  - **PassWall2与PassWall是同一个安装包吗？** 不应混同。确认项目名、插件包名、固件及依赖，分别阅读文档并保留恢复方案。
  - **PassWall2官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/Openwrt-Passwall/openwrt-passwall2](https://github.com/Openwrt-Passwall/openwrt-passwall2){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **PassWall2能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及PassWall2当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 27. Nikki (`nikki`)

- **支持平台**：OpenWrt ｜ **官方项目/商店入口**：[https://github.com/nikkinikki-org/OpenWrt-nikki](https://github.com/nikkinikki-org/OpenWrt-nikki){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：Nikki是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究Mihomo透明代理与固件前置条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次项目README列出OpenWrt不低于24.10、Linux内核不低于5.13及firewall4。
- **核心与协议线索**：内核 `Mihomo` · 协议 `HTTP` · 研究主轴：**Mihomo透明代理与固件前置条件**
- **专属 AEO 问答**：
  - **OpenWrt 23.05可以直接使用当前Nikki吗？** 当前所查README要求OpenWrt 24.10及以上，不能按当前版本直接承诺兼容23.05；历史版本单独核实。
  - **Nikki官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/nikkinikki-org/OpenWrt-nikki](https://github.com/nikkinikki-org/OpenWrt-nikki){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **Nikki能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Nikki当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 28. HomeProxy (`homeproxy`)

- **支持平台**：OpenWrt/ImmortalWrt环境（具体固件需核实） ｜ **官方项目/商店入口**：[https://github.com/immortalwrt/homeproxy](https://github.com/immortalwrt/homeproxy){target="_blank" rel="noopener noreferrer"}
- **核验与维护状态**：`2026-12-09` · 2026-12-09；入口已查阅，具体安装包与授权条件待发布前核验。（状态：`active_source_checked`）
- **核心特性与定位**：HomeProxy是面向OpenWrt/ImmortalWrt环境（具体固件需核实）的网络配置与连接管理软件档案。本文重点研究sing-box路由代理、固件与架构，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明定位ImmortalWrt，明确ARM64/AMD64；不能将其描述为适配全部OpenWrt设备。
- **核心与协议线索**：内核 `sing-box` · 协议 `VLESS, VMess, Shadowsocks, SSR, Trojan, Hysteria, SOCKS, HTTP` · 研究主轴：**sing-box路由代理、固件与架构**
- **专属 AEO 问答**：
  - **所有OpenWrt路由器都支持HomeProxy吗？** 不能保证。应检查固件分支、CPU架构、依赖包及项目支持范围，先备份再进行合法网络管理。
  - **HomeProxy官方下载入口在哪里？** 本次核对的项目或产品页为 [https://github.com/immortalwrt/homeproxy](https://github.com/immortalwrt/homeproxy){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
  - **HomeProxy能使用所有机场套餐吗？** 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及HomeProxy当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

## 四、客户端选型与安全常见问题 (FAQ) {#faq}

**Q1：代理客户端收费和机场套餐收费是一回事吗？**  
不是。第三方通用客户端是本地配置与连接软件（例如 Shadowrocket、Stash、Quantumult X、Surge 在美区 App Store 属独立付费应用），软件授权不含任何服务器节点；机场服务是您另行向网络服务商购买的订阅流量。

**Q2：为什么老牌 Clash for Windows 已经不推荐新手再去搜索下载？**  
原 Clash for Windows 早已停止维护并删库，不仅无法支持新版 VLESS/Hysteria 2 等协议，网上流传的第三方修改版安装包更存在极高的木马投毒风险。桌面端请优先使用持续维护的 Clash Verge Rev、FlClash 或 v2rayN。

**Q3：FlClash 的官方 GitHub 仓库地址为什么有两个写法？**  
2026-12-09 核验记录确认：原仓库地址 github.com/chen08209/FlClash 访问后已跳转至新地址 github.com/concord-net/FlClash，档案同时保留旧地址以方便识别历史教程。

**Q4：Android 端安装 NekoBox 有什么官方风险警告？**  
NekoBox for Android 官方项目页面明确提示维护资源有限，并特别警告用户切勿下载和使用 Google Play 商店中已被第三方控制的同名 NekoBox 应用。

**Q5：macOS 与 OpenWrt 选择安装包前必须确认哪些硬件参数？**  
macOS 必须确认芯片是 Apple Silicon (arm64) 还是 Intel (x86_64) 或 Universal 通用包；OpenWrt 软路由必须确认固件大版本（如 Nikki 要求 OpenWrt 24.10+）、CPU 架构、包管理器 (opkg/apk) 与 firewall4 防火墙依赖。
