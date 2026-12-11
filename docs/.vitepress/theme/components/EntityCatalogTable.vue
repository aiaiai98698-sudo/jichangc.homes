<script setup lang="ts">
import { ref, computed } from 'vue'
import clientsData from '@data/clients.json'
import aiToolsData from '@data/ai-tools.json'
import resourcesData from '@data/resources.json'
import shortDramaData from '@data/short-drama.json'

const props = defineProps<{
  kind: 'clients' | 'ai' | 'resources' | 'short-drama'
}>()

const query = ref('')
const catFilter = ref('all')

const dataset = computed(() => {
  if (props.kind === 'clients') return clientsData
  if (props.kind === 'ai') return aiToolsData
  if (props.kind === 'resources') return resourcesData
  return shortDramaData
})

const categories = computed(() => {
  const set = new Set<string>()
  dataset.value.forEach((item: any) => {
    if (props.kind === 'clients') {
      item.platforms.forEach((p: string) => set.add(p))
    } else if (item.category) {
      set.add(item.category)
    }
  })
  return ['all', ...Array.from(set)]
})

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase()
  return dataset.value.filter((item: any) => {
    if (catFilter.value !== 'all') {
      if (props.kind === 'clients') {
        if (!item.platforms.includes(catFilter.value)) return false
      } else if (item.category !== catFilter.value) {
        return false
      }
    }
    if (q) {
      const text = JSON.stringify(item).toLowerCase()
      if (!text.includes(q)) return false
    }
    return true
  })
})
</script>

<template>
  <div class="ci-workbench">
    <div class="ci-grid-2" style="margin-bottom:12px;">
      <input v-model="query" type="search" class="ci-input" placeholder="输入名称、分类、内核、协议或限制条件筛选…" aria-label="筛选实体目录" />
      <select v-model="catFilter" class="ci-input" aria-label="按分类或平台筛选">
        <option v-for="c in categories" :key="c" :value="c">
          {{ c === 'all' ? `全部分类 / 平台（共 ${dataset.length} 项）` : c }}
        </option>
      </select>
    </div>

    <div style="font-size:13px;color:var(--ci-text-muted);margin-bottom:10px;">
      匹配显示 <strong class="tnum">{{ filtered.length }}</strong> / {{ dataset.length }} 条静态档案（以下数据直接读取统一 JSON 底座，可在无 JS 情况下静态检索基础列表）。
    </div>

    <div class="ci-table-wrap">
      <table class="ci-table">
        <thead>
          <tr v-if="kind === 'clients'">
            <th>客户端</th>
            <th>支持平台</th>
            <th>内核 / 协议资料</th>
            <th>研究重点</th>
            <th>官方入口</th>
          </tr>
          <tr v-else-if="kind === 'ai'">
            <th>工具</th>
            <th>分类 / 提供方</th>
            <th>介绍与条件限制</th>
            <th>状态</th>
            <th>官方入口</th>
          </tr>
          <tr v-else-if="kind === 'resources'">
            <th>资源名称</th>
            <th>分类 / 提供方</th>
            <th>免费类型与限制</th>
            <th>来源状态</th>
            <th>官方入口</th>
          </tr>
          <tr v-else>
            <th>工具</th>
            <th>制作环节 / 类型</th>
            <th>短剧角色与跨库去重</th>
            <th>状态</th>
            <th>官方入口</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="item in filtered" :key="item.clientId || item.toolId || item.resourceId" :id="item.clientId || item.toolId || item.resourceId">
            <template v-if="kind === 'clients'">
              <td><strong>{{ item.name }}</strong><br /><span class="mono" style="font-size:11.5px;color:var(--ci-text-weak);">{{ item.clientId }}</span></td>
              <td style="font-size:13px;">{{ item.platforms.join(' / ') }}</td>
              <td style="font-size:12.5px;">{{ item.cores.join(', ') || '—' }} · {{ item.protocols.join(', ') || '—' }}</td>
              <td style="font-size:13px;">{{ item.researchFocus }}</td>
              <td><a :href="item.officialUrl" target="_blank" rel="noopener noreferrer">官方项目 ↗</a></td>
            </template>

            <template v-else-if="kind === 'ai'">
              <td><strong>{{ item.name }}</strong><br /><span class="mono" style="font-size:11.5px;color:var(--ci-text-weak);">{{ item.toolId }}</span></td>
              <td style="font-size:13px;">{{ item.category }}<br /><span style="color:var(--ci-text-weak);">{{ item.provider }}</span></td>
              <td style="font-size:13px;">{{ item.answerFirst }}<div v-if="item.limitations" style="color:var(--ci-text-weak);font-size:12px;margin-top:4px;">限制：{{ item.limitations }}</div></td>
              <td><span class="ci-badge" :class="item.status === 'historical' ? 'ci-badge-warn' : 'ci-badge-neutral'">{{ item.status }}</span></td>
              <td><a :href="item.officialUrl" target="_blank" rel="noopener noreferrer">官方入口 ↗</a></td>
            </template>

            <template v-else-if="kind === 'resources'">
              <td><strong>{{ item.name }}</strong><br /><span class="mono" style="font-size:11.5px;color:var(--ci-text-weak);">{{ item.resourceId }}</span></td>
              <td style="font-size:13px;">{{ item.category }}<br /><span style="color:var(--ci-text-weak);">{{ item.provider }}</span></td>
              <td style="font-size:13px;"><strong>{{ item.freeType }}</strong>：{{ item.answerFirst }}<div style="color:var(--ci-text-weak);font-size:12px;margin-top:4px;">限制：{{ item.limitations }}</div></td>
              <td><span class="ci-badge ci-badge-neutral">{{ item.sourceStatus }}</span></td>
              <td><a :href="item.officialUrl" target="_blank" rel="noopener noreferrer">官方入口 ↗</a></td>
            </template>

            <template v-else>
              <td><strong>{{ item.name }}</strong><br /><span class="mono" style="font-size:11.5px;color:var(--ci-text-weak);">{{ item.toolId }}</span></td>
              <td style="font-size:13px;">{{ item.category }}<br /><span style="color:var(--ci-text-weak);">{{ item.productType }}</span></td>
              <td style="font-size:13px;">
                {{ item.shortDramaRole }}
                <div v-if="item.existingEntityId" style="margin-top:4px;">
                  <a :href="`${item.existingCanonicalUrl || '/ai/'}#${item.existingEntityId}`" class="ci-badge ci-badge-code">复用主实体：{{ item.existingEntityId }}</a>
                </div>
                <div v-if="item.limitations" style="color:var(--ci-text-weak);font-size:12px;margin-top:4px;">限制：{{ item.limitations }}</div>
              </td>
              <td><span class="ci-badge ci-badge-neutral">{{ item.sourceStatus }}</span></td>
              <td><a :href="item.officialUrl" target="_blank" rel="noopener noreferrer">官方入口 ↗</a></td>
            </template>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.ci-input { width: 100%; padding: 9px 12px; border: 1px solid var(--ci-border-strong); border-radius: var(--ci-radius-sm); background: var(--ci-surface); color: var(--ci-text); font-size: 13.5px; }
</style>
