<template>
  <div class="heatmap-wrapper">
    <div class="heatmap-header-container">
      <button @click="toggleView" title="Toggle Size" style="background: transparent; border: none; cursor: pointer; padding: 0 0.5rem 0 0; color: var(--text-muted); display: flex; align-items: center;">
        <svg v-if="isBigView" xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
        <svg v-else xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>
      </button>
      <div class="heatmap-header">--- Last 60 days ---</div>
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
const isBigView = ref(localStorage.getItem('gs-srs-heatmap-big') !== 'false')

const toggleView = () => {
  isBigView.value = !isBigView.value
  localStorage.setItem('gs-srs-heatmap-big', isBigView.value.toString())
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
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  font-size: 0.85rem;
  font-weight: 600;
  color: #fff;
  opacity: 0.95;
  user-select: none;
}

.heatmap-cell.level-0 .cell-text { display: none; }

/* Guesstimates brand blue heatmap colors */
.heatmap-cell.level-0 { background-color: #1e222a; }
.heatmap-cell.level-1 { background-color: #1e3a8a; }
.heatmap-cell.level-2 { background-color: #2563eb; }
.heatmap-cell.level-3 { background-color: #3b82f6; }
.heatmap-cell.level-4 { background-color: #60a5fa; }

/* Improve text contrast on lighter backgrounds */
.heatmap-cell.level-1 .cell-text,
.heatmap-cell.level-2 .cell-text,
.heatmap-cell.level-3 .cell-text,
.heatmap-cell.level-4 .cell-text {
  color: #000;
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
