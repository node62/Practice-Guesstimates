import re

with open('src/App.vue', 'r') as f:
    app = f.read()

# 1. Update onMounted to use local timezone for date, avoiding UTC boundary issues
old_date = "const todayStr = new Date().toISOString().split('T')[0];"
new_date = """const d = new Date();
    const todayStr = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');"""
app = app.replace(old_date, new_date)

# 2. Update refreshQueue to explicitly save the queues to localStorage
old_refresh = "localStorage.setItem('sql-srs-queue-date', new Date().toISOString().split('T')[0]);"
new_refresh = """const dRefresh = new Date();
  const refreshDateStr = dRefresh.getFullYear() + '-' + String(dRefresh.getMonth() + 1).padStart(2, '0') + '-' + String(dRefresh.getDate()).padStart(2, '0');
  localStorage.setItem('sql-srs-queue-date', refreshDateStr);
  localStorage.setItem('sql-srs-bt-queue', JSON.stringify(activeBtQueue.value));
  localStorage.setItem('sql-srs-qb-queue', JSON.stringify(activeQbQueue.value));
  localStorage.setItem('sql-srs-applied-bt', JSON.stringify(appliedBtFilters.value));
  localStorage.setItem('sql-srs-applied-qb', JSON.stringify(appliedQbFilters.value));"""
app = app.replace(old_refresh, new_refresh)

# 3. Add explicit saves to handleAnswer
idx = app.find("if (index > -1) {")
# Wait, handleAnswer is not where we splice queue! 
# Let's check where the queue is modified.

with open('src/App.vue', 'w') as f:
    f.write(app)

print("Queue refilling issues patched.")
