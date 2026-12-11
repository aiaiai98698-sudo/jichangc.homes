<script setup lang="ts">
import { ref, computed } from 'vue'
import evidenceData from '@data/evidence.json'

const batchFilter = ref('all')

const filtered = computed(() => {
  if (batchFilter.value === 'all') return evidenceData
  return evidenceData.filter(e => e.batchId === batchFilter.value)
})
</script>

<template>
  <div class="ci-workbench">
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px;">
      <button type="button" class="ci-btn" :class="batchFilter === 'all' ? 'ci-btn-primary' : 'ci-btn-outline'" @click="batchFilter = 'all'">
        全部原始证据（{{ evidenceData.length }} 份）
      </button>
      <button type="button" class="ci-btn" :class="batchFilter === 'speedtest-2026-08-11-cst' ? 'ci-btn-primary' : 'ci-btn-outline'" @click="batchFilter = 'speedtest-2026-08-11-cst'">
        2026-08-11 16家测速 PNG（16 份）
      </button>
      <button type="button" class="ci-btn" :class="batchFilter === 'guangsuyun-2026-08-19-pack' ? 'ci-btn-primary' : 'ci-btn-outline'" @click="batchFilter = 'guangsuyun-2026-08-19-pack'">
        2026-08-19 光速云三网/VLESS（5 份）
      </button>
      <button type="button" class="ci-btn" :class="batchFilter === 'worryfree-2026-07-18-extra' ? 'ci-btn-primary' : 'ci-btn-outline'" @click="batchFilter = 'worryfree-2026-07-18-extra'">
        2026-07-18 无忧链接补录（2 份）
      </button>
    </div>

    <div class="ci-grid-3">
      <figure v-for="ev in filtered" :key="ev.evidenceId" class="ci-card" style="margin:0;padding:14px;display:flex;flex-direction:column;min-width:0;">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:6px;margin-bottom:8px;">
          <a :href="`/brands/${ev.brandId}/`" style="font-weight:700;">{{ ev.brandName }}</a>
          <span class="ci-badge ci-badge-warn">{{ ev.reviewStatus }}</span>
        </div>
        <div style="font-size:12px;color:var(--ci-text-weak);margin-bottom:8px;">
          <span class="mono">{{ ev.displayDate }}</span> · {{ ev.protocolDisplayed }} · {{ ev.toolFamily }}
        </div>
        <a :href="ev.file" target="_blank" rel="noopener noreferrer">
          <img
            :src="ev.file"
            :alt="ev.alt"
            loading="lazy"
            width="400"
            height="500"
            style="width:100%;height:260px;object-fit:cover;object-position:top;border-radius:6px;border:1px solid var(--ci-border);"
          />
        </a>
        <figcaption style="margin-top:8px;font-size:12.5px;color:var(--ci-text-muted);line-height:1.5;">
          {{ ev.caption }}
          <div v-if="ev.reviewNote" style="color:var(--ci-status-warn-text);margin-top:4px;">{{ ev.reviewNote }}</div>
        </figcaption>
      </figure>
    </div>
  </div>
</template>
