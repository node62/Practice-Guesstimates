import re

# 1. Update App.vue spacing and remove heatmap-header
with open('src/App.vue', 'r') as f:
    app = f.read()

# Add margin-bottom 2rem to top-dashboard
app = app.replace('<div class="top-dashboard">', '<div class="top-dashboard" style="margin-bottom: 2rem;">')

# Remove heatmap header from App.vue
old_heatmap_section = """      <div class="dashboard-right">
        <div class="heatmap-header">--- Last 60 days ---</div>
        <HeatMap />
      </div>"""

new_heatmap_section = """      <div class="dashboard-right">
        <HeatMap />
      </div>"""

app = app.replace(old_heatmap_section, new_heatmap_section)

with open('src/App.vue', 'w') as f:
    f.write(app)

# 2. Update HeatMap.vue
heatmap_content = """<template>
  <div class="heatmap-wrapper">
    <div class="heatmap-header-container">
      <div class="heatmap-header">--- Last 60 days ---</div>
      <button class="icon-text-btn" @click="toggleView" title="Toggle Size" style="padding: 0.2rem; margin-left: 0.5rem; width: auto; background: transparent;">
        <svg v-if="isBigView" xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3v3a2 2 0 0 1-2 2H3m18 0h-3a2 2 0 0 1-2-2V3m0 18v-3a2 2 0 0 1 2-2h3M3 16h3a2 2 0 0 1 2 2v3"></path></svg>
        <svg v-else xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3H5a2 2 0 0 0-2 2v3m18 0V5a2 2 0 0 0-2-2h-3m0 18h3a2 2 0 0 0 2-2v-3M3 16v3a2 2 0 0 0 2 2h3"></path></svg>
      </button>
    </div>
    
    <div class="heatmap-container" @mouseleave="hideTooltip">
      <div class="heatmap-grid" :class="{ 'is-big': isBigView }">
        <div 
          v-for="(day, index) in heatmapData" 
          :key="day.date"
          class="heatmap-cell"
          :class="getColorClass(day.count)"
          @mousemove="showTooltip($event, day)"
        >
          <span v-if="day.count > 0 && isBigView" class="cell-text">{{ day.count }}</span>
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
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { getHeatmapData } from '../services/srs'

const heatmapData = ref([])

const tooltip = ref({ visible: false, x: 0, y: 0, dateStr: '', count: 0 })
const isBigView = ref(localStorage.getItem('sql-srs-heatmap-big') !== 'false')

const toggleView = () => {
  isBigView.value = !isBigView.value
  localStorage.setItem('sql-srs-heatmap-big', isBigView.value.toString())
}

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
.heatmap-wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.heatmap-header-container {
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 0.8rem;
}

.heatmap-header {
  font-size: 0.8rem;
  color: var(--text-muted);
  letter-spacing: 1px;
}

.heatmap-container {
  display: flex;
  align-items: center;
  position: relative;
}

.heatmap-grid {
  display: grid;
  grid-template-rows: repeat(5, 16px);
  grid-auto-flow: column;
  grid-auto-columns: 16px;
  gap: 6px;
}

.heatmap-grid.is-big {
  grid-template-rows: repeat(5, 26px);
  grid-auto-columns: 26px;
  gap: 8px;
}

.heatmap-cell {
  width: 16px;
  height: 16px;
  border-radius: 4px;
  background-color: #2b2b2b;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: transform 0.1s;
}

.heatmap-grid.is-big .heatmap-cell {
  width: 26px;
  height: 26px;
  border-radius: 6px;
}

.heatmap-cell:hover {
  transform: scale(1.1);
  border: 1px solid var(--border-color);
  z-index: 2;
}

.cell-text {
  font-size: 0.85rem;
  font-weight: 800;
  color: #fff;
  opacity: 0.95;
  user-select: none;
}

.heatmap-cell.level-0 .cell-text { display: none; }

/* LeetCode brand yellow/orange heatmap colors */
.heatmap-cell.level-0 { background-color: #1e222a; }
.heatmap-cell.level-1 { background-color: #5e4512; }
.heatmap-cell.level-2 { background-color: #966315; }
.heatmap-cell.level-3 { background-color: #d68518; }
.heatmap-cell.level-4 { background-color: #ffa116; }

/* Improve text contrast on lighter backgrounds */
.heatmap-cell.level-2 .cell-text,
.heatmap-cell.level-3 .cell-text,
.heatmap-cell.level-4 .cell-text {
  color: #111;
}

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
    f.write(heatmap_content)

print("HeatMap size toggle and spacing implemented.")
