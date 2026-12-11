<script setup lang="ts">
import { ref } from 'vue'

const activeStep = ref(0)

const STEPS = [
  { num: '01', name: '内容策划与立项', input: '原创梗概、受众与目标平台规范', output: '项目设定卡、集数与时长约束、预算上限', check: '确认改编权与题材合规边界，不承诺收益或爆款' },
  { num: '02', name: '剧本与分集设计', input: '世界设定、主要冲突与角色关系', output: '分场剧本（时间/地点/动作/对白）与每集钩子', check: '人工审校人物动机与逻辑连贯，避免抄袭台词' },
  { num: '03', name: '角色资产与一致性', input: '原创角色文字小传与获准授权参考素材', output: '固定角色ID、三视图定妆卡、服装与道具清单', check: '不使用未经许可的真人肖像；区分参考图与生成输出' },
  { num: '04', name: '场景资产与分镜表', input: '分场剧本与角色资产卡', output: '场景空间布局、景别/机位/运镜分镜表与粗剪预演', check: '先用静态图+临时对白验证节奏，再消耗积分生成视频' },
  { num: '05', name: 'AI 视频片段生成', input: '首帧/参考图、分镜提示词、支持的参数', output: '短镜头片段与完整生成日志（模型/版本/耗费）', check: '分批生成并记录失败镜头，不假设一次生成整集' },
  { num: '06', name: '配音、音乐与音效', input: '校对后对白台词、声线表、授权音效库', output: '独立人声/音乐/环境音轨（带版权来源记录）', check: '克隆声音必须取得本人明确授权；核查音乐同步商用权' },
  { num: '07', name: '剪辑、字幕与后期', input: '验收镜头片段、独立音轨、字幕文本', output: '成片工程文件、校对字幕、统一调色与混音', check: '人工核对人名、专有名词、断句与平台安全区' },
  { num: '08', name: '版权审核与发行准备', input: '素材权利台账、平台规则清单', output: '版权检查单与显式 AI 合成内容标识', check: '按目标平台现行规定保留 AI 标识与元数据' },
  { num: '09', name: '成本与返工复盘', input: '总生成次数、有效镜头数、实际费用与工时', output: '有效镜头率与单集真实成本账本', check: '基于真实废片原因优化下一集分镜，不虚构回报率' },
]
</script>

<template>
  <div class="ci-workbench">
    <div class="ci-step-tabs" role="tablist" aria-label="AI 短剧九步制作流程">
      <button
        v-for="(s, idx) in STEPS"
        :key="s.num"
        type="button"
        role="tab"
        :aria-selected="activeStep === idx"
        class="ci-step-btn"
        :class="{ active: activeStep === idx }"
        @click="activeStep = idx"
      >
        <span class="mono">{{ s.num }}</span> {{ s.name }}
      </button>
    </div>

    <div class="ci-card" style="margin-top:12px;">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px;">
        <h3 style="margin:0;color:var(--ci-primary);">第 {{ STEPS[activeStep].num }} 步：{{ STEPS[activeStep].name }}</h3>
        <span class="ci-badge ci-badge-neutral">方法论建议 · 非已执行案例</span>
      </div>
      <div class="ci-grid-3" style="margin-top:12px;">
        <div class="ci-step-col">
          <strong>阶段输入</strong>
          <p>{{ STEPS[activeStep].input }}</p>
        </div>
        <div class="ci-step-col">
          <strong>阶段输出资产</strong>
          <p>{{ STEPS[activeStep].output }}</p>
        </div>
        <div class="ci-step-col">
          <strong>人工审核与合规要点</strong>
          <p>{{ STEPS[activeStep].check }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.ci-step-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.ci-step-btn {
  padding: 6px 10px;
  border: 1px solid var(--ci-border);
  border-radius: var(--ci-radius-sm);
  background: var(--ci-surface);
  color: var(--ci-text-muted);
  font-size: 12.5px;
  cursor: pointer;
}
.ci-step-btn.active {
  background: var(--ci-primary);
  color: #FFFFFF;
  border-color: var(--ci-primary);
}
.ci-step-col {
  background: var(--ci-surface-subtle);
  padding: 12px;
  border-radius: var(--ci-radius-sm);
}
.ci-step-col strong {
  font-size: 12.5px;
  color: var(--ci-primary);
}
.ci-step-col p {
  margin: 6px 0 0;
  font-size: 13.5px;
}
</style>
