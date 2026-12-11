<script setup lang="ts">
import { ref } from 'vue'
import { copyToClipboard } from '../utils/copy'

const props = withDefaults(
  defineProps<{
    text: string
    prefix?: string
    label?: string
  }>(),
  {
    prefix: '',
    label: '复制',
  },
)

const copied = ref(false)
let timer: ReturnType<typeof setTimeout> | null = null

async function onCopy() {
  const ok = await copyToClipboard(props.text)
  if (!ok) return
  copied.value = true
  if (timer) clearTimeout(timer)
  timer = setTimeout(() => {
    copied.value = false
  }, 2000)
}
</script>

<template>
  <span class="ci-copy-chip">
    <code class="mono">{{ prefix ? `${prefix}${text}` : text }}</code>
    <button
      type="button"
      class="ci-copy-btn"
      :class="{ 'is-copied': copied }"
      :aria-label="`${label} ${text}`"
      @click.stop="onCopy"
    >
      {{ copied ? '已复制 ✓' : label }}
    </button>
  </span>
</template>
