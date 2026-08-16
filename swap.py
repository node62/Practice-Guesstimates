import sys

with open('src/App.vue', 'r') as f:
    content = f.read()

# 1. Remove Easy Med Hard
to_remove = '''                <div class="segmented-control">
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Easy') }" @click="toggleDiff('qb', 'Easy')">Easy</button>
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Medium') }" @click="toggleDiff('qb', 'Medium')">Med</button>
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Hard') }" @click="toggleDiff('qb', 'Hard')">Hard</button>
                </div>'''
content = content.replace(to_remove, '')

# 2. Swap sections
starred_start = content.find('      <!-- Starred Section -->')
qb_start = content.find('      <section class="assignment-section qb-section"')
main_end = content.find('    </main>')

if starred_start != -1 and qb_start != -1 and main_end != -1:
    starred_section = content[starred_start:qb_start]
    qb_section = content[qb_start:main_end]
    content = content[:starred_start] + qb_section + starred_section + content[main_end:]

# 3. Change "Practice Guesstimates" coloring
content = content.replace('<h1>Practice <span style="color: var(--primary-color)">Guesstimates</span></h1>',
                          '<h1>Practice <span style="color: #58a6ff">Guesstimates</span></h1>')

# 4. Change stats breakdown
old_stats = '''          <div class="stats-breakdown">
            <span>• {{ todayStats.dcRevised }} bt revised</span>
            <span>• {{ todayStats.hwRevised }} qbank revised</span>
            <span>• {{ todayStats.hwNew }} qbank new</span>
          </div>'''
new_stats = '''          <div class="stats-breakdown">
            <span>• {{ todayStats.hwNew }} handwritten new</span>
            <span>• {{ todayStats.dcNew }} 180dc new</span>
            <span>• {{ todayStats.revised }} revised</span>
          </div>'''
content = content.replace(old_stats, new_stats)

# 5. Remove 'Starred' from gsTabs in script setup
content = content.replace("const gsTabs = ['Starred', 'handwritten', '180dc']",
                          "const gsTabs = ['handwritten', '180dc']")

with open('src/App.vue', 'w') as f:
    f.write(content)
