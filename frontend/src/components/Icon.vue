<script setup lang="ts">
const props = defineProps<{ name: string; size?: number }>()

const icons: Record<string, string> = {
  dashboard: 'M4 13h6V4H4v9zm0 7h6v-5H4v5zm10 0h6V11h-6v9zm0-16v5h6V4h-6z',
  orders: 'M6 3h12v18l-2.5-1.6L13 21l-1-1.6L11 21l-2.5-1.6L6 21V3z M9 8h6M9 12h6M9 16h3',
  inventory: 'M3 8l9-5 9 5-9 5-9-5z M3 8v8l9 5 9-5V8 M12 13v8',
  customers: 'M16 11a4 4 0 1 0-4-4 M16 11a4 4 0 0 1 0 8 M8 12a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7z M2 21c0-3.3 2.7-6 6-6s6 2.7 6 6 M14 15.5c2.8.3 5 2.7 5 5.5',
  staff: 'M4 20c0-3.3 3.6-6 8-6s8 2.7 8 6 M12 12a5 5 0 1 0 0-10 5 5 0 0 0 0 10z',
  branches: 'M12 21s7-6.6 7-11.5A7 7 0 0 0 5 9.5C5 14.4 12 21 12 21z M12 12a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z',
  logout: 'M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4 M16 17l5-5-5-5 M21 12H9',
  plus: 'M12 5v14M5 12h14',
  search: 'M11 19a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM21 21l-4.35-4.35',
  trash: 'M3 6h18 M8 6V4a1 1 0 0 1 1-1h6a1 1 0 0 1 1 1v2 M19 6l-1 14a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1L5 6 M10 11v6 M14 11v6',
  edit: 'M12 20h9 M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z',
  close: 'M18 6 6 18M6 6l12 12',
  check: 'M20 6 9 17l-5-5',
  alert: 'M12 9v4 M12 17h.01 M10.3 3.9 1.8 18a1.5 1.5 0 0 0 1.3 2.2h17.8a1.5 1.5 0 0 0 1.3-2.2L13.7 3.9a1.5 1.5 0 0 0-2.6 0z',
  wheat: 'M12 22V2 M12 5c-2 0-3 1-3 2s1 2 3 2 M12 5c2 0 3 1 3 2s-1 2-3 2 M12 9c-2 0-3 1-3 2s1 2 3 2 M12 9c2 0 3 1 3 2s-1 2-3 2 M12 13c-2 0-3 1-3 2s1 2 3 2 M12 13c2 0 3 1 3 2s-1 2-3 2',
  cash: 'M3 7h18v10H3V7z M12 9.5a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z M6 7v10M18 7v10',
  chevronRight: 'm9 18 6-6-6-6',
  x: 'M18 6 6 18M6 6l12 12',
  clock: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M12 7v5l3 3',
  building: 'M4 21V4a1 1 0 0 1 1-1h6a1 1 0 0 1 1 1v17 M12 21V9a1 1 0 0 1 1-1h6a1 1 0 0 1 1 1v12 M8 7h0M8 11h0M8 15h0',
}
</script>

<template>
  <svg
    :width="props.size || 20"
    :height="props.size || 20"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="2"
    stroke-linecap="round"
    stroke-linejoin="round"
  >
    <path :d="icons[props.name] || ''" />
  </svg>
</template>
