import re

with open('src/App.vue', 'r') as f:
    app = f.read()

# 1. Inject the getStored helper at the start of the <script setup> or before the first state we care about
helper = """const getStored = (key, defaultVal) => {
  const val = localStorage.getItem(key);
  if (val !== null) {
    try { return JSON.parse(val); } catch(e) { return val; }
  }
  return defaultVal;
};

"""
# We can inject it right before `const todayStats`
app = app.replace("const todayStats = ref({", helper + "const todayStats = ref({")

# 2. Replace the definitions
replacements = {
    "const showBtHints = ref(false)": "const showBtHints = ref(getStored('sql-srs-showBtHints', false))",
    "const showQbHints = ref(false)": "const showQbHints = ref(getStored('sql-srs-showQbHints', false))",
    "const isBtSectionOpen = ref(true)": "const isBtSectionOpen = ref(getStored('sql-srs-isBtSectionOpen', true))",
    "const isQbSectionOpen = ref(true)": "const isQbSectionOpen = ref(getStored('sql-srs-isQbSectionOpen', true))",
    "const btDiffs = ref(['Easy', 'Medium', 'Hard'])": "const btDiffs = ref(getStored('sql-srs-btDiffs', ['Easy', 'Medium', 'Hard']))",
    "const qbDiffs = ref(['Easy', 'Medium', 'Hard'])": "const qbDiffs = ref(getStored('sql-srs-qbDiffs', ['Easy', 'Medium', 'Hard']))",
    "const btPracticeCount = ref(5)": "const btPracticeCount = ref(getStored('sql-srs-btPracticeCount', 5))",
    "const qbPracticeCount = ref(5)": "const qbPracticeCount = ref(getStored('sql-srs-qbPracticeCount', 5))",
    "const qbTypes = ref(['New', 'Revise'])": "const qbTypes = ref(getStored('sql-srs-qbTypes', ['New', 'Revise']))",
}

for old, new in replacements.items():
    app = app.replace(old, new)

# 3. Add watchers right after activeQbTabs watcher
watchers = """watch(showBtHints, (v) => localStorage.setItem('sql-srs-showBtHints', JSON.stringify(v)));
watch(showQbHints, (v) => localStorage.setItem('sql-srs-showQbHints', JSON.stringify(v)));
watch(isBtSectionOpen, (v) => localStorage.setItem('sql-srs-isBtSectionOpen', JSON.stringify(v)));
watch(isQbSectionOpen, (v) => localStorage.setItem('sql-srs-isQbSectionOpen', JSON.stringify(v)));
watch(btDiffs, (v) => localStorage.setItem('sql-srs-btDiffs', JSON.stringify(v)), {deep: true});
watch(qbDiffs, (v) => localStorage.setItem('sql-srs-qbDiffs', JSON.stringify(v)), {deep: true});
watch(btPracticeCount, (v) => localStorage.setItem('sql-srs-btPracticeCount', JSON.stringify(v)));
watch(qbPracticeCount, (v) => localStorage.setItem('sql-srs-qbPracticeCount', JSON.stringify(v)));
watch(qbTypes, (v) => localStorage.setItem('sql-srs-qbTypes', JSON.stringify(v)), {deep: true});

"""
# Find where activeQbTabs watcher ends
idx = app.find("watch(activeQbTabs, (newVal) => {\n  localStorage.setItem('activeQbTabs', JSON.stringify(newVal))\n})")
if idx != -1:
    end_idx = app.find("})", idx) + 3
    app = app[:end_idx] + "\n" + watchers + app[end_idx:]
else:
    print("Warning: Could not find activeQbTabs watcher to append after.")

with open('src/App.vue', 'w') as f:
    f.write(app)

print("State persistence added.")
