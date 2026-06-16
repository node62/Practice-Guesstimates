import re

with open('src/App.vue', 'r') as f:
    app = f.read()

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

# Remove the watchers from their current position
app = app.replace(watchers, "")

# Find the end of script
end_script = "</script>"
# Add them before end of script
app = app.replace(end_script, watchers + "\n" + end_script)

with open('src/App.vue', 'w') as f:
    f.write(app)

print("Watchers moved to the bottom.")
