import sys
import re

with open('src/App.vue', 'r') as f:
    content = f.read()

# 1. UI changes
ui_search = '''            <div class="main-header" style="justify-content: space-between;">
              <div class="main-title">
                Practice 
                <input type="number" v-model="starredPracticeCount" min="1" max="50" class="practice-count-input"  /> 
                Starred
              </div>
              <button class="refresh-btn" :class="{ 'glow': starredNeedsRefresh }" @click="refreshQueue">
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>
                Refresh
              </button>
            </div>'''
ui_replace = ui_search + '''
            <div class="main-header" style="margin-top: 0.5rem; justify-content: flex-start;">
              <div style="display: flex; gap: 0.5rem; align-items: center;">
                <div class="segmented-control">
                  <button class="seg-btn" :class="{ active: activeStarredTabs.includes('handwritten') }" @click="toggleStarredPlatform('HW')">HW</button>
                  <button class="seg-btn" :class="{ active: activeStarredTabs.includes('180dc') }" @click="toggleStarredPlatform('180DC')">180DC</button>
                </div>
              </div>
            </div>'''
content = content.replace(ui_search, ui_replace)

# 2. activeBtTabs -> activeStarredTabs
content = content.replace("const savedBtTabs = localStorage.getItem('activeBtTabs')", "const savedStarredTabs = localStorage.getItem('activeStarredTabs')")
content = content.replace("const activeBtTabs = ref(savedBtTabs ? JSON.parse(savedBtTabs) : ['BT4'])", "const activeStarredTabs = ref(savedStarredTabs ? JSON.parse(savedStarredTabs) : ['handwritten', '180dc'])")
content = content.replace("watch(activeBtTabs, (newVal) => {", "watch(activeStarredTabs, (newVal) => {")
content = content.replace("localStorage.setItem('activeBtTabs', JSON.stringify(newVal))", "localStorage.setItem('activeStarredTabs', JSON.stringify(newVal))")

# 3. starredNeedsRefresh
btNeeds_search = '''const btNeedsRefresh = computed(() => {
  const a = appliedBtFilters.value;
  return String(a.count) !== String(btPracticeCount.value) ||
         !arraysEqual(a.diffs, btDiffs.value) ||
         !arraysEqual(a.tabs, activeBtTabs.value);
});'''
starredNeeds_replace = '''const starredNeedsRefresh = computed(() => {
  const a = appliedStarredFilters.value;
  if (!a) return true;
  return String(a.count) !== String(starredPracticeCount.value) ||
         !arraysEqual(a.tabs || [], activeStarredTabs.value);
});'''
content = content.replace(btNeeds_search, starredNeeds_replace)

# 4. toggleStarredPlatform
toggle_bt_search = '''const toggleBtPlatform = (tab) => {
  const index = activeBtTabs.value.indexOf(tab);
  if (index > -1) {
    if (activeBtTabs.value.length > 1) activeBtTabs.value.splice(index, 1);
  } else {
    activeBtTabs.value.push(tab);
  }
  localStorage.setItem('gs-srs-bt-tabs', JSON.stringify(activeBtTabs.value));
  
}'''
toggle_starred_replace = '''const toggleStarredPlatform = (abbr) => {
  const tab = platformMap[abbr];
  const index = activeStarredTabs.value.indexOf(tab);
  if (index > -1) {
    if (activeStarredTabs.value.length > 1) activeStarredTabs.value.splice(index, 1);
  } else {
    activeStarredTabs.value.push(tab);
  }
  localStorage.setItem('activeStarredTabs', JSON.stringify(activeStarredTabs.value));
}'''
content = content.replace(toggle_bt_search, toggle_starred_replace)

# 5. refreshQueue logic
refresh_search = '''  // 1. Refresh Starred Queue
  appliedStarredFilters.value = { count: starredPracticeCount.value };
  
  let starredPool = activeQuestions.value.filter(q => state[q.id]?.starred);'''
refresh_replace = '''  // 1. Refresh Starred Queue
  appliedStarredFilters.value = { count: starredPracticeCount.value, tabs: [...activeStarredTabs.value] };
  
  let starredPool = activeQuestions.value.filter(q => state[q.id]?.starred);
  if (activeStarredTabs.value.length < 2) {
    starredPool = starredPool.filter(q => {
      if (!q.tags) return false;
      return activeStarredTabs.value.some(tab => q.tags.includes(tab));
    });
  }'''
content = content.replace(refresh_search, refresh_replace)

with open('src/App.vue', 'w') as f:
    f.write(content)
