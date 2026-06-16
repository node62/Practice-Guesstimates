import re

with open('src/App.vue', 'r') as f:
    content = f.read()

# 1. Update state variables to include needsRefresh
content = content.replace(
    "const qbTypes = ref(['New', 'Revise'])",
    "const qbTypes = ref(['New', 'Revise'])\nconst btNeedsRefresh = ref(false)\nconst qbNeedsRefresh = ref(false)"
)

# 2. Update toggle methods to set needsRefresh instead of calling refreshQueue
toggle_methods_old = """const platformMap = {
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

const toggleDiff = (type, diffStr) => {
  let targetRef;
  if (type === 'bt') targetRef = btDiffs;
  if (type === 'qb') targetRef = qbDiffs;

  const index = targetRef.value.indexOf(diffStr);
  if (index > -1) {
    if (targetRef.value.length > 1) {
      targetRef.value.splice(index, 1);
    }
  } else {
    targetRef.value.push(diffStr);
  }
  refreshQueue();
}

const toggleType = (type) => {
  const index = qbTypes.value.indexOf(type);
  if (index > -1) {
    if (qbTypes.value.length > 1) {
      qbTypes.value.splice(index, 1);
    }
  } else {
    qbTypes.value.push(type);
  }
  refreshQueue();
}"""

toggle_methods_new = """const platformMap = {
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
  qbNeedsRefresh.value = true;
}

const toggleBtPlatform = (tab) => {
  const index = activeBtTabs.value.indexOf(tab);
  if (index > -1) {
    if (activeBtTabs.value.length > 1) activeBtTabs.value.splice(index, 1);
  } else {
    activeBtTabs.value.push(tab);
  }
  localStorage.setItem('sql-srs-bt-tabs', JSON.stringify(activeBtTabs.value));
  btNeedsRefresh.value = true;
}

const toggleDiff = (type, diffStr) => {
  let targetRef;
  if (type === 'bt') {
    targetRef = btDiffs;
    btNeedsRefresh.value = true;
  }
  if (type === 'qb') {
    targetRef = qbDiffs;
    qbNeedsRefresh.value = true;
  }

  const index = targetRef.value.indexOf(diffStr);
  if (index > -1) {
    if (targetRef.value.length > 1) {
      targetRef.value.splice(index, 1);
    }
  } else {
    targetRef.value.push(diffStr);
  }
}

const toggleType = (type) => {
  const index = qbTypes.value.indexOf(type);
  if (index > -1) {
    if (qbTypes.value.length > 1) {
      qbTypes.value.splice(index, 1);
    }
  } else {
    qbTypes.value.push(type);
  }
  qbNeedsRefresh.value = true;
}"""

content = content.replace(toggle_methods_old, toggle_methods_new)

# 3. Add reset to refreshQueue
content = content.replace(
    "const refreshQueue = () => {",
    "const refreshQueue = () => {\n  btNeedsRefresh.value = false;\n  qbNeedsRefresh.value = false;"
)

# 4. Replace BT template for filters
old_bt_template = """              <div class="segmented-control">
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('leetcode-sql-50') }" @click="toggleBtPlatform('LC')">LC</button>
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('data-lemur') }" @click="toggleBtPlatform('DL')">DL</button>
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('hackerrank') }" @click="toggleBtPlatform('HR')">HR</button>
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('stratascratch') }" @click="toggleBtPlatform('SS')">SS</button>
              </div>"""

new_bt_template = """              <div class="segmented-control">
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('BT4') }" @click="toggleBtPlatform('BT4')">BT4</button>
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('BT3') }" @click="toggleBtPlatform('BT3')">BT3</button>
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('BT1') }" @click="toggleBtPlatform('BT1')">BT1</button>
              </div>"""

content = content.replace(old_bt_template, new_bt_template)

# 5. Add glow to BT Refresh Button
content = content.replace(
    """<button class="refresh-btn" @click="refreshQueue">""",
    """<button class="refresh-btn" :class="{ 'glow': btNeedsRefresh }" @click="refreshQueue">"""
, 1)

# 6. Add glow to QB Refresh Button (the second occurrence)
content = content.replace(
    """<button class="refresh-btn" @click="refreshQueue">""",
    """<button class="refresh-btn" :class="{ 'glow': qbNeedsRefresh }" @click="refreshQueue">"""
, 1)

# 7. Also handle @change and @input for the practice-count-inputs so they glow too
content = content.replace(
    """<input type="number" v-model="btPracticeCount" min="1" max="50" class="practice-count-input" />""",
    """<input type="number" v-model="btPracticeCount" min="1" max="50" class="practice-count-input" @input="btNeedsRefresh = true" />"""
)
content = content.replace(
    """<input type="number" v-model="qbPracticeCount" min="1" max="50" class="practice-count-input" />""",
    """<input type="number" v-model="qbPracticeCount" min="1" max="50" class="practice-count-input" @input="qbNeedsRefresh = true" />"""
)

with open('src/App.vue', 'w') as f:
    f.write(content)

print("BT Filter and Glow implemented.")
