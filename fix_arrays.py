import sys

with open('src/App.vue', 'r') as f:
    content = f.read()

search_starred = "const activeStarredTabs = ref(savedStarredTabs ? JSON.parse(savedStarredTabs) : ['handwritten', '180dc'])"
replace_starred = """const activeStarredTabs = ref(savedStarredTabs ? JSON.parse(savedStarredTabs) : ['handwritten', '180dc'])
if (!Array.isArray(activeStarredTabs.value) || activeStarredTabs.value.length === 0 || !activeStarredTabs.value.some(t => ['handwritten', '180dc'].includes(t))) {
  activeStarredTabs.value = ['handwritten', '180dc'];
}"""
content = content.replace(search_starred, replace_starred)

search_qb = "const activeGsTabs = ref(savedQbTabs ? JSON.parse(savedQbTabs) : ['handwritten', '180dc'])"
replace_qb = """const activeGsTabs = ref(savedQbTabs ? JSON.parse(savedQbTabs) : ['handwritten', '180dc'])
if (!Array.isArray(activeGsTabs.value) || activeGsTabs.value.length === 0 || !activeGsTabs.value.some(t => ['handwritten', '180dc'].includes(t))) {
  activeGsTabs.value = ['handwritten', '180dc'];
}"""
content = content.replace(search_qb, replace_qb)

with open('src/App.vue', 'w') as f:
    f.write(content)
