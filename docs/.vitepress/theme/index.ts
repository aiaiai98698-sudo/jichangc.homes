import { defineAsyncComponent } from 'vue'
import type { Theme } from 'vitepress'
import Layout from './Layout.vue'
import './styles/tokens.css'
import './styles/archive.css'

export default {
  Layout,
  enhanceApp({ app }) {
    app.component('PlanCatalogTable', defineAsyncComponent(() => import('./components/PlanCatalogTable.vue')))
    app.component('BrandDirectory', defineAsyncComponent(() => import('./components/BrandDirectory.vue')))
    app.component('FactTraceWorkbench', defineAsyncComponent(() => import('./components/FactTraceWorkbench.vue')))
    app.component('TimelineDiffWorkbench', defineAsyncComponent(() => import('./components/TimelineDiffWorkbench.vue')))
    app.component('CompatibilityChecker', defineAsyncComponent(() => import('./components/CompatibilityChecker.vue')))
    app.component('CompareWorkbench', defineAsyncComponent(() => import('./components/CompareWorkbench.vue')))
    app.component('BudgetCalculators', defineAsyncComponent(() => import('./components/BudgetCalculators.vue')))
    app.component('ShortDramaCostCalculator', defineAsyncComponent(() => import('./components/ShortDramaCostCalculator.vue')))
    app.component('ShortDramaPipeline', defineAsyncComponent(() => import('./components/ShortDramaPipeline.vue')))
    app.component('EntityCatalogTable', defineAsyncComponent(() => import('./components/EntityCatalogTable.vue')))
    app.component('BrandDossierPanel', defineAsyncComponent(() => import('./components/BrandDossierPanel.vue')))
    app.component('EvidenceGallery', defineAsyncComponent(() => import('./components/EvidenceGallery.vue')))
    app.component('NetworkCharts', defineAsyncComponent(() => import('./components/NetworkCharts.vue')))
    app.component('DiagnosticsTool', defineAsyncComponent(() => import('./components/DiagnosticsTool.vue')))
    app.component('SearchBar', defineAsyncComponent(() => import('./components/SearchBar.vue')))
  },
} satisfies Theme
