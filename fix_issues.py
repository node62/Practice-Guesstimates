import sys

# 1. Update srs.js
with open('src/services/srs.js', 'r') as f:
    srs_content = f.read()

srs_content = srs_content.replace("const STORAGE_KEY = 'srs_state';", "const STORAGE_KEY = 'gs_srs_state';")
srs_content = srs_content.replace("const STATS_KEY = 'srs_daily_stats';", "const STATS_KEY = 'gs_srs_daily_stats';")

with open('src/services/srs.js', 'w') as f:
    f.write(srs_content)


# 2. Update App.vue
with open('src/App.vue', 'r') as f:
    app_content = f.read()

app_content = app_content.replace("newPool = applyDifficultyFilter(newPool, qbDiffs.value);", "")
app_content = app_content.replace("revisedPool = applyDifficultyFilter(revisedPool, qbDiffs.value);", "")

with open('src/App.vue', 'w') as f:
    f.write(app_content)

