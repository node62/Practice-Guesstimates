import re

# 1. Update style.css to revert justify-self: end
with open('src/style.css', 'r') as f:
    css = f.read()

old_bt_tag = ".row-right > .tag-bt, .row-right > .tag-bt-placeholder { grid-column: 3; grid-row: 2; justify-self: end; }"
new_bt_tag = ".row-right > .tag-bt, .row-right > .tag-bt-placeholder { grid-column: 3; grid-row: 2; width: 100%; box-sizing: border-box; }"

old_skip_btn = ".row-right > .btn-skip { grid-column: 4; grid-row: 2; justify-self: end; }"
new_skip_btn = ".row-right > .btn-skip { grid-column: 4; grid-row: 2; width: 100%; box-sizing: border-box; justify-content: center; }"

css = css.replace(old_bt_tag, new_bt_tag)
css = css.replace(old_skip_btn, new_skip_btn)

with open('src/style.css', 'w') as f:
    f.write(css)

# 2. Rewrite HeatMap.vue
heatmap_vue = """<template>
  <div class="heatmap-container" @mouseleave="hideTooltip">
    <div class="heatmap-grid">
      <div 
        v-for="(day, index) in heatmapData" 
        :key="day.date"
        class="heatmap-cell"
        :class="getColorClass(day.count)"
        @mousemove="showTooltip($event, day)"
      >
        <span v-if="day.count > 0" class="cell-text">{{ day.count }}</span>
      </div>
    </div>
    
    <div 
      v-if="tooltip.visible" 
      class="heatmap-tooltip" 
      :style="{ top: tooltip.y + 'px', left: tooltip.x + 'px' }"
    >
      <div class="tooltip-date">{{ tooltip.dateStr }}</div>
      <div class="tooltip-count">{{ tooltip.count }} questions</div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { getHeatmapData } from '../services/srs'

const heatmapData = ref([])

const tooltip = ref({ visible: false, x: 0, y: 0, dateStr: '', count: 0 })

const updateHeatmap = () => {
  heatmapData.value = getHeatmapData()
}

onMounted(() => {
  updateHeatmap()
  window.addEventListener('srs-updated', updateHeatmap)
})

onUnmounted(() => {
  window.removeEventListener('srs-updated', updateHeatmap)
})

const getColorClass = (count) => {
  if (count === 0) return 'level-0'
  if (count <= 2) return 'level-1'
  if (count <= 5) return 'level-2'
  if (count <= 10) return 'level-3'
  return 'level-4'
}

const showTooltip = (event, day) => {
  // Format date, e.g. "2026-06-15" to "15 Jun -"
  const d = new Date(day.date)
  const formatter = new Intl.DateTimeFormat('en-US', { day: 'numeric', month: 'short' })
  const formattedDate = formatter.format(d) + " -"
  
  tooltip.value = {
    visible: true,
    x: event.clientX,
    y: event.clientY - 40,
    dateStr: formattedDate,
    count: day.count
  }
}

const hideTooltip = () => {
  tooltip.value.visible = false
}
</script>

<style scoped>
.heatmap-container {
  display: flex;
  align-items: center;
  position: relative;
}

.heatmap-grid {
  display: grid;
  /* 5 rows high, making cells larger */
  grid-template-rows: repeat(5, 26px);
  grid-auto-flow: column;
  grid-auto-columns: 26px;
  gap: 8px;
}

.heatmap-cell {
  width: 26px;
  height: 26px;
  border-radius: 6px;
  background-color: #2b2b2b;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: transform 0.1s;
}

.heatmap-cell:hover {
  transform: scale(1.1);
  border: 1px solid var(--border-color);
}

.cell-text {
  font-size: 0.75rem;
  font-weight: 700;
  color: #fff;
  opacity: 0.9;
  user-select: none;
}

.heatmap-cell.level-0 .cell-text { display: none; }

/* LeetCode brand yellow/orange heatmap colors */
.heatmap-cell.level-0 { background-color: #1e222a; }
.heatmap-cell.level-1 { background-color: #5e4512; }
.heatmap-cell.level-2 { background-color: #966315; }
.heatmap-cell.level-3 { background-color: #d68518; }
.heatmap-cell.level-4 { background-color: #ffa116; }

.heatmap-tooltip {
  position: fixed;
  background-color: rgba(0, 0, 0, 0.85);
  color: #fff;
  padding: 0.5rem 0.8rem;
  border-radius: 6px;
  font-size: 0.85rem;
  pointer-events: none;
  z-index: 9999;
  transform: translateX(-50%) translateY(-100%);
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
  min-width: max-content;
  box-shadow: 0 4px 12px rgba(0,0,0,0.3);
  border: 1px solid var(--border-color);
}

.tooltip-date {
  color: var(--text-muted);
  font-weight: 600;
}

.tooltip-count {
  color: var(--text-main);
}
</style>
"""

with open('src/components/HeatMap.vue', 'w') as f:
    f.write(heatmap_vue)

print("Alignment reverted and HeatMap enhanced.")
