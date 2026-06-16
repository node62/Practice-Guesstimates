with open('src/App.vue', 'r') as f:
    lines = f.readlines()

# Replace lines 138-208 (0-indexed 137 to 207)
new_template = """          <!-- Unified Practice Section -->
          <div class="qb-subsection">
            <div class="main-header" style="justify-content: space-between;">
              <div class="main-title color-yellow">
                Practice 
                <input type="number" v-model="qbPracticeCount" min="1" max="50" class="practice-count-input" /> 
                Questions
              </div>
              <button class="refresh-btn" @click="refreshQueue">
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>
                Refresh
              </button>
            </div>
            <div class="main-header" style="margin-top: 0.5rem; justify-content: flex-start;">
              <div class="segmented-control type-control" style="margin-right: 1rem; border-color: #f39c12;">
                <button class="seg-btn" :class="{ active: qbTypes.includes('New') }" @click="toggleType('New')"><span class="color-yellow">New</span></button>
                <button class="seg-btn" :class="{ active: qbTypes.includes('Revise') }" @click="toggleType('Revise')"><span class="color-yellow">Revise</span></button>
              </div>
              <div style="display: flex; gap: 0.5rem; align-items: center;">
                <div class="segmented-control">
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Easy') }" @click="toggleDiff('qb', 'Easy')">Easy</button>
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Medium') }" @click="toggleDiff('qb', 'Medium')">Med</button>
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Hard') }" @click="toggleDiff('qb', 'Hard')">Hard</button>
                </div>
                <label class="hints-toggle"><input type="checkbox" v-model="showQbHints" /> Show Hints</label>
                <button class="icon-btn" @click="undoReview('qb')" title="Undo Last Review" v-if="qbHistory.length">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7v6h6"></path><path d="M21 17a9 9 0 0 0-9-9 9 9 0 0 0-6 2.3L3 13"></path></svg>
                </button>
              </div>
            </div>
            <div class="question-list" style="margin-top: 1rem;">
              <QuestionCard 
                v-for="question in activeQbQueue" 
                :key="question.id" 
                :question="question" 
                :show-global-hints="showQbHints"
                queue-name="qb"
              />
              <div v-if="activeQbQueue.length === 0" class="empty-state">No questions found matching your criteria.</div>
            </div>
          </div>\n"""

del lines[137:208]
lines.insert(137, new_template)

with open('src/App.vue', 'w') as f:
    f.writelines(lines)

print("Template replacement complete.")
