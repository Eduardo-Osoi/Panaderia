<script setup lang="ts">
import Icon from '@/components/Icon.vue'

defineProps<{ title?: string; width?: string }>()
const emit = defineEmits<{ close: [] }>()
</script>

<template>
  <teleport to="body">
    <div class="modal-overlay" @click.self="emit('close')">
      <div class="modal-box card" :style="{ maxWidth: width || '480px' }">
        <div class="modal-head">
          <h3>{{ title }}</h3>
          <button class="btn btn-ghost icon-btn" @click="emit('close')">
            <Icon name="close" :size="18" />
          </button>
        </div>
        <div class="modal-body">
          <slot />
        </div>
      </div>
    </div>
  </teleport>
</template>

<style scoped>
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(42, 24, 16, 0.45);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 100;
  padding: 20px;
  backdrop-filter: blur(2px);
}
.modal-box {
  width: 100%;
  max-height: 88vh;
  overflow-y: auto;
  padding: 24px;
}
.modal-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 18px;
}
.icon-btn { padding: 6px; }
</style>
