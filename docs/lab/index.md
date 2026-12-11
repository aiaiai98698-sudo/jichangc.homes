---
title: "Dark Network Observatory 网络数据研究实验室｜查机场"
description: "采用 Dark Network Observatory 视觉与零基线比例尺展示全库事实覆盖统计、月付价格对比、光速云历史性能记录与12类图表治理规范。"
h1: "Dark Network Observatory：网络数据可视化研究实验室"
breadcrumbTitle: "数据实验室"
schemaType: "Dataset"
datePublished: "2026-12-11"
dateModified: "2026-12-11"
faqItems:
  - q: "Dark Network Observatory 实验室图表里的数据来自哪里？会用模拟数字吗？"
    a: "所有公开发布的图表全部直接绑定 data/*.json 结构化真实数据，严格标注来源属性、测试日期与适用限制。绝不使用随机跳动数字、模拟 7 天在线率曲线或未经测量的测试图。"
  - q: "《机场品牌图表样式 V2.0》列了 12 类图表，为什么实验室目前重点渲染 4 类代表图表？"
    a: "规范明确指出 12 类图表是“按证据与内容价值选择的可扩展资源池”，不是无证据强凑 12 张图的 KPI。对于未获取连续测速序列、未做实测的品牌，本站绝不凭空画虚假折线图。"
  - q: "DNO-09 光速云 2026-10-19 性能图为什么标注“非本站实测”？"
    a: "因为该组数据（香港 22ms/529Mbps 等）属于用户提供的非晚高峰历史文字记录，缺少原始截图与完整测试环境，只能作为 user_supplied 历史资料可视化，并在图框与表格同时注明局限。"
  - q: "所有图表在没有 JavaScript 或屏幕阅读器下也能读取吗？"
    a: "可以。核心图表旁均同步输出静态 HTML 数据表、清晰坐标单位、零基线比例尺说明及非颜色依赖的文字状态标识。"
---

# Dark Network Observatory：网络数据可视化研究实验室

> **Answer-First 核心结论：** **数据实验室（/lab/）** 严格执行《通用机场品牌视觉图表与网络数据可视化建设规范 V2.0》，采用深海军蓝专业网络观测视觉（`#101827` / `#172235` / `#1E2B40`），确保**每一份图表均有真实数据或明确原理标识支撑**，并附相邻静态 HTML 表格、零基线比例尺与 `查机场 ChaJichang · jichangc.homes` 整理制图水印。**专业观测视觉绝不用于暗示未经执行的实时监控或官方认证。**

## 一、DNO-12：全库 34 家品牌事实与证据覆盖统计（非质量评分） {#dno-coverage}

下表与图框统计了当前 34 家品牌档案中具备原始测速截图、归档于历史状态及存在冲突项的分布规模（分母为 34 家品牌 / 374 条事实字段）：

<NetworkCharts chart="evidence-coverage" />

### 静态 HTML 覆盖明细表（DNO-12 全 34 家分母拆解）

| 品牌档案 | 来源类别 (`dataStatus`) | 核验状态 | 套餐与原始表行数 | 原始截图证据数 | 原子事实数 |
|---|---|---|---:|---:|---:|
| [光速云](/brands/guangsuyun/) | `user_supplied` | `pending` | 7 档 (7 表行) | 6 份截图 | 11 条 |
| [暮光加速](/brands/twilight/) | `user_supplied` | `pending` | 9 档 (9 表行) | 0 份截图 | 11 条 |
| [飞猫云](/brands/flycat/) | `user_supplied` | `pending` | 7 档 (7 表行) | 1 份截图 | 11 条 |
| [微风网络](/brands/breezenet/) | `user_supplied` | `pending` | 6 档 (6 表行) | 0 份截图 | 11 条 |
| [大佬云](/brands/dalaoyun/) | `user_supplied` | `pending` | 1 档 (0 表行) | 0 份截图 | 11 条 |
| [星岛梦](/brands/xingdaomeng/) | `user_supplied` | `pending` | 9 档 (9 表行) | 1 份截图 | 11 条 |
| [极连云](/brands/jilianyun/) | `user_supplied` | `pending` | 1 档 (0 表行) | 1 份截图 | 11 条 |
| [速界](/brands/speedworld/) | `user_supplied` | `pending` | 1 档 (0 表行) | 1 份截图 | 11 条 |
| [隐形人](/brands/invisible/) | `user_supplied` | `pending` | 9 档 (9 表行) | 0 份截图 | 11 条 |
| [U1S1](/brands/u1s1/) | `user_supplied` | `pending` | 5 档 (5 表行) | 1 份截图 | 11 条 |
| [唯兔云](/brands/weitu/) | `user_supplied` | `pending` | 10 档 (10 表行) | 1 份截图 | 11 条 |
| [光年梯](/brands/guangnianti/) | `user_supplied` | `pending` | 1 档 (0 表行) | 1 份截图 | 11 条 |
| [快狸](/brands/kuaili/) | `user_supplied` | `pending` | 6 档 (6 表行) | 1 份截图 | 11 条 |
| [二猫云](/brands/ermaoyun/) | `user_supplied` | `pending` | 6 档 (6 表行) | 1 份截图 | 11 条 |
| [Roxi](/brands/roxi/) | `user_supplied` | `pending` | 6 档 (6 表行) | 0 份截图 | 11 条 |
| [小明 Cloud](/brands/xiaoming-cloud/) | `user_supplied` | `pending` | 5 档 (5 表行) | 0 份截图 | 11 条 |
| [无忧链接](/brands/worryfree/) | `user_supplied` | `pending` | 7 档 (7 表行) | 2 份截图 | 11 条 |
| [Firefly](/brands/firefly/) | `user_supplied` | `pending` | 26 档 (26 表行) | 0 份截图 | 11 条 |
| [宇宙云](/brands/yuzoucloud/) | `historical` | `historical` | 1 档 (0 表行) | 1 份截图 | 11 条 |
| [灵猫网络](/brands/civetnet/) | `user_supplied` | `pending` | 6 档 (6 表行) | 1 份截图 | 11 条 |
| [一翻云](/brands/yifanyun/) | `user_supplied` | `pending` | 8 档 (8 表行) | 1 份截图 | 11 条 |
| [SOGO云](/brands/sogoyun/) | `user_supplied` | `pending` | 9 档 (9 表行) | 1 份截图 | 11 条 |
| [可信云](/brands/kexinyun/) | `user_supplied` | `pending` | 1 档 (0 表行) | 1 份截图 | 11 条 |
| [闪跃](/brands/flashleap/) | `user_supplied` | `pending` | 5 档 (5 表行) | 0 份截图 | 11 条 |
| [全球云](/brands/globalcloud/) | `user_supplied` | `pending` | 9 档 (9 表行) | 1 份截图 | 11 条 |
| [闪电鼠](/brands/shandianshu/) | `user_supplied` | `pending` | 1 档 (0 表行) | 0 份截图 | 11 条 |
| [云界线](/brands/yunjiexian/) | `user_supplied` | `pending` | 1 档 (0 表行) | 0 份截图 | 11 条 |
| [榴莲云](/brands/liulianyun/) | `user_supplied` | `pending` | 1 档 (0 表行) | 0 份截图 | 11 条 |
| [神行加速](/brands/shenxing/) | `user_supplied` | `pending` | 1 档 (0 表行) | 0 份截图 | 11 条 |
| [环球梯](/brands/huanqiuti/) | `user_supplied` | `pending` | 1 档 (0 表行) | 0 份截图 | 11 条 |
| [梯子云](/brands/tiziyun/) | `user_supplied` | `pending` | 1 档 (0 表行) | 0 份截图 | 11 条 |
| [灵动云](/brands/lingdongcloud/) | `historical` | `historical` | 29 档 (29 表行) | 0 份截图 | 11 条 |
| [浪网](/brands/wavenet/) | `historical` | `historical` | 29 档 (29 表行) | 0 份截图 | 11 条 |
| [边缘节点](/brands/edgenova/) | `historical` | `historical` | 18 档 (18 表行) | 0 份截图 | 11 条 |

## 二、DNO-05：同周期月付入门价格与名义流量对照（零基线条形图） {#dno-pricing}

严格排除 4 家 2026-08-09 历史归档与仅有年付折算摘要的品牌，仅对比 12 家明确月付入门档的实付门槛与名义单 GB 成本：

<NetworkCharts chart="pricing-monthly" />

### 静态 HTML 数据表（DNO-05 非历史月付套餐完整名义单价清单）

| 品牌档案 | 套餐名 | 实付月费 | 月度名义流量 | 名义每 GB 成本 |
|---|---|---:|---|---:|
| [光速云](/brands/guangsuyun/) | 光速云·极速版 | ¥25.0 | 168GB | ¥0.149/GB |
| [光速云](/brands/guangsuyun/) | 光速云·流光版 | ¥34.0 | 268GB | ¥0.127/GB |
| [光速云](/brands/guangsuyun/) | 光速云·量子版 | ¥68.0 | 568GB | ¥0.12/GB |
| [光速云](/brands/guangsuyun/) | 光速云·无界版 | ¥138.0 | 900GB | ¥0.153/GB |
| [光速云](/brands/guangsuyun/) | 光速云·定制套餐 | ¥680.0 | 500GB | ¥1.36/GB |
| [暮光加速](/brands/twilight/) | 【暮光·基础版】 | ¥20.0 | 120GB | ¥0.167/GB |
| [暮光加速](/brands/twilight/) | 【暮光·标准版】 | ¥40.0 | 240GB | ¥0.167/GB |
| [暮光加速](/brands/twilight/) | 【暮光·旗舰版】 | ¥100.0 | 700GB | ¥0.143/GB |
| [暮光加速](/brands/twilight/) | 【暮光·至尊版】 | ¥180.0 | 1500GB | ¥0.12/GB |
| [暮光加速](/brands/twilight/) | 独享私人定制节点 | ¥600.0 | 500GB | ¥1.2/GB |
| [飞猫云](/brands/flycat/) | 飞猫·星耀版 | ¥25.0 | 150GB | ¥0.167/GB |
| [飞猫云](/brands/flycat/) | 飞猫·星环版 | ¥45.0 | 300GB | ¥0.15/GB |
| [飞猫云](/brands/flycat/) | 飞猫·银河版 | ¥85.0 | 600GB | ¥0.142/GB |
| [飞猫云](/brands/flycat/) | 飞猫·宇宙版 | ¥150.0 | 1000GB | ¥0.15/GB |
| [飞猫云](/brands/flycat/) | 飞猫·定制套餐 | ¥550.0 | 500GB | ¥1.1/GB |
| [微风网络](/brands/breezenet/) | 乘风 (Riding) | ¥27.0 | 200GB | ¥0.135/GB |
| [微风网络](/brands/breezenet/) | 破风 (Breaking) | ¥57.0 | 500GB | ¥0.114/GB |
| [微风网络](/brands/breezenet/) | 御风 (Mastery) | ¥127.0 | 1200GB | ¥0.106/GB |
| [星岛梦](/brands/xingdaomeng/) | 星岛梦·超量150G | ¥25.0 | 150GB | ¥0.167/GB |
| [星岛梦](/brands/xingdaomeng/) | 星岛梦·进阶300G | ¥50.0 | 300GB | ¥0.167/GB |
| [星岛梦](/brands/xingdaomeng/) | 星岛梦·闪光500G | ¥70.0 | 500GB | ¥0.14/GB |
| [星岛梦](/brands/xingdaomeng/) | 星岛梦·旗舰1T版 | ¥130.0 | 1000GB | ¥0.13/GB |
| [星岛梦](/brands/xingdaomeng/) | 星岛梦·定制套餐 | ¥680.0 | 500GB | ¥1.36/GB |
| [极连云](/brands/jilianyun/) | 极连云·基础资料档 | ¥18.0 | 100GB/月 | ¥0.18/GB |
| [速界](/brands/speedworld/) | 速界·基础资料档 | ¥25.0 | 150GB/月 | ¥0.167/GB |
| [隐形人](/brands/invisible/) | 隐形人 白银纪元 | ¥24.0 | 144GB | ¥0.167/GB |
| [隐形人](/brands/invisible/) | 隐形人 黄金序列 | ¥48.0 | 360GB | ¥0.133/GB |
| [隐形人](/brands/invisible/) | 隐形人 铂金至臻 | ¥105.0 | 750GB | ¥0.14/GB |
| [隐形人](/brands/invisible/) | 隐形人 钻石穹顶 | ¥185.0 | 1.6TB | ¥0.113/GB |
| [隐形人](/brands/invisible/) | 王者定制版 | ¥680.0 | 500GB | ¥1.36/GB |
| [U1S1](/brands/u1s1/) | u1s1·普通人真够了包 | ¥20.0 | 120GB | ¥0.167/GB |
| [U1S1](/brands/u1s1/) | u1s1·你以为用不到包 | ¥40.0 | 300GB | ¥0.133/GB |
| [U1S1](/brands/u1s1/) | u1s1·瘾大就拉满包 | ¥100.0 | 700GB | ¥0.143/GB |
| [U1S1](/brands/u1s1/) | u1s1·我全都要包 | ¥180.0 | 1500GB | ¥0.12/GB |
| [唯兔云](/brands/weitu/) | 唯兔云·节假日限时开启（14.9元） | ¥14.9 | 100GB | ¥0.149/GB |
| [唯兔云](/brands/weitu/) | 唯兔云·普通版 | ¥19.9 | 150GB | ¥0.133/GB |
| [唯兔云](/brands/weitu/) | 唯兔云·进阶版 | ¥29.9 | 200GB | ¥0.149/GB |
| [唯兔云](/brands/weitu/) | 唯兔云·专业版 | ¥59.9 | 500GB | ¥0.12/GB |
| [唯兔云](/brands/weitu/) | 唯兔云·至尊版 | ¥119.9 | 1000GB | ¥0.12/GB |
| [光年梯](/brands/guangnianti/) | 光年梯·基础资料档 | ¥18.0 | 110GB/月 | ¥0.164/GB |
| [快狸](/brands/kuaili/) | 月付50GB档 | ¥15.0 | 50GB | ¥0.3/GB |
| [快狸](/brands/kuaili/) | 月付100GB档 | ¥22.0 | 100GB | ¥0.22/GB |
| [快狸](/brands/kuaili/) | 月付250GB档 | ¥35.0 | 250GB | ¥0.14/GB |
| [快狸](/brands/kuaili/) | 月付500GB档 | ¥95.0 | 500GB | ¥0.19/GB |
| [快狸](/brands/kuaili/) | 月付1TB档 | ¥180.0 | 1.0TB | ¥0.176/GB |
| [二猫云](/brands/ermaoyun/) | 二猫云·白猫套餐 | ¥20.0 | 130GB | ¥0.154/GB |
| [二猫云](/brands/ermaoyun/) | 二猫云·橘猫畅玩版 | ¥40.0 | 230GB | ¥0.174/GB |
| [二猫云](/brands/ermaoyun/) | 二猫云·牛奶猫尊享版 | ¥80.0 | 430GB | ¥0.186/GB |
| [二猫云](/brands/ermaoyun/) | 二猫云·黑猫重度用户版 | ¥160.0 | 850GB | ¥0.188/GB |
| [Roxi](/brands/roxi/) | VIP 月付 | ¥18.75 | 300GB | ¥0.062/GB |
| [Roxi](/brands/roxi/) | SVIP 月付 | ¥37.5 | 800GB | ¥0.047/GB |
| [小明 Cloud](/brands/xiaoming-cloud/) | 月付-600G | ¥5.0 | 600GB | ¥0.008/GB |
| [小明 Cloud](/brands/xiaoming-cloud/) | 月付-1500G | ¥7.9 | 1500GB | ¥0.005/GB |
| [小明 Cloud](/brands/xiaoming-cloud/) | 月付-3000G | ¥16.0 | 3000GB | ¥0.005/GB |
| [无忧链接](/brands/worryfree/) | 舒心链接 | ¥19.0 | 100GB | ¥0.19/GB |
| [无忧链接](/brands/worryfree/) | 省心链接 | ¥33.0 | 200GB | ¥0.165/GB |
| [无忧链接](/brands/worryfree/) | 随心链接 | ¥77.0 | 500GB | ¥0.154/GB |
| [无忧链接](/brands/worryfree/) | 忘忧链接 | ¥117.0 | 1000GB | ¥0.117/GB |
| [Firefly](/brands/firefly/) | Firefly Lite | ¥25.0 | 150GB | ¥0.167/GB |
| [Firefly](/brands/firefly/) | Firefly Plus | ¥45.0 | 300GB | ¥0.15/GB |
| [Firefly](/brands/firefly/) | Firefly Blaze | ¥85.0 | 600GB | ¥0.142/GB |
| [Firefly](/brands/firefly/) | Firefly Nova | ¥150.0 | 1000GB | ¥0.15/GB |
| [灵猫网络](/brands/civetnet/) | 灵猫·月付Small | ¥25.0 | 150GB | ¥0.167/GB |
| [灵猫网络](/brands/civetnet/) | 灵猫·月付Big | ¥45.0 | 300GB | ¥0.15/GB |
| [一翻云](/brands/yifanyun/) | 轻享版 | ¥20.0 | 150GB | ¥0.133/GB |
| [一翻云](/brands/yifanyun/) | 舒享版 | ¥35.0 | 350GB | ¥0.1/GB |
| [一翻云](/brands/yifanyun/) | 尊享版 | ¥55.0 | 600GB | ¥0.092/GB |
| [一翻云](/brands/yifanyun/) | 极致版 | ¥95.0 | 1.2TB | ¥0.077/GB |
| [SOGO云](/brands/sogoyun/) | 基础版 | ¥25.0 | 150GB | ¥0.167/GB |
| [SOGO云](/brands/sogoyun/) | 优选版 | ¥45.0 | 350GB | ¥0.129/GB |
| [SOGO云](/brands/sogoyun/) | 强化版 | ¥80.0 | 550GB | ¥0.145/GB |
| [SOGO云](/brands/sogoyun/) | 顶配版 | ¥150.0 | 1.1TB | ¥0.133/GB |
| [可信云](/brands/kexinyun/) | 可信云·基础资料档 | ¥25.0 | 150GB/月 | ¥0.167/GB |
| [闪跃](/brands/flashleap/) | 闪动 (Flicker) | ¥24.0 | 150GB | ¥0.16/GB |
| [闪跃](/brands/flashleap/) | 飞跃 (Leap) | ¥44.0 | 300GB | ¥0.147/GB |
| [闪跃](/brands/flashleap/) | 瞬移 (Teleport) | ¥84.0 | 600GB | ¥0.14/GB |
| [闪跃](/brands/flashleap/) | 跃迁 (Warp) | ¥134.0 | 1000GB | ¥0.134/GB |
| [全球云](/brands/globalcloud/) | BGP 智能优化·入门方案 | ¥20.0 | 120GB | ¥0.167/GB |
| [全球云](/brands/globalcloud/) | BGP 智能优化·进阶方案 | ¥40.0 | 300GB | ¥0.133/GB |
| [全球云](/brands/globalcloud/) | BGP 智能优化·高端方案 | ¥100.0 | 700GB | ¥0.143/GB |
| [全球云](/brands/globalcloud/) | BGP 智能优化·商业方案 | ¥180.0 | 1500GB | ¥0.12/GB |
| [全球云](/brands/globalcloud/) | 独享私人专线节点 | ¥680.0 | 500GB | ¥1.36/GB |

## 三、DNO-09：光速云 2026-10-19 非晚高峰历史文字记录可视化 {#dno-gsy-perf}

本图仅是对用户提供的 2026-10-19 文字记录（香港/新加坡/日本/台湾/美国）的整理重绘，非查机场独立实测：

<NetworkCharts chart="guangsuyun-perf" />

### DNO-09 与 08-11 / 08-19 实测截图批次的对照解读边界

- **测试工具与单位不可混用**：2026-10-19 记录直接给出延迟 `ms` 与 `Mbps`（如香港 22ms、529Mbps，新加坡 46ms、387Mbps），但未注明并发线程数与本地接入运营商；而 08-11 截图单位为 `MB/s`（32 线程 5Gbps 后端）、08-19 截图单位为 `MB/s`（6 线程 2Gbps 三网与单线程 9Gbps VLESS）。
- **换算提示**：按十进制 `1 MB/s = 8 Mbps` 参考换算，`529 Mbps ≈ 66.1 MB/s`，与 08-11 截图中多数香港节点 `54–75 MB/s` 处于同一量级区间，但因日期、后端与测试环境不同，禁止将两组数据合成为平均值。
- **短板地域提示**：在 2026-10-19 文字记录中，美国节点仅记录 `143ms / 18Mbps`；而在 08-19 VLESS 截图中 `美国02` 跌至 `1.60KB/s`、三网 SS 截图中 `德国01` 仅 `4.32–43.08KB/s`。可见跨洋及边缘地区节点波动显著高于港新节点。

## 四、DNO-03：跨境代理网络连接通用技术原理示意（非物理拓扑） {#dno-path}

<NetworkCharts chart="network-path" />

## 五、12 类专业网络图表资源池适用边界指南（图表样式 V2.0 治理） {#12-chart-types}

为防止可视化滥用，查机场对资源池中的 12 类图表设立了严格的“有证据才绘制”准入门槛：

| 序号 | 图表类别 | 数据准入前提 | 本站当前落地状态 |
|---:|---|---|---|
| 01 | 网络性能测试报告 | 须具备带时间戳、工具与环境条件的实测截图或原始日志 | 已归档 23 份原始截图于 [证据中心](/evidence/)，按批次独立展示 |
| 02 | AI 与流媒体可用性矩阵 | 须记录具体应用、节点、检测方式与日期；区分网页可达与 APP 解锁 | 光速云 08-19 5图与无忧链接 07-18 2图保留原始矩阵截图 |
| 03 | 线路与拓扑研究 | 明确区分通用原理示意 vs 品牌宣传 vs 物理路径证据 | 已在上方与 [网络百科](/network/) 渲染通用原理示意（标明 `illustration`） |
| 04 | 品牌技术参数概览 | 须区分品牌总体资料与单套餐限制 | 已内置于全 34 家 [品牌档案](/archive/) 的 `BrandDossierPanel` |
| 05 | 套餐价格对比 | 仅同周期可比且须采用零基线比例尺 | 已在上方渲染 DNO-05 月付入门对比图 |
| 06 | 流量与消费成本分析 | 按实付总额与明确周期流量计算，缺失参数拒绝输出 | 已于 [预算与流量工具集](/tools/) 交互实现 |
| 07 | 客户端兼容性矩阵 | 依据平台/内核/订阅规则，未知不标不支持 | 已于 [C-Check](/check/) 与 [兼容性矩阵](/compatibility/) 落地 |
| 08 | 全球节点地区分布 | 须有明确地区清单；无坐标时不伪造连接轨迹 | 于各品牌规范页及光速云专章以地区清单严谨呈现 |
| 09 | 历史性能报告 | 单次文字记录只写单次报告，不画虚假 7/30 日趋势 | 已在上方渲染光速云 DNO-09（标明非本站实测） |
| 10 | 历史价格报告 | 至少 2 个真实可比时间点才画变动 | 已于 [C-Timeline](/timeline/) 展示真实 5 项修订与单点快照 |
| 11 | 服务权益对照 | 并列展示已知权益与未知条款 | 已于 [C-Compare](/compare/) 实现并列与仅显示差异 |
| 12 | 事实证据完整度报告 | 必须注明分母且严禁伪装为质量评分 | 已在上方渲染 DNO-12 统计图框 |

## 六、数据实验室常见问题 (FAQ) {#faq}

**Q1：Dark Network Observatory 实验室图表里的数据来自哪里？会用模拟数字吗？**  
所有公开发布的图表全部直接绑定 data/*.json 结构化真实数据，严格标注来源属性、测试日期与适用限制。绝不使用随机跳动数字、模拟 7 天在线率曲线或未经测量的测试图。

**Q2：《机场品牌图表样式 V2.0》列了 12 类图表，为什么实验室目前重点渲染 4 类代表图表？**  
规范明确指出 12 类图表是“按证据与内容价值选择的可扩展资源池”，不是无证据强凑 12 张图的 KPI。对于未获取连续测速序列、未做实测的品牌，本站绝不凭空画虚假折线图。

**Q3：DNO-09 光速云 2026-10-19 性能图为什么标注“非本站实测”？**  
因为该组数据（香港 22ms/529Mbps 等）属于用户提供的非晚高峰历史文字记录，缺少原始截图与完整测试环境，只能作为 user_supplied 历史资料可视化，并在图框与表格同时注明局限。

**Q4：所有图表在没有 JavaScript 或屏幕阅读器下也能读取吗？**  
可以。核心图表旁均同步输出静态 HTML 数据表、清晰坐标单位、零基线比例尺说明及非颜色依赖的文字状态标识。
