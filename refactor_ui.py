import re

with open('src/App.vue', 'r') as f:
    content = f.read()

# 1. Remove checkboxes from sidebar
content = content.replace(
    '<input type="checkbox" :value="tab" v-model="activeBtTabs" @change="refreshQueue" @click.stop>',
    ''
)
content = content.replace(
    '<input type="checkbox" :value="tab" v-model="activeQbTabs" @change="refreshQueue" @click.stop>',
    ''
)

# 2. Add toggleQbPlatform and toggleBtPlatform
new_methods = """
const platformMap = {
  'LC': 'leetcode-sql-50',
  'DL': 'data-lemur',
  'HR': 'hackerrank',
  'SS': 'stratascratch'
};

const toggleQbPlatform = (abbr) => {
  const tab = platformMap[abbr];
  const index = activeQbTabs.value.indexOf(tab);
  if (index > -1) {
    if (activeQbTabs.value.length > 1) activeQbTabs.value.splice(index, 1);
  } else {
    activeQbTabs.value.push(tab);
  }
  localStorage.setItem('sql-srs-qb-tabs', JSON.stringify(activeQbTabs.value));
  refreshQueue();
}

const toggleBtPlatform = (abbr) => {
  const tab = platformMap[abbr];
  const index = activeBtTabs.value.indexOf(tab);
  if (index > -1) {
    if (activeBtTabs.value.length > 1) activeBtTabs.value.splice(index, 1);
  } else {
    activeBtTabs.value.push(tab);
  }
  localStorage.setItem('sql-srs-bt-tabs', JSON.stringify(activeBtTabs.value));
  refreshQueue();
}

const toggleDiff"""

content = content.replace('const toggleDiff', new_methods)

# 3. Replace BT Header
old_bt_header = """          <div class="main-header">
            <div class="main-title">
              <span class="color-red">Revise</span>
              <input type="number" v-model="btPracticeCount" min="1" max="50" class="practice-count-input" /> 
              Questions
            </div>
            <div style="display: flex; gap: 0.5rem; align-items: center;">
              <div class="segmented-control">
                <button class="seg-btn" :class="{ active: btDiffs.includes('Easy') }" @click="toggleDiff('bt', 'Easy')">Easy</button>
                <button class="seg-btn" :class="{ active: btDiffs.includes('Medium') }" @click="toggleDiff('bt', 'Medium')">Med</button>
                <button class="seg-btn" :class="{ active: btDiffs.includes('Hard') }" @click="toggleDiff('bt', 'Hard')">Hard</button>
              </div>
              <label class="hints-toggle"><input type="checkbox" v-model="showBtHints" /> Show Hints</label>
              <button class="icon-btn" @click="undoReview('bt')" title="Undo Last Review" v-if="btHistory.length">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7v6h6"></path><path d="M21 17a9 9 0 0 0-9-9 9 9 0 0 0-6 2.3L3 13"></path></svg>
              </button>
              <button class="refresh-btn" @click="refreshQueue">
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>
                Refresh
              </button>
            </div>
          </div>"""

new_bt_header = """          <div class="main-header" style="justify-content: space-between;">
            <div class="main-title">
              Practice
              <input type="number" v-model="btPracticeCount" min="1" max="50" class="practice-count-input" /> 
              Questions
            </div>
            <button class="refresh-btn" @click="refreshQueue">
              <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>
              Refresh
            </button>
          </div>
          <div class="main-header" style="margin-top: 0.5rem; justify-content: flex-start;">
            <div style="display: flex; gap: 0.5rem; align-items: center; margin-right: 1rem;">
              <div class="segmented-control">
                <button class="seg-btn" :class="{ active: btDiffs.includes('Easy') }" @click="toggleDiff('bt', 'Easy')">Easy</button>
                <button class="seg-btn" :class="{ active: btDiffs.includes('Medium') }" @click="toggleDiff('bt', 'Medium')">Med</button>
                <button class="seg-btn" :class="{ active: btDiffs.includes('Hard') }" @click="toggleDiff('bt', 'Hard')">Hard</button>
              </div>
              <div class="segmented-control">
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('leetcode-sql-50') }" @click="toggleBtPlatform('LC')">LC</button>
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('data-lemur') }" @click="toggleBtPlatform('DL')">DL</button>
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('hackerrank') }" @click="toggleBtPlatform('HR')">HR</button>
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('stratascratch') }" @click="toggleBtPlatform('SS')">SS</button>
              </div>
            </div>
            <div style="display: flex; gap: 0.5rem; align-items: center; flex: 1; justify-content: flex-end;">
              <button class="icon-btn" @click="undoReview('bt')" title="Undo Last Review" v-if="btHistory.length">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7v6h6"></path><path d="M21 17a9 9 0 0 0-9-9 9 9 0 0 0-6 2.3L3 13"></path></svg>
              </button>
              <label class="hints-toggle"><input type="checkbox" v-model="showBtHints" /> Show Hints</label>
            </div>
          </div>"""

content = content.replace(old_bt_header, new_bt_header)

# 4. Replace QB Header
old_qb_header = """            <div class="main-header" style="margin-top: 0.5rem; justify-content: flex-start;">
              <div class="segmented-control type-control" style="margin-right: 1rem; border-color: #f39c12;">
                <button class="seg-btn" :class="{ active: qbTypes.includes('New') }" @click="toggleType('New')"><span class="color-yellow">New</span></button>
                <button class="seg-btn" :class="{ active: qbTypes.includes('Revise') }" @click="toggleType('Revise')"><span class="color-yellow">Revise</span></button>
              </div>
              <div style="display: flex; gap: 0.5rem; align-items: center;">
                <div class="segmented-control">
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Easy') }" @click="toggleDiff('qb', 'Easy')">Easy</button>
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Medium') }" @click="toggleDiff('qb', 'Medium')">Med</button>
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Hard') }" @click="toggleDiff('qb', 'Hard')">Hard</button>
                </div>
                <label class="hints-toggle"><input type="checkbox" v-model="showQbHints" /> Show Hints</label>
                <button class="icon-btn" @click="undoReview('qb')" title="Undo Last Review" v-if="qbHistory.length">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7v6h6"></path><path d="M21 17a9 9 0 0 0-9-9 9 9 0 0 0-6 2.3L3 13"></path></svg>
                </button>
              </div>
            </div>"""

new_qb_header = """            <div class="main-header" style="margin-top: 0.5rem; justify-content: flex-start;">
              <div class="segmented-control type-control" style="margin-right: 1rem;">
                <button class="seg-btn" :class="{ active: qbTypes.includes('New') }" @click="toggleType('New')">New</button>
                <button class="seg-btn" :class="{ active: qbTypes.includes('Revise') }" @click="toggleType('Revise')">Revise</button>
              </div>
              <div style="display: flex; gap: 0.5rem; align-items: center;">
                <div class="segmented-control">
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Easy') }" @click="toggleDiff('qb', 'Easy')">Easy</button>
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Medium') }" @click="toggleDiff('qb', 'Medium')">Med</button>
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Hard') }" @click="toggleDiff('qb', 'Hard')">Hard</button>
                </div>
                <div class="segmented-control">
                  <button class="seg-btn" :class="{ active: activeQbTabs.includes('leetcode-sql-50') }" @click="toggleQbPlatform('LC')">LC</button>
                  <button class="seg-btn" :class="{ active: activeQbTabs.includes('data-lemur') }" @click="toggleQbPlatform('DL')">DL</button>
                  <button class="seg-btn" :class="{ active: activeQbTabs.includes('hackerrank') }" @click="toggleQbPlatform('HR')">HR</button>
                  <button class="seg-btn" :class="{ active: activeQbTabs.includes('stratascratch') }" @click="toggleQbPlatform('SS')">SS</button>
                </div>
              </div>
              <div style="display: flex; gap: 0.5rem; align-items: center; flex: 1; justify-content: flex-end;">
                <button class="icon-btn" @click="undoReview('qb')" title="Undo Last Review" v-if="qbHistory.length">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7v6h6"></path><path d="M21 17a9 9 0 0 0-9-9 9 9 0 0 0-6 2.3L3 13"></path></svg>
                </button>
                <label class="hints-toggle"><input type="checkbox" v-model="showQbHints" /> Show Hints</label>
              </div>
            </div>"""

content = content.replace(old_qb_header, new_qb_header)

# Remove color-yellow from qb-subsection main title
content = content.replace('<div class="main-title color-yellow">', '<div class="main-title">')

with open('src/App.vue', 'w') as f:
    f.write(content)

print("UI refactoring complete.")
