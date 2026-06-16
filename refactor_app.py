import re

with open('src/App.vue', 'r') as f:
    content = f.read()

# 1. Template replacement (Lines 138-204)
old_template = """          <!-- New Section -->
          <div class="qb-subsection">
            <div class="main-header">
              <div class="main-title">
                <span class="color-green">New</span> 
                <input type="number" v-model="qbNewCount" min="1" max="50" class="practice-count-input" /> 
                Questions
              </div>
              <div style="display: flex; gap: 0.5rem; align-items: center;">
                <div class="segmented-control">
                  <button class="seg-btn" :class="{ active: qbNewDiffs.includes('Easy') }" @click="toggleDiff('qbNew', 'Easy')">Easy</button>
                  <button class="seg-btn" :class="{ active: qbNewDiffs.includes('Medium') }" @click="toggleDiff('qbNew', 'Medium')">Med</button>
                  <button class="seg-btn" :class="{ active: qbNewDiffs.includes('Hard') }" @click="toggleDiff('qbNew', 'Hard')">Hard</button>
                </div>
                <label class="hints-toggle"><input type="checkbox" v-model="showQbNewHints" /> Show Hints</label>
                <button class="icon-btn" @click="undoReview('qbNew')" title="Undo Last Review" v-if="qbNewHistory.length">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7v6h6"></path><path d="M21 17a9 9 0 0 0-9-9 9 9 0 0 0-6 2.3L3 13"></path></svg>
                </button>
                <button class="refresh-btn" @click="refreshQueue">
                  <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>
                  Refresh
                </button>
              </div>
            </div>
            <div class="question-list">
              <QuestionCard 
                v-for="question in activeQbNewQueue" 
                :key="question.id" 
                :question="question" 
                :show-global-hints="showQbNewHints"
                queue-name="qbNew"
              />
              <div v-if="activeQbNewQueue.length === 0" class="empty-state">No new questions left here.</div>
            </div>
          </div>

          <!-- Revise Section -->
          <div class="qb-subsection" style="margin-top: 2rem;">
            <div class="main-header">
              <div class="main-title">
                <span class="color-red">Revise</span> 
                <input type="number" v-model="qbReviseCount" min="1" max="50" class="practice-count-input" /> 
                Questions
              </div>
              <div style="display: flex; gap: 0.5rem; align-items: center;">
                <div class="segmented-control">
                  <button class="seg-btn" :class="{ active: qbReviseDiffs.includes('Easy') }" @click="toggleDiff('qbRevise', 'Easy')">Easy</button>
                  <button class="seg-btn" :class="{ active: qbReviseDiffs.includes('Medium') }" @click="toggleDiff('qbRevise', 'Medium')">Med</button>
                  <button class="seg-btn" :class="{ active: qbReviseDiffs.includes('Hard') }" @click="toggleDiff('qbRevise', 'Hard')">Hard</button>
                </div>
                <label class="hints-toggle"><input type="checkbox" v-model="showQbReviseHints" /> Show Hints</label>
                <button class="icon-btn" @click="undoReview('qbRevise')" title="Undo Last Review" v-if="qbReviseHistory.length">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7v6h6"></path><path d="M21 17a9 9 0 0 0-9-9 9 9 0 0 0-6 2.3L3 13"></path></svg>
                </button>
                <button class="refresh-btn" @click="refreshQueue">
                  <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>
                  Refresh
                </button>
              </div>
            </div>
            <div class="question-list">
              <QuestionCard 
                v-for="question in activeQbReviseQueue" 
                :key="question.id" 
                :question="question" 
                :show-global-hints="showQbReviseHints"
                queue-name="qbRevise"
              />
              <div v-if="activeQbReviseQueue.length === 0" class="empty-state">No questions due for revision here.</div>
            </div>
          </div>"""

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
          </div>"""

content = content.replace(old_template, new_template)

# 2. History states
content = content.replace("const qbReviseHistory = ref([])\nconst qbNewHistory = ref([])", "const qbHistory = ref([])")

# 3. Queue state
old_queue_state = """const btPracticeCount = ref(5)
const qbReviseCount = ref(5)
const qbNewCount = ref(5)

const activeBtQueue = ref([])
const activeQbReviseQueue = ref([])
const activeQbNewQueue = ref([])

const btDiffs = ref(['Easy', 'Medium', 'Hard'])
const qbReviseDiffs = ref(['Easy', 'Medium', 'Hard'])
const qbNewDiffs = ref(['Easy', 'Medium', 'Hard'])

const showBtHints = ref(false)
const showQbReviseHints = ref(false)
const showQbNewHints = ref(false)"""

new_queue_state = """const btPracticeCount = ref(5)
const qbPracticeCount = ref(5)
const qbTypes = ref(['New', 'Revise'])

const activeBtQueue = ref([])
const activeQbQueue = ref([])

const btDiffs = ref(['Easy', 'Medium', 'Hard'])
const qbDiffs = ref(['Easy', 'Medium', 'Hard'])

const showBtHints = ref(false)
const showQbHints = ref(false)"""
content = content.replace(old_queue_state, new_queue_state)

# 4. toggleDiff and toggleType
old_toggle_diff = """const toggleDiff = (type, diffStr) => {
  let targetRef;
  if (type === 'bt') targetRef = btDiffs;
  if (type === 'qbNew') targetRef = qbNewDiffs;
  if (type === 'qbRevise') targetRef = qbReviseDiffs;

  const index = targetRef.value.indexOf(diffStr);
  if (index > -1) {
    if (targetRef.value.length > 1) {
      targetRef.value.splice(index, 1);
    }
  } else {
    targetRef.value.push(diffStr);
  }
  refreshQueue();
}"""

new_toggle_diff = """const toggleDiff = (type, diffStr) => {
  let targetRef;
  if (type === 'bt') targetRef = btDiffs;
  if (type === 'qb') targetRef = qbDiffs;

  const index = targetRef.value.indexOf(diffStr);
  if (index > -1) {
    if (targetRef.value.length > 1) {
      targetRef.value.splice(index, 1);
    }
  } else {
    targetRef.value.push(diffStr);
  }
  refreshQueue();
}

const toggleType = (type) => {
  const index = qbTypes.value.indexOf(type);
  if (index > -1) {
    if (qbTypes.value.length > 1) {
      qbTypes.value.splice(index, 1);
    }
  } else {
    qbTypes.value.push(type);
  }
  refreshQueue();
}"""
content = content.replace(old_toggle_diff, new_toggle_diff)

# 5. refreshQueue logic
old_refresh = """  // 2. Refresh QB Queues
  const qbPool = questions.value.filter(q => 
    (q.tags && q.tags.includes('Question Bank')) || 
    (q.tags && q.tags.includes('BT Assignment'))
  );
  
  let revisedPool = qbPool.filter(q => {
    return state[q.id] && state[q.id].review_count > 0;
  });
  revisedPool = applyDifficultyFilter(revisedPool, qbReviseDiffs.value);
  activeQbReviseQueue.value = allocateQueue(
    revisedPool,
    activeQbTabs.value,
    qbReviseCount.value,
    qbTabs,
    ['Starred']
  );

  let newPool = qbPool.filter(q => {
    const isBt = q.tags && q.tags.includes('BT Assignment');
    return (!state[q.id] || state[q.id].review_count === 0) && !isBt;
  });
  newPool = applyDifficultyFilter(newPool, qbNewDiffs.value);
  activeQbNewQueue.value = allocateQueue(
    newPool,
    activeQbTabs.value,
    qbNewCount.value,
    qbTabs,
    ['Starred']
  );

  // Clear history when refreshing queues
  btHistory.value = []
  qbReviseHistory.value = []
  qbNewHistory.value = []
}"""

new_refresh = """  // 2. Refresh QB Queues
  const qbPool = questions.value.filter(q => 
    (q.tags && q.tags.includes('Question Bank')) || 
    (q.tags && q.tags.includes('BT Assignment'))
  );
  
  let newCount = 0;
  let reviseCount = 0;
  if (qbTypes.value.includes('New') && qbTypes.value.includes('Revise')) {
    newCount = Math.ceil(qbPracticeCount.value / 2);
    reviseCount = Math.floor(qbPracticeCount.value / 2);
  } else if (qbTypes.value.includes('New')) {
    newCount = qbPracticeCount.value;
  } else if (qbTypes.value.includes('Revise')) {
    reviseCount = qbPracticeCount.value;
  }

  let finalQueue = [];

  if (newCount > 0) {
    let newPool = qbPool.filter(q => {
      const isBt = q.tags && q.tags.includes('BT Assignment');
      return (!state[q.id] || state[q.id].review_count === 0) && !isBt;
    });
    newPool = applyDifficultyFilter(newPool, qbDiffs.value);
    const newQueue = allocateQueue(
      newPool,
      activeQbTabs.value,
      newCount,
      qbTabs,
      ['Starred']
    );
    finalQueue.push(...newQueue);
  }

  if (reviseCount > 0) {
    let revisedPool = qbPool.filter(q => {
      return state[q.id] && state[q.id].review_count > 0;
    });
    revisedPool = applyDifficultyFilter(revisedPool, qbDiffs.value);
    const reviseQueue = allocateQueue(
      revisedPool,
      activeQbTabs.value,
      reviseCount,
      qbTabs,
      ['Starred']
    );
    finalQueue.push(...reviseQueue);
  }

  activeQbQueue.value = finalQueue;

  // Clear history when refreshing queues
  btHistory.value = []
  qbHistory.value = []
}"""
content = content.replace(old_refresh, new_refresh)

# 6. undoReview
old_undo = """const undoReview = (queueType) => {
  let item = null;
  if (queueType === 'bt' && btHistory.value.length) {
    item = btHistory.value.pop();
    activeBtQueue.value.unshift(item.questionObj);
  } else if (queueType === 'qbRevise' && qbReviseHistory.value.length) {
    item = qbReviseHistory.value.pop();
    activeQbReviseQueue.value.unshift(item.questionObj);
  } else if (queueType === 'qbNew' && qbNewHistory.value.length) {
    item = qbNewHistory.value.pop();
    activeQbNewQueue.value.unshift(item.questionObj);
  }"""

new_undo = """const undoReview = (queueType) => {
  let item = null;
  if (queueType === 'bt' && btHistory.value.length) {
    item = btHistory.value.pop();
    activeBtQueue.value.unshift(item.questionObj);
  } else if (queueType === 'qb' && qbHistory.value.length) {
    item = qbHistory.value.pop();
    activeQbQueue.value.unshift(item.questionObj);
  }"""
content = content.replace(old_undo, new_undo)

# 7. handleReview
old_handle = """  // Find and remove from QB Revise Queue
  const qbRevIdx = activeQbReviseQueue.value.findIndex(q => q.id === qid);
  if (qbRevIdx !== -1) {
    qObj = qObj || activeQbReviseQueue.value[qbRevIdx];
    activeQbReviseQueue.value.splice(qbRevIdx, 1);
  }

  // Find and remove from QB New Queue
  const qbNewIdx = activeQbNewQueue.value.findIndex(q => q.id === qid);
  if (qbNewIdx !== -1) {
    qObj = qObj || activeQbNewQueue.value[qbNewIdx];
    activeQbNewQueue.value.splice(qbNewIdx, 1);
  }

  // Push to the correct history stack based on where the user actually clicked
  if (qObj) {
    const historyItem = { questionObj: qObj, oldRecord, rating, isNew };
    if (queueName === 'bt') {
      btHistory.value.push(historyItem);
    } else if (queueName === 'qbRevise') {
      qbReviseHistory.value.push(historyItem);
    } else if (queueName === 'qbNew') {
      qbNewHistory.value.push(historyItem);
    } else {
      // Fallback in case queueName wasn't provided for some reason
      if (btIdx !== -1) btHistory.value.push(historyItem);
      else if (qbRevIdx !== -1) qbReviseHistory.value.push(historyItem);
      else if (qbNewIdx !== -1) qbNewHistory.value.push(historyItem);
    }
  }"""

new_handle = """  // Find and remove from QB Queue
  const qbIdx = activeQbQueue.value.findIndex(q => q.id === qid);
  if (qbIdx !== -1) {
    qObj = qObj || activeQbQueue.value[qbIdx];
    activeQbQueue.value.splice(qbIdx, 1);
  }

  // Push to the correct history stack based on where the user actually clicked
  if (qObj) {
    const historyItem = { questionObj: qObj, oldRecord, rating, isNew };
    if (queueName === 'bt') {
      btHistory.value.push(historyItem);
    } else if (queueName === 'qb') {
      qbHistory.value.push(historyItem);
    } else {
      // Fallback in case queueName wasn't provided for some reason
      if (btIdx !== -1) btHistory.value.push(historyItem);
      else if (qbIdx !== -1) qbHistory.value.push(historyItem);
    }
  }"""
content = content.replace(old_handle, new_handle)

with open('src/App.vue', 'w') as f:
    f.write(content)

print("Refactoring complete.")
