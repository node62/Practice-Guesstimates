import re

with open('src/App.vue', 'r') as f:
    app = f.read()

# Fix Header
app = app.replace('<h1>Practice <span class="color-yellow">SQL</span></h1>', '<h1>Practice <span style="color: var(--primary-color)">Guesstimates</span></h1>')

# Add Starred Section back
# In the original App.vue, we had bt section and qb section. Let's look for `<section class="assignment-section qb-section"` and insert the Starred Section right before it.

starred_section = """
      <!-- Starred Section -->
      <section class="assignment-section bt-section" :class="{ 'collapsed': !isStarredSectionOpen }">
        <div class="section-sidebar">
          <div class="sidebar-title toggle-title" @click="isStarredSectionOpen = !isStarredSectionOpen">
            <svg v-if="!isStarredSectionOpen" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
            Starred
          </div>
          <div class="sidebar-tabs">
            <div class="sidebar-tab-row active tab-starred">
              <div class="tab-info" @click.stop="openDatabase('Starred')" title="Open Database View">
                <span class="tab-name">Starred Queue</span>
                <span class="tab-progress" v-if="bucketStats['Starred']">
                  {{ bucketStats['Starred'].total }}
                </span>
              </div>
            </div>
          </div>
        </div>
        <div class="section-main">
          <div class="qb-subsection">
            <div class="main-header" style="justify-content: space-between;">
              <div class="main-title">
                Practice 
                <input type="number" v-model="starredPracticeCount" min="1" max="50" class="practice-count-input"  /> 
                Starred
              </div>
              <button class="refresh-btn" :class="{ 'glow': starredNeedsRefresh }" @click="refreshQueue">
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>
                Refresh
              </button>
            </div>
            
            <div class="question-list" style="margin-top: 1rem;">
              <QuestionCard 
                v-for="question in activeStarredQueue" 
                :key="question.id" 
                :question="question" 
                :show-global-hints="showGsHints"
                queue-name="starred"
                @skip="skipQuestion"
              />
              <div v-if="activeStarredQueue.length === 0" class="empty-state">No starred questions pending review.</div>
            </div>
          </div>
        </div>
      </section>
"""

# Insert Starred Section before Guesstimates section
app = app.replace('<section class="assignment-section qb-section"', starred_section + '\n      <section class="assignment-section qb-section"')

# Now, we need to declare variables for Starred Section in the script
# Let's insert them near gsPracticeCount
starred_vars = """
const isStarredSectionOpen = ref(getStored('gs-srs-isStarredSectionOpen', true))
const starredPracticeCount = ref(getStored('gs-srs-starredPracticeCount', 5))
const activeStarredQueue = ref([])
const appliedStarredFilters = ref({ count: 5 });

const starredNeedsRefresh = computed(() => {
  const a = appliedStarredFilters.value;
  return String(a.count) !== String(starredPracticeCount.value);
});
"""

app = app.replace("const isQbSectionOpen", starred_vars + "\nconst isQbSectionOpen")

# Modify refreshQueue to populate activeStarredQueue
refresh_logic_original = """
  // 1. Refresh BT Queue
  let btPool = activeQuestions.value.filter(q => q.tags && q.tags.includes('BT Assignment'));
  btPool = applyDifficultyFilter(btPool, btDiffs.value);
  activeBtQueue.value = allocateQueue(
    btPool, 
    activeBtTabs.value, 
    btPracticeCount.value, 
    btTabs, 
    ['BT4']
  );
"""

refresh_logic_new = """
  // 1. Refresh Starred Queue
  appliedStarredFilters.value = { count: starredPracticeCount.value };
  
  let starredPool = activeQuestions.value.filter(q => state[q.id]?.starred);
  // Sort starred by review_date or something, or just use allocateQueue natively
  // But wait, allocateQueue requires tabs. We can just take the first N.
  
  // Actually we can sort them by due date, or just take random. Let's just take first N that need review, or all.
  let pendingStarred = starredPool.filter(q => !state[q.id] || !state[q.id].last_review_date || new Date(state[q.id].last_review_date).toISOString().split('T')[0] !== refreshDateStr);
  if (pendingStarred.length < starredPracticeCount.value) {
    activeStarredQueue.value = starredPool.slice(0, starredPracticeCount.value);
  } else {
    activeStarredQueue.value = pendingStarred.slice(0, starredPracticeCount.value);
  }
"""

app = app.replace(refresh_logic_original, refresh_logic_new)

# Update refreshQueue saving
app = app.replace("localStorage.setItem('gs-srs-bt-queue', JSON.stringify(activeBtQueue.value));", "localStorage.setItem('gs-srs-starred-queue', JSON.stringify(activeStarredQueue.value));")

# Modify handleReview to handle queueName === 'starred'
app = app.replace("const btIdx = activeBtQueue.value.findIndex(q => q.id === qid);", "const btIdx = activeStarredQueue.value.findIndex(q => q.id === qid);")
app = app.replace("activeBtQueue.value[btIdx]", "activeStarredQueue.value[btIdx]")
app = app.replace("activeBtQueue.value.splice(btIdx, 1)", "activeStarredQueue.value.splice(btIdx, 1)")

# Modify undoReview
app = app.replace("activeBtQueue.value.unshift(item.questionObj)", "activeStarredQueue.value.unshift(item.questionObj)")

with open('src/App.vue', 'w') as f:
    f.write(app)

print("App.vue Starred section added.")
