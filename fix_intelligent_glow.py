import re

with open('src/App.vue', 'r') as f:
    content = f.read()

# 1. Remove manual boolean assignments
content = content.replace("qbNeedsRefresh.value = true;", "")
content = content.replace("btNeedsRefresh.value = true;", "")
content = content.replace("btNeedsRefresh.value = false;", "")
content = content.replace("qbNeedsRefresh.value = false;", "")
content = content.replace('@input="btNeedsRefresh = true"', "")
content = content.replace('@input="qbNeedsRefresh = true"', "")

# 2. Replace the ref(false) with computed properties and state trackers
old_needs_refresh = """const btNeedsRefresh = ref(false)
const qbNeedsRefresh = ref(false)"""

new_needs_refresh = """
const appliedBtFilters = ref({ count: 5, diffs: ['Easy', 'Medium', 'Hard'], tabs: ['BT4'] });
const appliedQbFilters = ref({ count: 5, types: ['New', 'Revise'], diffs: ['Easy', 'Medium', 'Hard'], tabs: ['leetcode-sql-50', 'data-lemur', 'hackerrank', 'stratascratch'] });

const arraysEqual = (a, b) => {
  if (a.length !== b.length) return false;
  const sortedA = [...a].sort();
  const sortedB = [...b].sort();
  return sortedA.every((val, index) => val === sortedB[index]);
};

const btNeedsRefresh = computed(() => {
  const a = appliedBtFilters.value;
  return String(a.count) !== String(btPracticeCount.value) ||
         !arraysEqual(a.diffs, btDiffs.value) ||
         !arraysEqual(a.tabs, activeBtTabs.value);
});

const qbNeedsRefresh = computed(() => {
  const a = appliedQbFilters.value;
  return String(a.count) !== String(qbPracticeCount.value) ||
         !arraysEqual(a.types, qbTypes.value) ||
         !arraysEqual(a.diffs, qbDiffs.value) ||
         !arraysEqual(a.tabs, activeQbTabs.value);
});
"""

content = content.replace(old_needs_refresh, new_needs_refresh)

# 3. Add state sync in refreshQueue
old_refresh = "const refreshQueue = () => {"
new_refresh = """const refreshQueue = () => {
  appliedBtFilters.value = { count: btPracticeCount.value, diffs: [...btDiffs.value], tabs: [...activeBtTabs.value] };
  appliedQbFilters.value = { count: qbPracticeCount.value, types: [...qbTypes.value], diffs: [...qbDiffs.value], tabs: [...activeQbTabs.value] };"""

content = content.replace(old_refresh, new_refresh)

with open('src/App.vue', 'w') as f:
    f.write(content)

print("Intelligent glow implemented.")
