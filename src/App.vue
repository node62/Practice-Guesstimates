<template>
  <!-- Sliding Sidebar Overlay -->
  <div class="sidebar-overlay" v-if="isSidebarOpen" @click="isSidebarOpen = false"></div>

  <!-- Sliding Sidebar -->
  <aside class="slide-menu" :class="{ 'is-open': isSidebarOpen }">
    <div class="slide-menu-header">
      <h2>Menu</h2>
      <button class="close-btn" @click="isSidebarOpen = false">&times;</button>
    </div>
    <nav class="slide-menu-nav">
      <a href="#" class="active">SQL</a>
    </nav>
    <div class="slide-menu-footer" style="display: flex; flex-direction: column; gap: 1rem;">
      <div style="display: flex; align-items: center; justify-content: space-between; color: var(--text-main); font-size: 0.9rem;">
        Skip questions forward by:
        <input type="number" v-model="skipOffset" min="1" max="50" class="practice-count-input" style="width: 50px;" />
      </div>
      <div style="display: flex; align-items: center; justify-content: space-between; color: var(--text-main); font-size: 0.9rem;">
        Timer Warning (min):
        <input type="number" v-model="timerWarningMin" min="1" max="60" class="practice-count-input" style="width: 50px;" />
      </div>
      <div style="display: flex; align-items: center; justify-content: space-between; color: var(--text-main); font-size: 0.9rem;">
        Timer Danger (min):
        <input type="number" v-model="timerDangerMin" min="1" max="60" class="practice-count-input" style="width: 50px;" />
      </div>
      <div style="display: flex; align-items: center; justify-content: space-between; color: var(--text-main); font-size: 0.9rem;">
        Hide Paid Questions
        <label class="toggle-switch">
          <input type="checkbox" v-model="hidePaidQuestions" />
          <span class="toggle-slider"></span>
        </label>
      </div>
      <div style="display: flex; align-items: center; justify-content: space-between; color: var(--text-main); font-size: 0.9rem;">
        Auto Daily Backup
        <label class="toggle-switch">
          <input type="checkbox" v-model="autoBackupMode" />
          <span class="toggle-slider"></span>
        </label>
      </div>
      <button class="reset-btn" @click="resetProgress">Reset All Progress</button>
    </div>
  </aside>

  <div class="app-container">
    <header class="site-header" style="display: flex; justify-content: space-between; align-items: center;">
      <div style="display: flex; align-items: center; gap: 1rem;">
        <button class="hamburger-btn" @click="isSidebarOpen = true">
          <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>
        </button>
        <h1>Practice <span class="color-yellow">SQL</span></h1>
        
        <div style="display: flex; gap: 0.5rem; margin-left: 2rem;">
          <button class="icon-text-btn" style="width: auto; padding: 0.2rem 0.6rem; border-color: var(--border-color); color: var(--text-muted);" @click="saveProgress">
            <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 0.3rem;"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"></path><polyline points="17 21 17 13 7 13 7 21"></polyline><polyline points="7 3 7 8 15 8"></polyline></svg>
            Save Progress
          </button>
          <button class="icon-text-btn" style="width: auto; padding: 0.2rem 0.6rem; border-color: var(--border-color); color: var(--text-muted);" @click="triggerLoad">
            <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 0.3rem;"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>
            Load
          </button>
          <input type="file" ref="fileInput" @change="loadProgress" accept=".json" style="display: none;" />
        </div>
      </div>
    </header>

    <div class="dashboard-view" v-show="currentView === 'home'">
      <div class="top-dashboard" style="margin-bottom: 2rem;">
      <div class="dashboard-left">
        <div class="stats-card">
          <div class="stats-main"><span class="color-pink">{{ todayStats.total }}</span> questions</div>
          <div class="stats-sub">TODAY</div>
          <div class="stats-breakdown">
            <span>• {{ todayStats.btRevised }} bt revised</span>
            <span>• {{ todayStats.qbRevised }} qbank revised</span>
            <span>• {{ todayStats.qbNew }} qbank new</span>
          </div>
          <div class="timer-manual-controls" style="margin-top: 1rem; display: flex; flex-direction: column; gap: 8px;">
            <button @click="openTimerWindow" style="background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.15); border-radius: 6px; color: #fff; padding: 8px 12px; cursor: pointer; text-align: left; display: flex; justify-content: space-between; align-items: center; font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; transition: background 0.2s;">
              <span>Start timer</span>
              <span>▶</span>
            </button>
          </div>
        </div>
      </div>

      <div class="dashboard-right">
        <HeatMap />
      </div>
    </div>

    <main class="content" v-if="!loading">
      <!-- BT Assignments Section -->
      <section class="assignment-section bt-section" :class="{ 'collapsed': !isBtSectionOpen }">
        <div class="section-sidebar">
          <div class="sidebar-title toggle-title" @click="isBtSectionOpen = !isBtSectionOpen">
            <svg v-if="!isBtSectionOpen" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
            BT Assignments
          </div>
          <div class="sidebar-tabs">
            <div 
              v-for="tab in btTabs" 
              :key="tab"
              class="sidebar-tab-row"
              :class="{ active: activeBtTabs.includes(tab) }"
            >
              <div class="tab-info" @click.stop="openDatabase(tab)" title="Open Database View">
                <span class="tab-name">{{ formatBucketName(tab) }}</span>
                <span class="tab-progress" v-if="tab === 'BT Starred' && bucketStats[tab]">{{ bucketStats[tab].total }}</span>
              </div>
              
            </div>
          </div>
        </div>
        <div class="section-main">
          <div class="main-header" style="justify-content: space-between;">
            <div class="main-title">
              Practice
              <input type="number" v-model="btPracticeCount" min="1" max="50" class="practice-count-input"  /> 
              Questions
            </div>
            <button class="refresh-btn" :class="{ 'glow': btNeedsRefresh }" @click="refreshQueue">
              <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>
              Refresh
            </button>
          </div>
          <div class="main-header" style="margin-top: 0.5rem; justify-content: flex-start;">
            <div style="display: flex; gap: 0.5rem; align-items: center; margin-right: 1rem;">
              <div class="segmented-control">
                <button class="seg-btn" :class="{ active: btDiffs.includes('Easy') }" @click="toggleDiff('bt', 'Easy')">Easy</button>
                <button class="seg-btn" :class="{ active: btDiffs.includes('Medium') }" @click="toggleDiff('bt', 'Medium')">Med</button>
                <button class="seg-btn" :class="{ active: btDiffs.includes('Hard') }" @click="toggleDiff('bt', 'Hard')">Hard</button>
              </div>
              <div class="segmented-control">
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('BT4') }" @click="toggleBtPlatform('BT4')">BT4</button>
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('BT3') }" @click="toggleBtPlatform('BT3')">BT3</button>
                <button class="seg-btn" :class="{ active: activeBtTabs.includes('BT1') }" @click="toggleBtPlatform('BT1')">BT1</button>
              </div>
            </div>
            <div style="display: flex; gap: 0.5rem; align-items: center; flex: 1; justify-content: flex-end;">
              <button class="icon-btn" @click="undoReview('bt')" title="Undo Last Review" v-if="btHistory.length">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7v6h6"></path><path d="M21 17a9 9 0 0 0-9-9 9 9 0 0 0-6 2.3L3 13"></path></svg>
              </button>
              <label class="hints-toggle"><input type="checkbox" v-model="showBtHints" /> Show Hints</label>
            </div>
          </div>
          <div class="question-list">
            <QuestionCard 
              v-for="question in activeBtQueue" 
              :key="question.id" 
              :question="question" 
              :show-global-hints="showBtHints"
              queue-name="bt"
              @skip="skipQuestion"
            />
            <div v-if="activeBtQueue.length === 0" class="empty-state">No questions found. Select a bucket and refresh.</div>
          </div>
        </div>
      </section>

      <!-- Question Bank Section -->
      <section class="assignment-section qb-section" :class="{ 'collapsed': !isQbSectionOpen }">
        <div class="section-sidebar">
          <div class="sidebar-title toggle-title" @click="isQbSectionOpen = !isQbSectionOpen">
            <svg v-if="!isQbSectionOpen" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
            Question Bank
          </div>
          <div class="sidebar-tabs">
            <div 
              v-for="tab in qbTabs" 
              :key="tab"
              class="sidebar-tab-row"
              :class="[{ active: activeQbTabs.includes(tab) }, 'tab-' + tab.toLowerCase()]"
            >
              <div class="tab-info" @click.stop="openDatabase(tab)" title="Open Database View">
                <span class="tab-name">{{ formatBucketName(tab) }}</span>
                <span class="tab-progress" v-if="bucketStats[tab]">
                  <template v-if="tab === 'Starred'">{{ bucketStats[tab].total }}</template>
                  <template v-else>{{ bucketStats[tab].done }} / {{ bucketStats[tab].total }}</template>
                </span>
              </div>
              
            </div>
          </div>
        </div>
        <div class="section-main">
          <!-- Unified Practice Section -->
          <div class="qb-subsection">
            <div class="main-header" style="justify-content: space-between;">
              <div class="main-title">
                Practice 
                <input type="number" v-model="qbPracticeCount" min="1" max="50" class="practice-count-input"  /> 
                Questions
              </div>
              <button class="refresh-btn" :class="{ 'glow': qbNeedsRefresh }" @click="refreshQueue">
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>
                Refresh
              </button>
            </div>
            <div class="main-header" style="margin-top: 0.5rem; justify-content: flex-start;">
              <div class="segmented-control type-control" style="margin-right: 1rem;">
                <button class="seg-btn" :class="{ active: qbTypes.includes('New') }" @click="toggleType('New')">New</button>
                <button class="seg-btn" :class="{ active: qbTypes.includes('Revise') }" @click="toggleType('Revise')">Revise</button>
              </div>
              <div style="display: flex; gap: 0.5rem; align-items: center;">
                <div class="segmented-control">
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Easy') }" @click="toggleDiff('qb', 'Easy')">Easy</button>
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Medium') }" @click="toggleDiff('qb', 'Medium')">Med</button>
                  <button class="seg-btn" :class="{ active: qbDiffs.includes('Hard') }" @click="toggleDiff('qb', 'Hard')">Hard</button>
                </div>
                <div class="segmented-control">
                  <button class="seg-btn" :class="{ active: activeQbTabs.includes('leetcode-sql-50') }" @click="toggleQbPlatform('LC')">LC</button>
                  <button class="seg-btn" :class="{ active: activeQbTabs.includes('data-lemur') }" @click="toggleQbPlatform('DL')">DL</button>
                  <button class="seg-btn" :class="{ active: activeQbTabs.includes('hackerrank') }" @click="toggleQbPlatform('HR')">HR</button>
                  <button class="seg-btn" :class="{ active: activeQbTabs.includes('stratascratch') }" @click="toggleQbPlatform('SS')">SS</button>
                </div>
              </div>
              <div style="display: flex; gap: 0.5rem; align-items: center; flex: 1; justify-content: flex-end;">
                <button class="icon-btn" @click="undoReview('qb')" title="Undo Last Review" v-if="qbHistory.length">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7v6h6"></path><path d="M21 17a9 9 0 0 0-9-9 9 9 0 0 0-6 2.3L3 13"></path></svg>
                </button>
                <label class="hints-toggle"><input type="checkbox" v-model="showQbHints" /> Show Hints</label>
              </div>
            </div>
            <div class="question-list" style="margin-top: 1rem;">
              <QuestionCard 
                v-for="question in activeQbQueue" 
                :key="question.id" 
                :question="question" 
                :show-global-hints="showQbHints"
                queue-name="qb"
                @skip="skipQuestion"
              />
              <div v-if="activeQbQueue.length === 0" class="empty-state">No questions found matching your criteria.</div>
            </div>
          </div>
        </div>
      </section>
    </main>
    </div>

    <DatabaseView 
      v-if="currentView === 'database' && !loading" 
      :bucket="activeDatabaseBucket" 
      :questions="activeQuestions" 
      @close="currentView = 'home'" 
    />

    <div v-if="loading" class="loading">Loading data...</div>
  </div>

</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import QuestionCard from './components/QuestionCard.vue'
import HeatMap from './components/HeatMap.vue'
import DatabaseView from './components/DatabaseView.vue'
import { getSRSState, getTodayStats, allocateQueue, undoReviewState, migrateMarkAllBtAsDone } from './services/srs'
import questionsData from '../public/data.json'

const fileInput = ref(null);

const saveProgress = () => {
  const exportData = {};
  for (let i = 0; i < localStorage.length; i++) {
    const key = localStorage.key(i);
    exportData[key] = localStorage.getItem(key);
  }
  if (Object.keys(exportData).length === 0) return alert("No progress found to save!");
  
  const blob = new Blob([JSON.stringify(exportData)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `sql-srs-progress-${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  URL.revokeObjectURL(url);
};

const loadProgress = (event) => {
  const file = event.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = (e) => {
    try {
      const json = JSON.parse(e.target.result);
      if (typeof json !== 'object') throw new Error("Invalid JSON structure");
      
      for (const key in json) {
        localStorage.setItem(key, json[key]);
      }
      
      alert("Progress loaded successfully! Reloading page...");
      window.location.reload();
    } catch (err) {
      alert("Failed to load progress file. Make sure it's a valid JSON file.");
      console.error(err);
    }
  };
  reader.readAsText(file);
};

const triggerLoad = () => {
  if (fileInput.value) fileInput.value.click();
};

const questions = ref([])

const activeQuestions = computed(() => {
  if (hidePaidQuestions.value) {
    return questions.value.filter(q => !q.isPaid)
  }
  return questions.value
})
const loading = ref(true)

const getStored = (key, defaultVal) => {
  const val = localStorage.getItem(key);
  if (val !== null) {
    try { return JSON.parse(val); } catch(e) { return val; }
  }
  return defaultVal;
};

const todayStats = ref({ total: 0, qbNew: 0, qbRevised: 0, btRevised: 0 })
const isSidebarOpen = ref(false)

const showBtHints = ref(getStored('sql-srs-showBtHints', false))
const showQbHints = ref(getStored('sql-srs-showQbHints', false))

const isBtSectionOpen = ref(getStored('sql-srs-isBtSectionOpen', true))
const isQbSectionOpen = ref(getStored('sql-srs-isQbSectionOpen', true))

const btHistory = ref([])
const qbHistory = ref([])

const btDiffs = ref(getStored('sql-srs-btDiffs', ['Easy', 'Medium', 'Hard']))
const qbDiffs = ref(getStored('sql-srs-qbDiffs', ['Easy', 'Medium', 'Hard']))

const currentView = ref('home')
const activeDatabaseBucket = ref(null)

const openDatabase = (bucket) => {
  activeDatabaseBucket.value = bucket
  currentView.value = 'database'
  isSidebarOpen.value = false
}

const resetProgress = () => {
  if (confirm("Are you sure you want to reset ALL your spaced repetition progress? This cannot be undone.")) {
    localStorage.removeItem('srs_state')
    localStorage.removeItem('srs_daily_stats')
    window.location.reload()
  }
}

const btTabs = ['BT Starred', 'BT4', 'BT3', 'BT1']
const qbTabs = ['Starred', 'leetcode-sql-50', 'data-lemur', 'hackerrank', 'stratascratch', 'Miscellaneous']

const savedBtTabs = localStorage.getItem('activeBtTabs')
const activeBtTabs = ref(savedBtTabs ? JSON.parse(savedBtTabs) : ['BT4'])

const savedQbTabs = localStorage.getItem('activeQbTabs')
const activeQbTabs = ref(savedQbTabs ? JSON.parse(savedQbTabs) : ['leetcode-sql-50', 'data-lemur', 'hackerrank', 'stratascratch'])

watch(activeBtTabs, (newVal) => {
  localStorage.setItem('activeBtTabs', JSON.stringify(newVal))
})

watch(activeQbTabs, (newVal) => {
  localStorage.setItem('activeQbTabs', JSON.stringify(newVal))
})



const bucketStats = ref({})

const formatBucketName = (bucket) => {
  if (bucket === 'leetcode-sql-50') return 'SQL 50'
  if (bucket === 'data-lemur') return 'DataLemur'
  if (bucket === 'hackerrank') return 'HackerRank'
  if (bucket === 'stratascratch') return 'StrataScratch'
  if (bucket === 'BT Starred') return 'Starred'
  return bucket
}

const updateBucketStats = () => {
  const stats = {}
  const state = getSRSState()
  const allTabs = [...btTabs, ...qbTabs]
  
  for (const tab of allTabs) {
    let pool = activeQuestions.value
    if (tab === 'Starred') {
      pool = pool.filter(q => state[q.id]?.starred && (!q.tags?.includes('BT Assignment')))
    } else if (tab === 'BT Starred') {
      pool = pool.filter(q => state[q.id]?.starred && q.tags?.includes('BT Assignment'))
    } else if (tab === 'Miscellaneous') {
      pool = pool.filter(q => q.tags && !q.tags.includes('leetcode-sql-50') && !q.tags.includes('data-lemur') && !q.tags.includes('hackerrank') && !q.tags.some(t => t.toLowerCase() === 'stratascratch') && q.tags.includes('Question Bank'))
    } else {
      pool = pool.filter(q => q.tags && q.tags.some(t => t.toLowerCase() === tab.toLowerCase()))
    }
    
    let done = 0
    for (const q of pool) {
      if (state[q.id] && state[q.id].review_count > 0) done++
    }
    stats[tab] = { done, total: pool.length }
  }
  bucketStats.value = stats
}

const btPracticeCount = ref(getStored('sql-srs-btPracticeCount', 5))
const qbPracticeCount = ref(getStored('sql-srs-qbPracticeCount', 5))
const qbTypes = ref(getStored('sql-srs-qbTypes', ['New', 'Revise']))

const appliedBtFilters = ref({ count: 5, diffs: ['Easy', 'Medium', 'Hard'], tabs: ['BT4'] });
const appliedQbFilters = ref({ count: 5, types: ['New', 'Revise'], diffs: ['Easy', 'Medium', 'Hard'], tabs: ['leetcode-sql-50', 'data-lemur', 'hackerrank', 'stratascratch'] });

const arraysEqual = (a, b) => {
  if (a.length !== b.length) return false;
  const sortedA = [...a].sort();
  const sortedB = [...b].sort();
  return sortedA.every((val, index) => val === sortedB[index]);
};

const btNeedsRefresh = computed(() => {
  const a = appliedBtFilters.value;
  return String(a.count) !== String(btPracticeCount.value) ||
         !arraysEqual(a.diffs, btDiffs.value) ||
         !arraysEqual(a.tabs, activeBtTabs.value);
});

const qbNeedsRefresh = computed(() => {
  const a = appliedQbFilters.value;
  return String(a.count) !== String(qbPracticeCount.value) ||
         !arraysEqual(a.types, qbTypes.value) ||
         !arraysEqual(a.diffs, qbDiffs.value) ||
         !arraysEqual(a.tabs, activeQbTabs.value);
});


const skipOffset = ref(parseInt(localStorage.getItem('sql-srs-skip-offset')) || 5);

watch(skipOffset, (newVal) => {
  localStorage.setItem('sql-srs-skip-offset', newVal);
});

// --- Global Settings ---
const autoBackupMode = ref(localStorage.getItem('sql-srs-auto-backup') === 'true')
const hidePaidQuestions = ref(localStorage.getItem('sql-srs-hide-paid') !== 'false')

watch(hidePaidQuestions, (val) => {
  localStorage.setItem('sql-srs-hide-paid', val)
  refreshQueue()
  updateBucketStats()
  todayStats.value = getTodayStats(activeQuestions.value)
})

const timerWarningMin = ref(parseInt(localStorage.getItem('sql-srs-timerWarningMin')) || 5);
const timerDangerMin = ref(parseInt(localStorage.getItem('sql-srs-timerDangerMin')) || 10);

watch(autoBackupMode, (v) => localStorage.setItem('sql-srs-autoBackupMode', JSON.stringify(v)));
watch(timerWarningMin, (v) => localStorage.setItem('sql-srs-timerWarningMin', v));
watch(timerDangerMin, (v) => localStorage.setItem('sql-srs-timerDangerMin', v));
let pipWindow = null;
let timerSeconds = 0;
let timerInterval = null;
let isPaused = false;
let timeDisplay = null;
let pauseBtn = null;

const formatTime = (s) => String(Math.floor(s/60)).padStart(2,'0') + ':' + String(s%60).padStart(2,'0');

const updateTimerDisplay = () => {
  if (!timeDisplay) return;
  timeDisplay.textContent = formatTime(timerSeconds);
  
  if (isPaused) {
    timeDisplay.style.color = '#00ffff'; // cyan
  } else if (timerSeconds >= timerDangerMin.value * 60) {
    timeDisplay.style.color = '#ff4444'; // red
  } else if (timerSeconds >= timerWarningMin.value * 60) {
    timeDisplay.style.color = '#ffdd44'; // yellow
  } else {
    timeDisplay.style.color = '#ffffff'; // white
  }
};

const resetTimer = () => {
  timerSeconds = 0;
  updateTimerDisplay();
};

const openTimerWindow = async () => {
  if (!('documentPictureInPicture' in window)) {
    alert("Timer mode requires a Chromium-based browser (Chrome/Edge/Brave).");
    timerMode.value = false;
    return;
  }
  if (pipWindow) return;

  try {
    pipWindow = await window.documentPictureInPicture.requestWindow({ width: 220, height: 70 });

    pipWindow.addEventListener("pagehide", () => {
      clearInterval(timerInterval);
      timerInterval = null;
      pipWindow = null;
      timerMode.value = false;
    });
    
    pipWindow.addEventListener('focus', checkFocus);
    pipWindow.addEventListener('blur', checkFocus);

    const doc = pipWindow.document;
    doc.title = "Timer";
    
    const style = doc.createElement('style');
    style.textContent = `
      @import url("https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap");
      * { margin: 0; padding: 0; box-sizing: border-box; }
      body { background: #0e0e0e; color: #fff; font-family: "JetBrains Mono", monospace; display: flex; align-items: center; justify-content: center; height: 100vh; gap: 12px; user-select: none; overflow: hidden; }
      .time { font-size: 2rem; font-weight: 700; letter-spacing: 2px; min-width: 80px; text-align: center; }
      .controls { display: flex; gap: 6px; }
      button { background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12); border-radius: 6px; color: #aaa; cursor: pointer; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-size: 14px; transition: all 0.15s; }
      button:hover { background: rgba(255,255,255,0.14); color: #fff; }
      .close:hover { background: rgba(248,81,73,0.2); color: #f85149; border-color: rgba(248,81,73,0.3); }
    `;
    doc.head.append(style);

    timeDisplay = doc.createElement('div');
    timeDisplay.className = 'time';
    timeDisplay.textContent = '00:00';

    const controls = doc.createElement('div');
    controls.className = 'controls';

    pauseBtn = doc.createElement('button');
    pauseBtn.textContent = '⏸';
    pauseBtn.title = 'Pause/Resume';
    pauseBtn.onclick = () => {
      isPaused = !isPaused;
      pauseBtn.textContent = isPaused ? '▶' : '⏸';
      updateTimerDisplay();
    };

    const restartBtn = doc.createElement('button');
    restartBtn.textContent = '↺';
    restartBtn.title = 'Restart';
    restartBtn.onclick = resetTimer;

    const closeBtn = doc.createElement('button');
    closeBtn.className = 'close';
    closeBtn.textContent = '✕';
    closeBtn.title = 'Close';
    closeBtn.onclick = () => pipWindow.close();

    controls.append(pauseBtn, restartBtn, closeBtn);
    doc.body.append(timeDisplay, controls);

    resetTimer();
    timerInterval = setInterval(() => {
      if (!isPaused) {
        timerSeconds++;
        updateTimerDisplay();
      }
    }, 1000);
  } catch (err) {
    console.error(err);
    alert("Failed to open floating timer. Make sure you are using Chrome/Edge.");
  }
};

onMounted(() => {
  // Auto daily backup
  if (autoBackupMode.value) {
    const d = new Date();
    const todayStr = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    const lastBackup = localStorage.getItem('sql-srs-last-backup-date');
    
    if (lastBackup !== todayStr) {
      // Slight delay to ensure everything is loaded before downloading
      setTimeout(() => {
        saveProgress();
        localStorage.setItem('sql-srs-last-backup-date', todayStr);
      }, 1000);
    }
  }

  window.addEventListener('blur', checkFocus);
  window.addEventListener('focus', checkFocus);
});

const checkFocus = () => {
  if (!pipWindow) return;
  // Give the OS a tiny delay to settle focus changes
  setTimeout(() => {
    const mainFocused = document.hasFocus();
    const pipFocused = pipWindow && pipWindow.document.hasFocus();

    if (mainFocused || pipFocused) {
      // User is on the SRS site or interacting with the timer
      if (!isPaused) {
        isPaused = true;
        if (pauseBtn) pauseBtn.textContent = '▶';
        updateTimerDisplay();
      }
    } else {
      // User is completely away from the SRS app (e.g. on LeetCode)
      if (isPaused) {
        isPaused = false;
        if (pauseBtn) pauseBtn.textContent = '⏸';
        updateTimerDisplay();
      }
    }
  }, 100);
};

// Listen for question link clicks globally
const handleLinkClick = async (e) => {
  const link = e.target.closest('.question-title-link');
  if (!link) return;
  
  if (pipWindow) {
    resetTimer();
  }
};

const skipQuestion = (payload) => {
  const { queueName, question } = payload;
  let queueRef = queueName === 'bt' ? activeBtQueue : activeQbQueue;
  const index = queueRef.value.findIndex(q => q.id === question.id);
  if (index > -1) {
    const [removed] = queueRef.value.splice(index, 1);
    const newIndex = Math.min(index + skipOffset.value, queueRef.value.length);
    queueRef.value.splice(newIndex, 0, removed);
    localStorage.setItem('sql-srs-bt-queue', JSON.stringify(activeBtQueue.value));
    localStorage.setItem('sql-srs-qb-queue', JSON.stringify(activeQbQueue.value));
  }
};

const activeBtQueue = ref([])
const activeQbQueue = ref([])

const applyDifficultyFilter = (pool, diffsArray) => {
  if (diffsArray.length === 3) return pool;
  return pool.filter(q => {
    const d = q.difficulty ? q.difficulty.toLowerCase() : 'null';
    return diffsArray.some(filter => d === filter.toLowerCase());
  });
}


const platformMap = {
  'LC': 'leetcode-sql-50',
  'DL': 'data-lemur',
  'HR': 'hackerrank',
  'SS': 'stratascratch'
};

const toggleQbPlatform = (abbr) => {
  const tab = platformMap[abbr];
  const index = activeQbTabs.value.indexOf(tab);
  if (index > -1) {
    if (activeQbTabs.value.length > 1) activeQbTabs.value.splice(index, 1);
  } else {
    activeQbTabs.value.push(tab);
  }
  localStorage.setItem('sql-srs-qb-tabs', JSON.stringify(activeQbTabs.value));
  
}

const toggleBtPlatform = (tab) => {
  const index = activeBtTabs.value.indexOf(tab);
  if (index > -1) {
    if (activeBtTabs.value.length > 1) activeBtTabs.value.splice(index, 1);
  } else {
    activeBtTabs.value.push(tab);
  }
  localStorage.setItem('sql-srs-bt-tabs', JSON.stringify(activeBtTabs.value));
  
}

const toggleDiff = (type, diffStr) => {
  let targetRef;
  if (type === 'bt') {
    targetRef = btDiffs;
    
  }
  if (type === 'qb') {
    targetRef = qbDiffs;
    
  }

  const index = targetRef.value.indexOf(diffStr);
  if (index > -1) {
    if (targetRef.value.length > 1) {
      targetRef.value.splice(index, 1);
    }
  } else {
    targetRef.value.push(diffStr);
  }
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
  
}

const refreshQueue = () => {
  if (!activeQuestions.value.length) return;
  appliedBtFilters.value = { count: btPracticeCount.value, diffs: [...btDiffs.value], tabs: [...activeBtTabs.value] };
  appliedQbFilters.value = { count: qbPracticeCount.value, types: [...qbTypes.value], diffs: [...qbDiffs.value], tabs: [...activeQbTabs.value] };
  
  const state = getSRSState()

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

  // 2. Refresh QB Queues
  const qbPool = activeQuestions.value.filter(q => 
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

  const dRefresh = new Date();
  const refreshDateStr = dRefresh.getFullYear() + '-' + String(dRefresh.getMonth() + 1).padStart(2, '0') + '-' + String(dRefresh.getDate()).padStart(2, '0');
  localStorage.setItem('sql-srs-queue-date', refreshDateStr);
  localStorage.setItem('sql-srs-bt-queue', JSON.stringify(activeBtQueue.value));
  localStorage.setItem('sql-srs-qb-queue', JSON.stringify(activeQbQueue.value));
  localStorage.setItem('sql-srs-applied-bt', JSON.stringify(appliedBtFilters.value));
  localStorage.setItem('sql-srs-applied-qb', JSON.stringify(appliedQbFilters.value));
}

const undoReview = (queueType) => {
  let item = null;
  if (queueType === 'bt' && btHistory.value.length) {
    item = btHistory.value.pop();
    activeBtQueue.value.unshift(item.questionObj);
  } else if (queueType === 'qb' && qbHistory.value.length) {
    item = qbHistory.value.pop();
    activeQbQueue.value.unshift(item.questionObj);
  }

  if (item) {
    undoReviewState(item.questionObj.id, item.oldRecord, item.rating, item.isNew);
    todayStats.value = getTodayStats(activeQuestions.value);
    updateBucketStats();
  }
  localStorage.setItem('sql-srs-bt-queue', JSON.stringify(activeBtQueue.value));
  localStorage.setItem('sql-srs-qb-queue', JSON.stringify(activeQbQueue.value));
}

const handleReview = (e) => {
  const qid = e.detail.questionId;
  const oldRecord = e.detail.oldRecord;
  const rating = e.detail.rating;
  const isNew = e.detail.isNew;
  const queueName = e.detail.queueName;

  let qObj = null;

  // Find and remove from BT Queue
  const btIdx = activeBtQueue.value.findIndex(q => q.id === qid);
  if (btIdx !== -1) {
    qObj = activeBtQueue.value[btIdx];
    activeBtQueue.value.splice(btIdx, 1);
  }

  // Find and remove from QB Queue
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
  }

  todayStats.value = getTodayStats(activeQuestions.value)
  updateBucketStats()
  localStorage.setItem('sql-srs-bt-queue', JSON.stringify(activeBtQueue.value));
  localStorage.setItem('sql-srs-qb-queue', JSON.stringify(activeQbQueue.value));
}

onMounted(async () => {
  try {
    questions.value = questionsData;
    migrateMarkAllBtAsDone(questions.value)
    todayStats.value = getTodayStats(activeQuestions.value)
    updateBucketStats()
    
    const savedDate = localStorage.getItem('sql-srs-queue-date');
    const d = new Date();
    const todayStr = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');

    if (savedDate === todayStr) {
      const btQ = getStored('sql-srs-bt-queue', null);
      if (btQ !== null) {
        activeBtQueue.value = btQ
          .map(q => {
            const fresh = questions.value.find(fq => fq.id === q.id);
            return fresh ? { ...q, ...fresh } : q;
          })
          .filter(q => !hidePaidQuestions.value || !q.isPaid);
      }
      
      const qbQ = getStored('sql-srs-qb-queue', null);
      if (qbQ !== null) {
        activeQbQueue.value = qbQ
          .map(q => {
            const fresh = questions.value.find(fq => fq.id === q.id);
            return fresh ? { ...q, ...fresh } : q;
          })
          .filter(q => !hidePaidQuestions.value || !q.isPaid);
      }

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
    
    window.addEventListener('srs-updated', updateBucketStats)
  } catch (e) {
    console.error("Failed to load questions", e)
  } finally {
    loading.value = false
  }
  window.addEventListener('srs-reviewed', handleReview)
  document.addEventListener('click', handleLinkClick)
})

onUnmounted(() => {
  window.removeEventListener('srs-reviewed', handleReview)
  window.removeEventListener('srs-updated', updateBucketStats)
  document.removeEventListener('click', handleLinkClick)
})
watch(showBtHints, (v) => localStorage.setItem('sql-srs-showBtHints', JSON.stringify(v)));
watch(showQbHints, (v) => localStorage.setItem('sql-srs-showQbHints', JSON.stringify(v)));
watch(isBtSectionOpen, (v) => localStorage.setItem('sql-srs-isBtSectionOpen', JSON.stringify(v)));
watch(isQbSectionOpen, (v) => localStorage.setItem('sql-srs-isQbSectionOpen', JSON.stringify(v)));
watch(btDiffs, (v) => localStorage.setItem('sql-srs-btDiffs', JSON.stringify(v)), {deep: true});
watch(qbDiffs, (v) => localStorage.setItem('sql-srs-qbDiffs', JSON.stringify(v)), {deep: true});
watch(btPracticeCount, (v) => localStorage.setItem('sql-srs-btPracticeCount', JSON.stringify(v)));
watch(qbPracticeCount, (v) => localStorage.setItem('sql-srs-qbPracticeCount', JSON.stringify(v)));
watch(qbTypes, (v) => localStorage.setItem('sql-srs-qbTypes', JSON.stringify(v)), {deep: true});

watch(appliedBtFilters, (v) => localStorage.setItem('sql-srs-applied-bt', JSON.stringify(v)), {deep: true});
watch(appliedQbFilters, (v) => localStorage.setItem('sql-srs-applied-qb', JSON.stringify(v)), {deep: true});

</script>
