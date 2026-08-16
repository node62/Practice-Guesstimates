import sys

with open('src/App.vue', 'r') as f:
    content = f.read()

search = """const gsNeedsRefresh = computed(() => {
  const a = appliedGsFilters.value;
  return String(a.count) !== String(gsPracticeCount.value) ||
         !arraysEqual(a.types, gsFilters.value) ||
         
         !arraysEqual(a.tabs, activeGsTabs.value);
});"""

replace = """const gsNeedsRefresh = computed(() => {
  const a = appliedGsFilters.value;
  if (!a) return true;
  return String(a.count) !== String(gsPracticeCount.value) ||
         !arraysEqual(a.types || [], gsFilters.value) ||
         !arraysEqual(a.tabs || [], activeGsTabs.value);
});"""

content = content.replace(search, replace)

with open('src/App.vue', 'w') as f:
    f.write(content)

