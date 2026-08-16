import sys

with open('src/App.vue', 'r') as f:
    content = f.read()

# Remove diffs from App.vue
content = content.replace("const btDiffs = ref(getStored('gs-srs-btDiffs', ['Easy', 'Medium', 'Hard']))\n", "")
content = content.replace("const qbDiffs = ref(getStored('gs-srs-qbDiffs', ['Easy', 'Medium', 'Hard']))\n", "")

content = content.replace("!arraysEqual(a.diffs, btDiffs.value) ||", "")
content = content.replace("!arraysEqual(a.diffs, qbDiffs.value) ||", "")

content = content.replace("diffs: [...btDiffs.value], ", "")
content = content.replace("diffs: [...qbDiffs.value], ", "")

content = content.replace("watch(btDiffs, (v) => localStorage.setItem('gs-srs-btDiffs', JSON.stringify(v)), {deep: true});\n", "")
content = content.replace("watch(qbDiffs, (v) => localStorage.setItem('gs-srs-qbDiffs', JSON.stringify(v)), {deep: true});\n", "")

with open('src/App.vue', 'w') as f:
    f.write(content)

