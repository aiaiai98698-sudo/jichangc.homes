<script setup lang="ts">
import { ref } from 'vue'
import { useRoute } from 'vitepress'
import { PRIMARY_NAV } from '../nav'

const emit = defineEmits<{ (e: 'open-search'): void }>()
const route = useRoute()
const mobileOpen = ref(false)
const openGroup = ref<string | null>(null)
const suppressedGroup = ref<string | null>(null)

function isActive(href: string) {
  return route.path === href || (href !== '/' && route.path.startsWith(href))
}

function closeMenus(groupTitle?: string) {
  if (groupTitle) {
    suppressedGroup.value = groupTitle
  }
  openGroup.value = null
  mobileOpen.value = false
  if (typeof document !== 'undefined' && document.activeElement instanceof HTMLElement) {
    document.activeElement.blur()
  }
}

function clearSuppressed(groupTitle: string) {
  if (suppressedGroup.value === groupTitle) {
    suppressedGroup.value = null
  }
}
</script>

<template>
  <header class="ci-header">
    <div class="ci-container ci-header-inner">
      <a class="ci-brand-link" href="/" aria-label="查机场 ChaJichang 首页">
        <img src="/brand/logo.svg" alt="查机场 ChaJichang Logo" width="176" height="38" />
      </a>

      <nav class="ci-nav-desktop" aria-label="主导航">
        <div
          v-for="group in PRIMARY_NAV"
          :key="group.href"
          class="ci-nav-item"
          :class="{ 'is-open': openGroup === group.title, 'is-dismissed': suppressedGroup === group.title }"
          @mouseleave="clearSuppressed(group.title)"
        >
          <a
            :href="group.href"
            class="ci-nav-trigger"
            :aria-current="isActive(group.href) ? 'page' : undefined"
            @click="closeMenus(group.title)"
          >
            {{ group.title }}
            <span aria-hidden="true" style="font-size:10px;opacity:.6">▾</span>
          </a>
          <div class="ci-megamenu" role="menu">
            <a
              v-for="sub in group.items"
              :key="sub.href"
              :href="sub.href"
              class="ci-mega-link"
              role="menuitem"
              @click="closeMenus(group.title)"
            >
              <span class="ci-mega-title">{{ sub.title }}</span>
              <span class="ci-mega-desc">{{ sub.desc }}</span>
            </a>
          </div>
        </div>
      </nav>

      <div class="ci-header-actions">
        <button
          type="button"
          class="ci-search-btn"
          aria-label="打开全站中文搜索"
          @click="emit('open-search')"
        >
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
            <circle cx="11" cy="11" r="8" />
            <path d="m21 21-4.3-4.3" />
          </svg>
          <span class="ci-search-label">检索档案 / 价格</span>
        </button>

        <button
          type="button"
          class="ci-mobile-toggle"
          :aria-expanded="mobileOpen"
          aria-label="切换移动端导航菜单"
          @click="mobileOpen = !mobileOpen"
        >
          <svg v-if="!mobileOpen" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
            <line x1="3" y1="6" x2="21" y2="6" />
            <line x1="3" y1="12" x2="21" y2="12" />
            <line x1="3" y1="18" x2="21" y2="18" />
          </svg>
          <svg v-else width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
            <path d="M18 6 6 18M6 6l12 12" />
          </svg>
        </button>
      </div>
    </div>

    <div v-if="mobileOpen" class="ci-mobile-drawer" role="navigation" aria-label="移动端导航">
      <div v-for="group in PRIMARY_NAV" :key="group.href" class="ci-mobile-group">
        <a :href="group.href" class="ci-mobile-group-title" @click="mobileOpen = false">
          <span>{{ group.title }}</span>
          <span style="font-size:12px;font-weight:500;color:var(--ci-text-weak)">进入专题 →</span>
        </a>
        <div class="ci-mobile-sublinks">
          <a
            v-for="sub in group.items"
            :key="sub.href"
            :href="sub.href"
            @click="mobileOpen = false"
          >
            {{ sub.title }}
          </a>
        </div>
      </div>
    </div>
  </header>
</template>
