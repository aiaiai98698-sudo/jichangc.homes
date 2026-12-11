---
title: "代理客户端与协议兼容性矩阵（Mihomo/Xray/sing-box/订阅格式）｜查机场"
description: "全面解析28款代理客户端跨平台支持、Mihomo/Xray/sing-box三大内核与Clash YAML/sing-box JSON/URI订阅格式兼容边界。"
h1: "代理客户端、内核、协议与订阅格式兼容性矩阵"
breadcrumbTitle: "客户端兼容性"
schemaType: "TechArticle"
datePublished: "2026-12-11"
dateModified: "2026-12-11"
faqItems:
  - q: "Clash 内核、Mihomo 内核与 sing-box 内核之间有什么关系？"
    a: "原版 Clash 内核停止维护后，社区主流接力分支命名为 Mihomo（原 Clash.Meta），目前驱动 Clash Verge Rev、FlClash、Clash Nyanpasu、OpenClash 等主流软件；sing-box 则是另一套独立设计的多协议统一通用内核，支持 Shadowrocket 之外的新兴跨平台软件（如 Karing、Hiddify、SFA/SFI、HomeProxy）。"
  - q: "订阅格式中的 Clash YAML 和 Base64 节点列表有什么区别？"
    a: "Clash YAML 不仅包含所有服务器节点，还内置策略组（自动测速、故障转移）和分流规则；Base64 节点列表（常见于 v2rayN/v2rayNG/小火箭）只打包节点链接本身，分流规则由客户端本地另外配置。"
  - q: "为什么有的机场需要用“订阅转换”，这样做安全吗？"
    a: "部分只下发单一格式订阅的机场需要转换为目标客户端格式。但强烈建议只在本地客户端内置转换或自己完全可控的本地程序处理，切勿把含有您账号 Token 的私人订阅 URL 粘贴到不明在线转换网站，以免泄露流量或账户凭据。"
  - q: "iOS 上的 Shadowrocket（小火箭）支持哪些协议？需要另花钱买机场吗？"
    a: "Shadowrocket 档案记录支持 VMess、VLESS、Trojan、Shadowsocks、Hysteria 2 等主流协议，并可导入订阅。但它是美国区等 App Store 的独立付费应用，不含任何节点服务，用户必须另行准备合规订阅。"
---

# 代理客户端、内核、协议与订阅格式兼容性矩阵

> **Answer-First 核心结论：** 一台设备能否稳定连上机场，取决于 **机场订阅格式 × 节点加密协议 × 客户端网络内核 × 操作系统平台** 四层协同。本专题完整展开 28 款代理客户端的跨平台支持矩阵、三大内核（Mihomo / Xray / sing-box）的协议边界、以及订阅格式选型规范，帮助技术进阶用户与新手彻底排查“导入失败”与“协议不认”问题。

## 一、四层架构独立建模与常见认知误区 {#four-layers}

| 技术层级 | 核心实体举例 | 常见误区 | 查机场核查边界 |
|---|---|---|---|
| **1. 图形客户端 (GUI)** | Clash Verge Rev, v2rayN, FlClash, Shadowrocket, Karing | 以为下载了客户端就有免费节点；或混用已停更旧端 | 软件授权与机场订阅完全独立；苹果付费软件不含节点 |
| **2. 底层网络内核 (Core)** | Mihomo (Clash.Meta), Xray-core, sing-box | 认为所有叫 Clash 的软件都能支持 VLESS Reality | 必须核对 GUI 内置或可切换的 Core 版本 |
| **3. 代理传输协议** | Shadowsocks, Trojan, VMess, VLESS, Hysteria 2 | 认为支持 VLESS 就一定兼容任意 VLESS 机场 | 还受传输层（WS/gRPC/TLS/Reality）与订阅格式限制 |
| **4. 服务商订阅策略** | Clash YAML, sing-box JSON, Base64 URI, 专属登录 | 买完才发现只支持专属客户端，不能放进软路由 | 购买前先在 [C-Check](/check/) 核实品牌和套餐权限 |

## 二、28 款代理客户端平台、内核与协议兼容全表 {#client-matrix}

| 客户端 | 支持平台 | 收录核心 / 架构 | 资料提及协议范围 | 专项研究重点 | 维护状态 |
|---|---|---|---|---|---|
| [Clash Verge Rev](/clients/#clash-verge-rev) | Windows, macOS, Linux | Mihomo, Clash | HTTP | Mihomo、Clash YAML、系统代理与TUN | `active_source_checked` |
| [v2rayN](/clients/#v2rayn) | Windows, macOS, Linux | Xray, sing-box | HTTP | 多核心、节点管理与配置格式 | `active_source_checked` |
| [FlClash](/clients/#flclash) | Windows, Android, macOS, Linux | ClashMeta, Clash | HTTP | 跨平台规则管理与Clash配置 | `active_source_checked` |
| [Clash Nyanpasu](/clients/#clash-nyanpasu) | Windows, macOS, Linux | 独立/待核 | HTTP | 桌面配置增强、内核与迁移 | `active_source_checked` |
| [Hiddify](/clients/#hiddify) | Windows, Android, iOS/iPadOS, macOS, Linux | Xray, sing-box | HTTP | 跨平台多协议及配置导入 | `active_source_checked` |
| [Karing](/clients/#karing) | Windows, Android, iOS/iPadOS, macOS, Linux | Clash, sing-box | HTTP | 多订阅、路由规则与sing-box生态 | `active_source_checked` |
| [Clash Mi](/clients/#clash-mi) | Windows, Android, iOS/iPadOS, macOS, Linux | Mihomo | HTTP | 跨平台Mihomo与YAML配置 | `active_source_checked` |
| [Clash Party](/clients/#clash-party) | Windows（原资料）；macOS, Linux安装包需按发行版核对 | Clash | HTTP | 项目更名、配置迁移及覆写 | `active_source_checked` |
| [v2rayNG](/clients/#v2rayng) | Android | Xray | HTTP | Android节点管理、Xray与v2fly | `active_source_checked` |
| [Clash Meta for Android](/clients/#clash-meta-for-android) | Android | Clash | HTTP | Android规则配置、VPN权限及订阅 | `active_source_checked` |
| [NekoBox for Android](/clients/#nekobox-android) | Android | 独立/待核 | HTTP | 历史客户端、维护归档及迁移 | `archived_note` |
| [sing-box for Android](/clients/#sing-box-android) | Android | sing-box | HTTP | 官方图形客户端与原生配置 | `active_source_checked` |
| [Shadowrocket](/clients/#shadowrocket) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | 独立/待核 | HTTP | Apple设备规则代理、订阅及购买条件 | `active_source_checked` |
| [Stash](/clients/#stash) | iOS/iPadOS（原资料）；Apple TV等以商店为准 | Clash | HTTP | Clash风格规则、策略组与覆写 | `active_source_checked` |
| [Quantumult X](/clients/#quantumult-x) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | 独立/待核 | HTTP | 规则、请求重写、脚本与DNS | `active_source_checked` |
| [Surge 5](/clients/#surge-ios) | iOS/iPadOS | 独立/待核 | HTTP | 移动端网络诊断、规则与授权 | `active_source_checked` |
| [sing-box for iOS](/clients/#sing-box-ios) | iOS/iPadOS | 独立/待核 | HTTP | Apple官方客户端、配置及分发状态 | `active_source_checked` |
| [Streisand](/clients/#streisand) | iOS/iPadOS | 独立/待核 | VLESS, VMess, Trojan, Hysteria 2, Hysteria, HTTP | 多协议节点及Apple端版本条件 | `active_source_checked` |
| [Potatso](/clients/#potatso) | iOS/iPadOS（原资料） | Mihomo, Clash | Shadowsocks, SOCKS, HTTP | 协议兼容、产品变化及软件付费 | `active_source_checked` |
| [OneClick](/clients/#oneclick) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | 独立/待核 | VMess, Shadowsocks, Trojan, SOCKS, HTTP | 轻量客户端与软件身份辨别 | `active_source_checked` |
| [Surge Mac](/clients/#surge-mac) | macOS | 独立/待核 | HTTP | 桌面网络调试、授权及版本迁移 | `active_source_checked` |
| [sing-box for macOS](/clients/#sing-box-macos) | macOS | 独立/待核 | HTTP | Apple原生配置与独立安装包 | `active_source_checked` |
| [v2rayA](/clients/#v2raya) | Linux, 部分路由与网关（原资料）；项目亦列Windows, macOS | Xray | HTTP | Web管理、Linux主机及透明代理 | `active_source_checked` |
| [sing-box for Desktop](/clients/#sing-box-desktop) | Linux（原资料）；官方目录另列Windows | 独立/待核 | HTTP | 官方桌面客户端与核心程序区分 | `active_source_checked` |
| [OpenClash](/clients/#openclash) | OpenWrt | Mihomo, Clash | HTTP | 路由器规则代理与依赖核查 | `active_source_checked` |
| [PassWall2](/clients/#passwall2) | OpenWrt | Xray, sing-box | HTTP | LuCI、多核心及访问控制 | `active_source_checked` |
| [Nikki](/clients/#nikki) | OpenWrt | Mihomo | HTTP | Mihomo透明代理与固件前置条件 | `active_source_checked` |
| [HomeProxy](/clients/#homeproxy) | OpenWrt/ImmortalWrt环境（具体固件需核实） | sing-box | VLESS, VMess, Shadowsocks, SSR, Trojan, Hysteria, SOCKS, HTTP | sing-box路由代理、固件与架构 | `active_source_checked` |

## 三、三大主流网络内核与格式生态对照 {#core-comparison}

### 3.1 Mihomo (Clash.Meta) 生态
- **代表客户端**：`Clash Verge Rev`、`FlClash`、`Clash Nyanpasu`、`Clash Mi`、`Clash Party`、`Clash Meta for Android`、`OpenClash`、`Nikki`。
- **配置文件标准**：`Clash YAML`，天然携带 `proxies`、`proxy-groups`（`url-test` / `fallback` / `select`）与 `rules`（`GEOIP`、`GEOSITE`、`DOMAIN-SUFFIX`）。
- **兼容优势**：几乎所有明确写有“支持 Clash 订阅”的机场均优先下发该格式，规则分流极其成熟。注意原 `FlClash` 仓库已跳转至 `concord-net/FlClash`，`Clash Party (原 Mihomo Party)` 须关注最新维护动态。

### 3.2 Xray-core 生态
- **代表客户端**：`v2rayN`（桌面多核心）、`v2rayNG`（Android）、`v2rayA`（Linux/网关 Web UI）、`PassWall2`。
- **配置文件标准**：Xray JSON 或标准节点分享 URI（`vless://`、`vmess://`、`trojan://`、`ss://`）组成的 Base64 订阅。
- **兼容优势**：对新兴 VLESS 传输参数支持最快、最原生；`v2rayN` 与 `v2rayNG` 也支持同时切换 Xray 或 sing-box 核心。

### 3.3 sing-box 生态
- **代表客户端**：官方系列 `sing-box for Android (SFA)` / `for iOS (SFI)` / `for macOS (SFM)` / `for Desktop`，以及第三方跨平台软件 `Hiddify`、`Karing`、`NekoBox for Android`、`HomeProxy`（OpenWrt）。
- **配置文件标准**：原生 `sing-box JSON`（`route` + `outbounds` + `inbounds` + `dns`），部分客户端（如 Hiddify / Karing）支持同时兼容导入 Clash YAML 与通用订阅链接。
- **安全警示**：`NekoBox for Android` 官方仓库已注明维护资源有限，并警告不要使用已被第三方控制的同名 Google Play 商店版本。

## 四、如何快速验证自己设备的兼容组合？ {#how-to-verify}
1. 访问 [C-Check 兼容性核查台](/check/) 选择您的目标机场、系统与客户端；
2. 查阅 [28 款代理客户端官方下载入口](/clients/) 核对发布仓库签名与架构（x64 vs ARM64）；
3. 遇到导入失败先去 [故障诊断中心](/diagnostics/) 按步骤排查格式与内核匹配情况。


## 四、三种主流订阅配置格式技术结构解剖 {#config-formats}

理解不同订阅文件的字段结构，有助于看懂“为什么下载下来打不开”：

1. **Clash YAML 配置结构（Mihomo / Stash）**：
   - 包含顶层 `mixed-port`、`allow-lan`、`mode: rule`、`dns:`（Fake-IP 或 Redir-Host）、`proxies:`（节点明细数组）、`proxy-groups:`（策略组测速或手动切换）与 `rules:`（分流规则集）。
   - 如果某机场仅提供普通节点链接（Base64），直接粘贴进 Clash Verge Rev 往往提示 `YAML parse error`，必须确认机场后台是否提供专门的 `Clash 订阅链接`。
2. **sing-box JSON 配置结构（SFA / SFI / SFM / Hiddify / Karing）**：
   - 采用严格 JSON Schema，分为 `log`、`dns`、`inbounds`、`outbounds`、`route` 五大对象。
   - 由于 sing-box 1.8/1.10+ 对旧版 DNS 与出站字段进行过语法升级，导入网络上搜到的老旧 JSON 模板常会触发 `deprecated` 或启动报错，务必核对客户端内核版本。
3. **Base64 节点 URI 列表（v2rayN / v2rayNG / Shadowrocket）**：
   - 解码后为逐行排列的 `ss://`、`trojan://`、`vmess://`、`vless://` 字符串。它不包含远程复杂的策略组规则，轻便且极少因分流语法升级报错，但对分流精细度要求高的用户须自己在客户端内加载规则文件。

## 五、客户端与格式兼容性精选问答（来自 84 条客户端 AEO 库） {#client-compat-qas}

- **开启系统代理是否就等于开启TUN？**  
不是。系统代理依赖应用遵循代理设置，TUN是另一类流量接管机制；具体权限、路由及行为取决于系统和客户端版本。（[客户端详情](/clients/#clash-verge-rev)）

- **Clash Verge Rev官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#clash-verge-rev)）

- **Clash Verge Rev能使用所有机场套餐吗？**  
不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Verge Rev当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。（[客户端详情](/clients/#clash-verge-rev)）

- **为什么同一节点换核心后可能无法连接？**  
核心实现、传输参数与版本能力可能不同；应核对节点协议、TLS及传输配置，不能认为所有核心完全兼容。（[客户端详情](/clients/#v2rayn)）

- **v2rayN官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/2dust/v2rayN](https://github.com/2dust/v2rayN){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#v2rayn)）

- **v2rayN能使用所有机场套餐吗？**  
不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayN当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。（[客户端详情](/clients/#v2rayn)）

- **旧版下载链接是否需要更新？**  
需要检查项目迁移后的发布页与安装包签名；旧仓库跳转不代表任意镜像或同名安装包都可信。（[客户端详情](/clients/#flclash)）

- **FlClash官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/concord-net/FlClash](https://github.com/concord-net/FlClash){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#flclash)）

- **FlClash能使用所有机场套餐吗？**  
不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及FlClash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。（[客户端详情](/clients/#flclash)）

- **能直接复用其他Clash客户端的全部设置吗？**  
不能保证。订阅内容、应用偏好、覆写脚本与内核设置是不同层次，迁移时须分别核对。（[客户端详情](/clients/#clash-nyanpasu)）

- **Clash Nyanpasu官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/LibNyanpasu/clash-nyanpasu](https://github.com/LibNyanpasu/clash-nyanpasu){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#clash-nyanpasu)）

- **Clash Nyanpasu能使用所有机场套餐吗？**  
不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Nyanpasu当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。（[客户端详情](/clients/#clash-nyanpasu)）

- **自动选择节点是否保证最快？**  
不保证。选择逻辑依赖测试目标、网络波动与配置；一次探测的结果不等于长期体验。（[客户端详情](/clients/#hiddify)）

- **Hiddify官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/hiddify/hiddify-app](https://github.com/hiddify/hiddify-app){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#hiddify)）

- **Hiddify能使用所有机场套餐吗？**  
不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Hiddify当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。（[客户端详情](/clients/#hiddify)）

- **支持Clash规则是否意味着所有Clash YAML都能直接使用？**  
不是。规则支持、配置解析与节点协议兼容性分别核对，不能以其中一项推断全部兼容。（[客户端详情](/clients/#karing)）

- **Karing官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/KaringX/karing](https://github.com/KaringX/karing){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#karing)）

- **Karing能使用所有机场套餐吗？**  
不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Karing当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。（[客户端详情](/clients/#karing)）

- **Clash Mi和Karing是同一个软件吗？**  
不是。它们是不同软件实体；应分别记录内核、配置能力、发行渠道与适用条件。（[客户端详情](/clients/#clash-mi)）

- **Clash Mi官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/KaringX/clashmi](https://github.com/KaringX/clashmi){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#clash-mi)）

- **Clash Mi能使用所有机场套餐吗？**  
不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Mi当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。（[客户端详情](/clients/#clash-mi)）

- **Mihomo Party是不是停更了？**  
不能仅凭旧名称判断。原项目已以Clash Party名称发布；旧教程须标注对应版本，升级前备份配置。（[客户端详情](/clients/#clash-party)）

- **Clash Party官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/mihomo-party-org/clash-party](https://github.com/mihomo-party-org/clash-party){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#clash-party)）

- **Clash Party能使用所有机场套餐吗？**  
不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Party当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。（[客户端详情](/clients/#clash-party)）

- **v2rayNG和v2rayN有什么区别？**  
前者面向Android，后者是桌面客户端，核心、界面及配置导入能力须按各自版本判断。（[客户端详情](/clients/#v2rayng)）

- **v2rayNG官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/2dust/v2rayNG](https://github.com/2dust/v2rayNG){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#v2rayng)）

- **v2rayNG能使用所有机场套餐吗？**  
不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayNG当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。（[客户端详情](/clients/#v2rayng)）

- **与旧Clash for Android是什么关系？**  
两者不能仅凭名称视为相同发行包。应核实项目仓库、包名、维护状态与配置能力，旧教程单独标注。（[客户端详情](/clients/#clash-meta-for-android)）

- **Clash Meta for Android官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/MetaCubeX/ClashMetaForAndroid](https://github.com/MetaCubeX/ClashMetaForAndroid){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#clash-meta-for-android)）

- **Clash Meta for Android能使用所有机场套餐吗？**  
不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Meta for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。（[客户端详情](/clients/#clash-meta-for-android)）

- **现在还适合把NekoBox列为首选吗？**  
不宜无条件推荐原归档项目。可保留历史资料与合法迁移指南，其他同名或分叉项目须单独验证。（[客户端详情](/clients/#nekobox-android)）

- **NekoBox for Android官方下载入口在哪里？**  
本次核对的项目或产品页为 [https://github.com/MatsuriDayo/NekoBoxForAndroid](https://github.com/MatsuriDayo/NekoBoxForAndroid){target="_blank" rel="noopener noreferrer"} 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。（[客户端详情](/clients/#nekobox-android)）

## 五、兼容性常见问题 (FAQ) {#faq}

**Q1：Clash 内核、Mihomo 内核与 sing-box 内核之间有什么关系？**  
原版 Clash 内核停止维护后，社区主流接力分支命名为 Mihomo（原 Clash.Meta），目前驱动 Clash Verge Rev、FlClash、Clash Nyanpasu、OpenClash 等主流软件；sing-box 则是另一套独立设计的多协议统一通用内核，支持 Shadowrocket 之外的新兴跨平台软件（如 Karing、Hiddify、SFA/SFI、HomeProxy）。

**Q2：订阅格式中的 Clash YAML 和 Base64 节点列表有什么区别？**  
Clash YAML 不仅包含所有服务器节点，还内置策略组（自动测速、故障转移）和分流规则；Base64 节点列表（常见于 v2rayN/v2rayNG/小火箭）只打包节点链接本身，分流规则由客户端本地另外配置。

**Q3：为什么有的机场需要用“订阅转换”，这样做安全吗？**  
部分只下发单一格式订阅的机场需要转换为目标客户端格式。但强烈建议只在本地客户端内置转换或自己完全可控的本地程序处理，切勿把含有您账号 Token 的私人订阅 URL 粘贴到不明在线转换网站，以免泄露流量或账户凭据。

**Q4：iOS 上的 Shadowrocket（小火箭）支持哪些协议？需要另花钱买机场吗？**  
Shadowrocket 档案记录支持 VMess、VLESS、Trojan、Shadowsocks、Hysteria 2 等主流协议，并可导入订阅。但它是美国区等 App Store 的独立付费应用，不含任何节点服务，用户必须另行准备合规订阅。
