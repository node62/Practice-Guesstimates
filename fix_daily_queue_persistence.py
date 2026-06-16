import re

with open('src/App.vue', 'r') as f:
    app = f.read()

# 1. Update onMounted
old_onMounted = """    updateBucketStats()
    refreshQueue()
    window.addEventListener('srs-updated', updateBucketStats)"""

new_onMounted = """    updateBucketStats()
    
    const savedDate = localStorage.getItem('sql-srs-queue-date');
    const todayStr = new Date().toISOString().split('T')[0];

    if (savedDate === todayStr) {
      const btQ = getStored('sql-srs-bt-queue', null);
      if (btQ !== null) activeBtQueue.value = btQ;
      
      const qbQ = getStored('sql-srs-qb-queue', null);
      if (qbQ !== null) activeQbQueue.value = qbQ;

      const aBt = getStored('sql-srs-applied-bt', null);
      if (aBt !== null) appliedBtFilters.value = aBt;

      const aQb = getStored('sql-srs-applied-qb', null);
      if (aQb !== null) appliedQbFilters.value = aQb;
      
      if (!btQ || !qbQ) { 
        refreshQueue();
      }
    } else {
      refreshQueue();
    }
    
    window.addEventListener('srs-updated', updateBucketStats)"""

app = app.replace(old_onMounted, new_onMounted)

# 2. Add to refreshQueue
old_refresh = "activeQbQueue.value = finalQueue.slice(0, qbPracticeCount.value);"
new_refresh = """activeQbQueue.value = finalQueue.slice(0, qbPracticeCount.value);
  
  localStorage.setItem('sql-srs-queue-date', new Date().toISOString().split('T')[0]);"""
app = app.replace(old_refresh, new_refresh)

# 3. Add watchers to the bottom
watchers = """watch(activeBtQueue, (v) => localStorage.setItem('sql-srs-bt-queue', JSON.stringify(v)), {deep: true});
watch(activeQbQueue, (v) => localStorage.setItem('sql-srs-qb-queue', JSON.stringify(v)), {deep: true});
watch(appliedBtFilters, (v) => localStorage.setItem('sql-srs-applied-bt', JSON.stringify(v)), {deep: true});
watch(appliedQbFilters, (v) => localStorage.setItem('sql-srs-applied-qb', JSON.stringify(v)), {deep: true});
"""
end_script = "</script>"
app = app.replace(end_script, watchers + "\n" + end_script)

with open('src/App.vue', 'w') as f:
    f.write(app)

print("Daily queue persistence implemented.")
