<script setup lang="ts">
import Icon from '@/components/Icon.vue'

defineProps<{
  label: string
  value: string
  icon: string
  accent?: 'ember' | 'miel' | 'menta'
}>()
</script>

<template>
  <div class="stat-card card">
    <div class="stat-icon" :class="`accent-${accent || 'ember'}`">
      <Icon :name="icon" :size="20" />
    </div>
    <div>
      <div class="stat-label">{{ label }}</div>
      <div class="stat-value">{{ value }}</div>
    </div>
  </div>
</template>

<style scoped>
.stat-card {
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 14px;
}
.stat-icon {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.accent-ember { background: var(--ember-soft); color: var(--ember-dark); }
.accent-miel { background: var(--miel-soft); color: #8A5A16; }
.accent-menta { background: var(--menta-soft); color: var(--menta); }

.stat-label { font-size: 0.78rem; color: var(--trigo); font-weight: 600; }
.stat-value {
  font-family: var(--font-display);
  font-size: 1.6rem;
  font-weight: 700;
  margin-top: 2px;
}
</style>
