import sys

with open('src/App.vue', 'r') as f:
    content = f.read()

content = content.replace("localStorage.getItem('activeStarredTabs')", "localStorage.getItem('gs_srs_activeStarredTabs')")
content = content.replace("localStorage.setItem('activeStarredTabs'", "localStorage.setItem('gs_srs_activeStarredTabs'")

content = content.replace("localStorage.getItem('activeGsTabs')", "localStorage.getItem('gs_srs_activeGsTabs')")
content = content.replace("localStorage.setItem('activeGsTabs'", "localStorage.setItem('gs_srs_activeGsTabs'")

with open('src/App.vue', 'w') as f:
    f.write(content)

