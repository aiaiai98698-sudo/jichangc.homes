export interface NavSubItem {
  title: string
  href: string
  desc: string
}

export interface NavGroup {
  title: string
  href: string
  items: NavSubItem[]
}

export const PRIMARY_NAV: NavGroup[] = [
  {
    title: '机场推荐',
    href: '/recommend/',
    items: [
      { title: '综合机场推荐', href: '/recommend/', desc: '15家商业推荐固定排序与透明披露' },
      { title: '机场排行榜与口径', href: '/recommend/ranking/', desc: '区分商业顺序、价格口径与客观数据' },
      { title: '光速云旗舰档案', href: '/brands/guangsuyun/', desc: '第一主推品牌七档套餐与四批次实测证据' },
      { title: '优惠与订阅入口', href: '/offers/', desc: '已核对优惠码与原始推广链接登记表' },
    ],
  },
  {
    title: '品牌档案',
    href: '/archive/',
    items: [
      { title: '全部34家品牌档案', href: '/archive/', desc: 'C-Archive 按拼音/条件/协议检索全库' },
      { title: '品牌评测聚合', href: '/reviews/', desc: 'S/A/B级品牌原创深度评测导航' },
      { title: '品牌事实溯源', href: '/facts/', desc: 'C-Trace 374条品牌事实与来源追溯' },
      { title: '资料版本时间轴', href: '/timeline/', desc: 'C-Timeline 资料快照与版本差异对比' },
    ],
  },
  {
    title: '价格查询',
    href: '/prices/',
    items: [
      { title: '全部套餐价格库', href: '/prices/', desc: '231条含价格原始记录与周期筛选' },
      { title: '年付机场专题', href: '/prices/yearly/', desc: '实付年费、折合月价与低预算年付核查' },
      { title: '一次性不限时套餐', href: '/prices/one-time/', desc: '一次性总流量口径与可用月数估算' },
      { title: '价格排行与历史价格', href: '/prices/ranking/', desc: '同周期名义单GB成本对照（排除历史库）' },
      { title: '历史价格记录', href: '/prices/history/', desc: '价格快照档案与历史变化边界说明' },
    ],
  },
  {
    title: '技术核查',
    href: '/check/',
    items: [
      { title: '客户端兼容核查台', href: '/check/', desc: 'C-Check 基于资料的平台与订阅规则核查' },
      { title: '客户端与协议兼容表', href: '/compatibility/', desc: 'Clash、Shadowrocket、VLESS 等兼容边界' },
      { title: '消费预算与流量工具', href: '/tools/', desc: '预算、流量消耗与名义单价计算工具集' },
      { title: '品牌横向比较台', href: '/compare/', desc: 'C-Compare 2–4家品牌事实并列对比' },
    ],
  },
  {
    title: '网络知识',
    href: '/knowledge/',
    items: [
      { title: '知识百科总览', href: '/knowledge/', desc: '系统学习代理客户端、协议、使用与排错' },
      { title: '28款代理客户端大全', href: '/clients/', desc: 'Windows / macOS / Android / iOS / Linux / OpenWrt' },
      { title: '网络技术与线路协议', href: '/network/', desc: 'IEPL、IPLC、BGP、VLESS、Trojan、TUN 模式' },
      { title: '使用教程与场景指南', href: '/guides/', desc: '订阅导入、分流规则、AI 与流媒体条件' },
      { title: '故障诊断与排错库', href: '/diagnostics/', desc: '节点超时、订阅失败与 DNS 异常排查' },
    ],
  },
  {
    title: 'AI与资源',
    href: '/ai/',
    items: [
      { title: '45款通用AI工具库', href: '/ai/', desc: '对话、编程、研究、绘图、视频与本地AI' },
      { title: 'AI短剧与AI漫剧专题', href: '/ai/short-drama/', desc: 'C-Creator 40款工具、9步流程与版权治理' },
      { title: 'AI短剧制作成本计算', href: '/ai/short-drama/cost/', desc: '集数、返工系数、单秒成本与多维度预算' },
      { title: '48项免费资源分享中心', href: '/resources/', desc: '免费测速、SEO、建站、设计素材与开源软件' },
    ],
  },
  {
    title: '数据研究',
    href: '/research/',
    items: [
      { title: '数据研究总览', href: '/research/', desc: 'C-Trace / C-Timeline / C-Compare / C-Intel' },
      { title: '23张原始测试证据中心', href: '/evidence/', desc: '2026-08-11 16家测速与光速云 08-19 截图' },
      { title: '网络数据研究实验室', href: '/lab/', desc: 'Dark Network Observatory 专业图表报告' },
      { title: '公开情报与风险研究', href: '/intel/', desc: 'C-Intel 跑路预警边界、假测速识别与避坑' },
    ],
  },
]

export const SEGMENT_LABELS: Record<string, string> = {
  recommend: '机场推荐',
  ranking: '排行与口径',
  archive: '品牌档案',
  brands: '品牌详情',
  prices: '价格查询',
  yearly: '年付套餐',
  'one-time': '一次性套餐',
  history: '历史价格',
  check: '技术核查',
  compatibility: '客户端兼容性',
  compare: '品牌比较',
  knowledge: '网络知识',
  clients: '代理客户端',
  network: '网络技术百科',
  'iepl-iplc': 'IEPL 与 IPLC',
  guides: '使用教程',
  scenarios: '应用场景',
  diagnostics: '故障诊断',
  ai: 'AI 工具库',
  'short-drama': 'AI 短剧与漫剧',
  cost: '成本预算工具',
  resources: '免费资源',
  research: '数据研究',
  facts: '事实溯源',
  evidence: '原始证据',
  timeline: '资料时间轴',
  lab: '数据实验室',
  intel: '风险情报',
  tools: '消费计算工具',
  budget: '预算计算器',
  traffic: '流量计算器',
  reviews: '品牌评测',
  offers: '优惠与入口',
  search: '全站搜索',
  about: '关于查机场',
  methodology: '研究方法',
  'editorial-policy': '编辑原则',
  disclosure: '商业披露',
  privacy: '隐私政策',
  terms: '服务条款',
  disclaimer: '免责声明',
  contact: '联系方式',
  corrections: '内容纠错',
  changelog: '更新记录',
  sitemap: '网站地图',
}
