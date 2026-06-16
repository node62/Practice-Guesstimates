import re

with open('src/App.vue', 'r') as f:
    app = f.read()

# Fix Today Stats text
app = app.replace("{{ todayStats?.dcRevised || 0 }} bt revised", "{{ todayStats?.dcRevised || 0 }} 180dc revised")
app = app.replace("{{ todayStats?.hwRevised || 0 }} qbank revised", "{{ todayStats?.hwRevised || 0 }} handwritten revised")
app = app.replace("{{ todayStats?.hwNew || 0 }} qbank new", "{{ todayStats?.hwNew || 0 }} handwritten new")
app = app.replace("{{ todayStats?.dcNew || 0 }} qbank new", "{{ todayStats?.dcNew || 0 }} 180dc new") # if dcNew is rendered

# Add dcNew to the list
stats_ul = """            <ul style="list-style: none; padding: 0; margin: 0; color: var(--text-muted); font-size: 0.9rem; display: flex; flex-direction: column; gap: 4px;">
              <li>• {{ todayStats?.hwRevised || 0 }} handwritten revised</li>
              <li>• {{ todayStats?.hwNew || 0 }} handwritten new</li>
              <li>• {{ todayStats?.dcRevised || 0 }} 180dc revised</li>
              <li>• {{ todayStats?.dcNew || 0 }} 180dc new</li>
            </ul>"""

app = re.sub(r'<ul style="list-style: none;.*?</ul>', stats_ul, app, flags=re.DOTALL)

# Remove toggleQbType buttons and replace with gsFilter buttons
# Wait, I already replaced `qbTypes` with `gsFilters` and `toggleQbType` with `toggleGsType`?
# Let's check what it's called now.
app = app.replace("toggleQbType", "toggleGsFilter")
app = app.replace("toggleQbTab", "toggleGsTab")

# Format tab text
app = app.replace("leetcode-sql-50", "handwritten")
app = app.replace("data-lemur", "180dc")
app = app.replace(">LeetCode<", ">Handwritten<")
app = app.replace(">DataLemur<", ">180dc<")
# Remove Hackerrank and Stratascratch buttons
app = re.sub(r'<button class="seg-btn"[^>]*>Hackerrank</button>', '', app)
app = re.sub(r'<button class="seg-btn"[^>]*>StrataScratch</button>', '', app)
app = re.sub(r'<button class="seg-btn"[^>]*>Misc</button>', '', app)

with open('src/App.vue', 'w') as f:
    f.write(app)

print("App.vue step 2 refactored.")
