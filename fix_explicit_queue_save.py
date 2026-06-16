import re

with open('src/App.vue', 'r') as f:
    app = f.read()

# 1. Add explicit save at the end of skipQuestion
old_skip = """    queueRef.value.splice(newIndex, 0, removed);
  }
};"""
new_skip = """    queueRef.value.splice(newIndex, 0, removed);
    localStorage.setItem('sql-srs-bt-queue', JSON.stringify(activeBtQueue.value));
    localStorage.setItem('sql-srs-qb-queue', JSON.stringify(activeQbQueue.value));
  }
};"""
app = app.replace(old_skip, new_skip)

# 2. Add explicit save at the end of handleReview
old_handle = """    todayStats.value = getTodayStats(questions.value);
    updateBucketStats();
  }
}"""
new_handle = """    todayStats.value = getTodayStats(questions.value);
    updateBucketStats();
  }
  localStorage.setItem('sql-srs-bt-queue', JSON.stringify(activeBtQueue.value));
  localStorage.setItem('sql-srs-qb-queue', JSON.stringify(activeQbQueue.value));
}"""
app = app.replace(old_handle, new_handle)

# 3. Remove the deep watchers for activeBtQueue and activeQbQueue
app = app.replace("watch(activeBtQueue, (v) => localStorage.setItem('sql-srs-bt-queue', JSON.stringify(v)), {deep: true});\n", "")
app = app.replace("watch(activeQbQueue, (v) => localStorage.setItem('sql-srs-qb-queue', JSON.stringify(v)), {deep: true});\n", "")

with open('src/App.vue', 'w') as f:
    f.write(app)

print("Explicit queue saves added.")
