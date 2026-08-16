import sys

with open('src/App.vue', 'r') as f:
    content = f.read()

search = "if (!btQ || !qbQ) { "
replace = "if (!btQ || !qbQ || activeGsQueue.value.length === 0 || activeStarredQueue.value.length === 0) { "
content = content.replace(search, replace)

with open('src/App.vue', 'w') as f:
    f.write(content)
