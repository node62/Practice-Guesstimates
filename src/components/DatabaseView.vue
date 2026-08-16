<template>
  <div class="database-view">
    <div class="db-header">
      <button class="back-btn" @click="$emit('close')">
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>
        Back to Dashboard
      </button>
      <h2>{{ bucket }} Database</h2>
      
      <div class="db-header-toggles" v-if="selectedIds.length === 0">
        <label class="hints-toggle"><input type="checkbox" v-model="showGlobalHints" /> Show Hints</label>
        <label class="hints-toggle"><input type="checkbox" v-model="showGlobalAnswers" /> Show Answers</label>
      </div>
      <div class="bulk-actions" v-else>
        <span class="bulk-count">{{ selectedIds.length }} selected</span>
        <button class="bulk-btn bulk-btn-1" @click="handleBulkRate('Looked Up')" title="Rate: Looked Up">1</button>
        <button class="bulk-btn bulk-btn-2" @click="handleBulkRate('Hinted')" title="Rate: Hinted">2</button>
        <button class="bulk-btn bulk-btn-3" @click="handleBulkRate('Solved')" title="Rate: Solved">3</button>
        <button class="bulk-btn bulk-btn-4" @click="handleBulkRate('Trivial')" title="Rate: Trivial">4</button>
        <button class="bulk-btn bulk-btn-danger" @click="handleBulkReset" title="Reset Progress">Reset</button>
        <button class="bulk-btn bulk-btn-cancel" @click="selectedIds = []" title="Clear Selection">Cancel</button>
      </div>

      <div class="db-stats">
        <div class="stat-solved">{{ solvedCount }} solved</div>
        <div class="stat-unsolved">{{ unsolvedCount }} unsolved</div>
        <div class="stat-total">{{ sortedQuestions.length }} total questions</div>
      </div>
    </div>

    <div class="table-container">
      <table class="db-table">
        <thead>
          <tr>
            <th class="text-center" style="width: 40px;">
              <input type="checkbox" :checked="isAllSelected" @change="toggleSelectAll" />
            </th>
            <th @click="setSort('sno')" class="sortable text-center" style="width: 60px;">
              S.No
              <span class="sort-icon" v-if="sortKey === 'sno'">{{ sortDir === 'asc' ? '↑' : '↓' }}</span>
            </th>
            <th @click="setSort('name')" class="sortable">
              Question Name
              <span class="sort-icon" v-if="sortKey === 'name'">{{ sortDir === 'asc' ? '↑' : '↓' }}</span>
            </th>
            <th @click="setSort('difficulty')" class="sortable text-center">
              Difficulty
              <span class="sort-icon" v-if="sortKey === 'difficulty'">{{ sortDir === 'asc' ? '↑' : '↓' }}</span>
            </th>
            <th @click="setSort('platform')" class="sortable text-center">
              Platform
              <span class="sort-icon" v-if="sortKey === 'platform'">{{ sortDir === 'asc' ? '↑' : '↓' }}</span>
            </th>
            <th @click="setSort('reviews')" class="sortable text-center">
              Reviews
              <span class="sort-icon" v-if="sortKey === 'reviews'">{{ sortDir === 'asc' ? '↑' : '↓' }}</span>
            </th>
            <th @click="setSort('rating')" class="sortable text-center">
              Last Rating
              <span class="sort-icon" v-if="sortKey === 'rating'">{{ sortDir === 'asc' ? '↑' : '↓' }}</span>
            </th>
            <th @click="setSort('last_review')" class="sortable text-center">
              Last Reviewed
              <span class="sort-icon" v-if="sortKey === 'last_review'">{{ sortDir === 'asc' ? '↑' : '↓' }}</span>
            </th>
          </tr>
        </thead>
        <tbody>
          <template v-for="q in sortedQuestions" :key="q.id">
            <tr class="db-row" :class="{ 'is-selected': selectedIds.includes(q.id) }">
              <td class="text-center">
                <input type="checkbox" :value="q.id" v-model="selectedIds" />
              </td>
              <td class="text-center text-muted">
                {{ q.sno }}
              </td>
              <td>
                <div class="q-name-cell">
                  <div class="q-name-top">
                    <div class="radial-container" :class="{ 'is-open': localRadials[q.id] && reviewMode === 'radial' }">
                      <input type="checkbox" class="expand-checkbox" :checked="localRadials[q.id]" @change="toggleRadial(q.id)" title="Rate Question" />
                      <template v-if="reviewMode === 'radial'">
                        <button class="radial-btn radial-1" @click="rateQuestion(q.id, 'Looked Up')" title="Looked Up">1</button>
                        <button class="radial-btn radial-2" @click="rateQuestion(q.id, 'Hinted')" title="Hinted">2</button>
                        <button class="radial-btn radial-3" @click="rateQuestion(q.id, 'Solved')" title="Solved">3</button>
                        <button class="radial-btn radial-4" @click="rateQuestion(q.id, 'Trivial')" title="Trivial">4</button>
                      </template>
                    </div>
                    <a v-if="q.link" :href="q.link" target="_blank" class="question-link" :style="{ color: q.isPaid ? 'cyan' : '' }">
                      {{ q.name }}
                    </a>
                    <span v-else class="question-title-text no-link">{{ q.name }}</span>
                    <svg v-if="q.starred" class="star-icon" xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="#ffd700" stroke="#ffd700" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
                  </div>
                  <div class="q-name-bottom">
                    <button class="icon-text-btn btn-hint" :class="{ active: localHints[q.id] || showGlobalHints }" @click="localHints[q.id] = !localHints[q.id]" title="Show Hints">H</button>
                    <button class="icon-text-btn btn-answer" :class="{ active: localAnswers[q.id] || showGlobalAnswers }" @click="localAnswers[q.id] = !localAnswers[q.id]" title="Show Answer">A</button>
                  </div>
                </div>
              </td>
              <td class="text-center">
                <span class="tag-difficulty" :class="q.difficulty?.toLowerCase() || 'unknown'">
                  {{ q.difficulty || 'Null' }}
                </span>
              </td>
              <td class="text-center">
                <span class="tag-platform" :class="q.platformTag?.toLowerCase() || 'unknown'" v-if="q.platformTag">
                  {{ formatPlatform(q.platformTag) }}
                </span>
              </td>
              <td class="text-center">
                <span class="review-badge" :class="'level-' + Math.min(q.reviews, 5)" v-if="q.reviews > 0">{{ q.reviews }}</span>
                <span class="review-badge" v-else-if="q.isBt">1</span>
                <span class="review-badge new" v-else>New</span>
              </td>
              <td class="text-center">
                <span class="rating-badge" :class="getRatingClass(q.rating)" v-if="q.rating">
                  {{ q.rating }}
                </span>
                <span class="text-muted" v-else>-</span>
              </td>
              <td class="text-center">
                <span class="text-muted" v-if="q.last_review" style="font-size: 0.8rem">{{ formatDateTime(q.last_review) }}</span>
                <span class="text-muted" v-else>-</span>
              </td>
            </tr>
            
            <!-- Expanded Row -->
            <tr class="db-expanded-row" v-if="localHints[q.id] || showGlobalHints || localAnswers[q.id] || showGlobalAnswers || (localRadials[q.id] && reviewMode === 'inline')">
              <td colspan="8" class="p-0 border-0">
                <div class="row-expanded">
                  <!-- Inline Review Options -->
                  <div class="inline-review-options" v-if="localRadials[q.id] && reviewMode === 'inline'">
                    <button class="inline-btn btn-looked-up" @click="rateQuestion(q.id, 'Looked Up')">1: Looked Up</button>
                    <button class="inline-btn btn-hinted" @click="rateQuestion(q.id, 'Hinted')">2: Hinted</button>
                    <button class="inline-btn btn-solved" @click="rateQuestion(q.id, 'Solved')">3: Solved</button>
                    <button class="inline-btn btn-trivial" @click="rateQuestion(q.id, 'Trivial')">4: Trivial</button>
                  </div>
                  <div class="expanded-content" v-if="(localHints[q.id] || showGlobalHints || (localRadials[q.id] && reviewMode === 'inline')) && q.hint">
                    <p class="hint-text"><strong>Author Hint:</strong> {{ q.hint }}</p>
                  </div>
                  <div class="expanded-content user-input-container">
                    <div class="user-input-col hint-col" v-show="localHints[q.id] || showGlobalHints || (localRadials[q.id] && reviewMode === 'inline')">
                      <textarea 
                        class="user-hint-input" 
                        v-model="userHints[q.id]" 
                        @blur="saveUserHint(q.id)" 
                        placeholder="Write your techniques and hints here..."
                      ></textarea>
                    </div>
                    <div class="user-input-col answer-col" v-show="localAnswers[q.id] || showGlobalAnswers || (localRadials[q.id] && reviewMode === 'inline')">
                      <MarkdownInput 
                        textareaClass="user-answer-input" 
                        v-model="userAnswers[q.id]" 
                        @blur="saveUserAnswer(q.id)" 
                        placeholder="Answer and other notes..."
                      />
                    </div>
                  </div>
                </div>
              </td>
            </tr>
          </template>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, reactive, onUnmounted } from 'vue'
import { getSRSState, submitReview, updateUserHint, updateUserAnswer, submitBulkReview, resetBulkProgress, getReviewMode } from '../services/srs'
import MarkdownInput from './MarkdownInput.vue'

const props = defineProps({
  bucket: {
    type: String,
    required: true
  },
  questions: {
    type: Array,
    required: true
  }
})

const emit = defineEmits(['close'])

const state = ref(getSRSState())
const updateLocalData = () => {
  state.value = getSRSState()
}

const showGlobalHints = ref(false)
const showGlobalAnswers = ref(false)

const selectedIds = ref([])
const localRadials = reactive({})
const reviewMode = ref(getReviewMode())
const localHints = reactive({})
const localAnswers = reactive({})
const userHints = reactive({})
const userAnswers = reactive({})

const saveUserHint = (id) => {
  updateUserHint(id, userHints[id])
}

const saveUserAnswer = (id) => {
  updateUserAnswer(id, userAnswers[id])
}

const rateQuestion = (id, rating) => {
  submitReview(id, rating, props.bucket)
  localRadials[id] = false
}

const toggleRadial = (id) => {
  const current = localRadials[id]
  Object.keys(localRadials).forEach(k => localRadials[k] = false)
  localRadials[id] = !current
  
  if (reviewMode.value === 'inline') {
    localHints[id] = localRadials[id]
    localAnswers[id] = localRadials[id]
  }
}

const handleClickOutside = (e) => {
  if (reviewMode.value === 'inline') return;
  if (!e.target.closest('.radial-container')) {
    Object.keys(localRadials).forEach(k => localRadials[k] = false)
  }
}

const updateReviewMode = () => {
  reviewMode.value = getReviewMode()
}

onMounted(() => {
  updateLocalData()
  window.addEventListener('srs-updated', updateLocalData)
  window.addEventListener('settings-updated', updateReviewMode)
  document.addEventListener('click', handleClickOutside)
  
  props.questions.forEach(q => {
    if (state.value[q.id]) {
      userHints[q.id] = state.value[q.id].user_hint || ''
      userAnswers[q.id] = state.value[q.id].user_answer || ''
    } else {
      userHints[q.id] = ''
      userAnswers[q.id] = ''
    }
  })
})

onUnmounted(() => {
  window.removeEventListener('srs-updated', updateLocalData)
  window.removeEventListener('settings-updated', updateReviewMode)
  document.removeEventListener('click', handleClickOutside)
})


const isAllSelected = computed(() => {
  return sortedQuestions.value.length > 0 && selectedIds.value.length === sortedQuestions.value.length
})

const toggleSelectAll = (e) => {
  if (e.target.checked) {
    selectedIds.value = sortedQuestions.value.map(q => q.id)
  } else {
    selectedIds.value = []
  }
}

const handleBulkRate = (rating) => {
  submitBulkReview(selectedIds.value, rating)
  selectedIds.value = []
}

const handleBulkReset = () => {
  if (confirm("WARNING: This will permanently delete the review history and spaced-repetition timing for the selected questions! Are you sure you want to reset them to New?")) {
    resetBulkProgress(selectedIds.value)
    selectedIds.value = []
  }
}

const sortKey = ref('sno')

const sortDir = ref('asc')

const formatDateTime = (timestamp) => {
  if (!timestamp) return '-'
  const d = new Date(timestamp)
  return d.toLocaleString('en-US', { month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' })
}

const formatPlatform = (tag) => {
  const map = {
    'handwritten': 'Handwritten',
    '180dc': '180DC',
    'Miscellaneous': 'Misc'
  }
  return map[tag] || tag
}

const getPlatformTag = (tags) => {
  if (!tags) return null
  const platforms = ['handwritten', '180dc', 'Miscellaneous']
  return tags.find(t => platforms.some(p => p.toLowerCase() === t.toLowerCase())) || null
}

const getRatingClass = (rating) => {
  if (rating === 'Looked Up') return 'rating-lookedup'
  if (rating === 'Hinted') return 'rating-hinted'
  if (rating === 'Solved') return 'rating-solved'
  if (rating === 'Trivial') return 'rating-trivial'
  return ''
}

const enhancedQuestions = computed(() => {
  return props.questions.filter(q => {
    const isBt = q.tags && q.tags.includes('BT Assignment');
    
    let belongs = false;
    if (props.bucket === 'Starred') {
      belongs = state.value[q.id]?.starred && (!q.tags?.includes('BT Assignment'));
    } else if (props.bucket === 'BT Starred') {
      belongs = state.value[q.id]?.starred && q.tags?.includes('BT Assignment');
    } else if (props.bucket === 'Miscellaneous') {
      belongs = q.tags && !q.tags.includes('handwritten') && !q.tags.includes('180dc') && q.tags.includes('Guesstimates');
    } else {
      belongs = q.tags && q.tags.some(t => t.toLowerCase() === props.bucket.toLowerCase());
    }
    return belongs;
  }).map((q, index) => {
    const record = state.value[q.id] || {}
    let implicitOrder = index + 1
    if (q.order) {
      if (props.bucket === 'Miscellaneous') {
        implicitOrder = q.order['Miscellaneous'] || index + 1
      } else if (props.bucket === 'Starred' || props.bucket === 'BT Starred') {
        implicitOrder = index + 1
      } else {
        implicitOrder = q.order[props.bucket] || index + 1
      }
    }

    return {
      ...q,
      sno: implicitOrder,
      isBt: q.tags && q.tags.includes('BT Assignment'),
      platformTag: getPlatformTag(q.tags),
      starred: record.starred || false,
      reviews: record.review_count || 0,
      rating: record.last_rating || null,
      last_review: record.last_review_date || null,
    }
  })
})

const sortedQuestions = computed(() => {
  const sorted = [...enhancedQuestions.value]
  sorted.sort((a, b) => {
    let valA, valB
    
    switch (sortKey.value) {
      case 'sno':
        valA = a.sno; valB = b.sno;
        break;
      case 'name':
        valA = a.name.toLowerCase(); valB = b.name.toLowerCase();
        break;
      case 'difficulty':
        const diffMap = { 'easy': 1, 'medium': 2, 'hard': 3, 'unknown': 4 }
        valA = diffMap[a.difficulty?.toLowerCase()] || 4;
        valB = diffMap[b.difficulty?.toLowerCase()] || 4;
        break;
      case 'platform':
        valA = (a.platformTag || '').toLowerCase(); valB = (b.platformTag || '').toLowerCase();
        break;
      case 'reviews':
        valA = a.reviews; valB = b.reviews;
        break;
      case 'rating':
        const rateMap = { 'Looked Up': 1, 'Hinted': 2, 'Solved': 3, 'Trivial': 4, null: 0 }
        valA = rateMap[a.rating]; valB = rateMap[b.rating];
        break;
      case 'last_review':
        valA = a.last_review || 0; valB = b.last_review || 0;
        break;
      default:
        valA = a.name; valB = b.name;
    }

    if (valA < valB) return sortDir.value === 'asc' ? -1 : 1
    if (valA > valB) return sortDir.value === 'asc' ? 1 : -1
    return 0
  })
  return sorted
})

const solvedCount = computed(() => {
  return sortedQuestions.value.filter(q => q.reviews > 0).length
})

const unsolvedCount = computed(() => {
  return sortedQuestions.value.length - solvedCount.value
})

const setSort = (key) => {
  if (sortKey.value === key) {
    sortDir.value = sortDir.value === 'asc' ? 'desc' : 'asc'
  } else {
    sortKey.value = key
    sortDir.value = 'asc'
  }
}
</script>

<style scoped>
.database-view {
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.db-header {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  flex-wrap: wrap;
  margin-bottom: 2rem;
  border-bottom: 1px solid var(--border-color);
  padding-bottom: 1rem;
  padding-top: 1rem;
  position: sticky;
  top: 0;
  background-color: var(--bg-main, #1c2128); /* fallback if not defined */
  z-index: 20;
}

.db-header h2 {
  margin: 0;
  font-size: 1.5rem;
  color: var(--text-main);
  font-weight: 600;
  flex: 1;
}

.db-stats {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.3rem;
  font-size: 0.95rem;
  font-weight: 500;
}

.stat-solved {
  color: #4ade80;
}

.stat-unsolved {
  color: #f87171;
}

.stat-total {
  color: var(--text-muted);
  font-size: 0.85rem;
}

.back-btn {
  background: var(--bg-hover);
  border: 1px solid var(--border-color);
  color: var(--text-main);
  padding: 0.5rem 1rem;
  border-radius: 4px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: 500;
  transition: all 0.2s;
}

.back-btn:hover {
  background: #2b313a;
  border-color: #8b949e;
}

.table-container {
  overflow-x: auto;
  border: 1px solid var(--border-color);
  border-radius: 6px;
  background-color: var(--bg-card);
}

.db-table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
}

.db-table th {
  padding: 1rem;
  font-weight: 600;
  color: var(--text-muted);
  border-bottom: 1px solid var(--border-color);
  background-color: var(--bg-hover);
  position: sticky;
  top: 0;
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.db-table th.sortable {
  cursor: pointer;
  user-select: none;
  transition: color 0.2s;
}

.db-table th.sortable:hover {
  color: var(--text-main);
}

.sort-icon {
  margin-left: 0.2rem;
  color: var(--accent-color);
}

.db-table td {
  padding: 1rem;
  border-bottom: 1px solid var(--border-color);
  color: var(--text-main);
  font-size: 0.88rem;
}

.db-table tbody tr {
  transition: background-color 0.2s;
}

.db-table tbody tr:hover {
  background-color: var(--bg-hover);
}

.text-center {
  text-align: center;
}

.text-muted {
  color: var(--text-muted);
}

.empty-cell {
  padding: 3rem;
  color: var(--text-muted);
  font-style: italic;
}

.q-name-cell {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 0.6rem;
}

.q-name-top {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  width: 100%;
}

.q-name-bottom {
  display: flex;
  align-items: center;
  gap: 0.4rem;
  margin-left: 1.5rem; /* indented to visually align with the question title text */
}

.question-link {
  color: var(--text-main);
  text-decoration: none;
  font-weight: 500;
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  display: flex;
  align-items: center;
  gap: 0.4rem;
  transition: color 0.2s;
}

.question-link:hover {
  color: var(--accent-color);
}

.star-icon {
  flex-shrink: 0;
}

.question-title-text.no-link {
  color: #d2a8ff;
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
}

.db-table .tag-difficulty {
  display: inline-block;
  width: 80px;
}

.db-table .tag-platform {
  display: inline-block;
  width: 100px;
}

/* Reused badges */
.review-badge {
  font-size: 1.15rem;
  color: #ff5555;
  font-family: 'Georgia', 'Times New Roman', serif;
  font-style: italic;
  font-weight: bold;
  padding: 0 0.2rem;
  min-width: 20px;
  display: inline-block;
  text-align: center;
  font-variant-numeric: tabular-nums;
}

.review-badge.level-1 { color: #ff5555; text-shadow: 0 0 5px rgba(255, 85, 85, 0.3); }
.review-badge.level-2 { color: #ff9f43; text-shadow: 0 0 5px rgba(255, 159, 67, 0.3); }
.review-badge.level-3 { color: #f1c40f; text-shadow: 0 0 5px rgba(241, 196, 15, 0.3); }
.review-badge.level-4 { color: #1abc9c; text-shadow: 0 0 5px rgba(26, 188, 156, 0.3); }
.review-badge.level-5 { color: #9b59b6; text-shadow: 0 0 5px rgba(155, 89, 182, 0.3); }

.review-badge.new {
  color: var(--easy);
}

.rating-badge {
  font-size: 0.75rem;
  padding: 0.2rem 0.5rem;
  border-radius: 12px;
  font-weight: 500;
  border: 1px solid transparent;
}

.rating-lookedup { color: var(--hard); border-color: rgba(248, 81, 73, 0.4); }
.rating-hinted { color: var(--medium); border-color: rgba(210, 153, 34, 0.4); }
.rating-solved { color: var(--accent-color); border-color: rgba(88, 166, 255, 0.4); }
.rating-trivial { color: var(--easy); border-color: rgba(63, 185, 80, 0.4); }

.db-expanded-row td.p-0 {
  padding: 0 !important;
}

.db-header-toggles {
  display: flex;
  gap: 1rem;
}

.bulk-actions {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  background-color: var(--bg-hover);
  padding: 0.4rem 0.8rem;
  border-radius: 6px;
  border: 1px solid var(--accent-color);
}
.bulk-count {
  color: var(--text-main);
  font-weight: 500;
  margin-right: 0.5rem;
  font-size: 0.9rem;
}
.bulk-btn {
  background: var(--bg-card);
  border: 1px solid var(--border-color);
  color: var(--text-main);
  padding: 0.3rem 0.6rem;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.2s;
}
.bulk-btn:hover {
  filter: brightness(1.2);
}
.bulk-btn-1 { color: var(--hard); border-color: var(--hard); }
.bulk-btn-2 { color: var(--medium); border-color: var(--medium); }
.bulk-btn-3 { color: var(--easy); border-color: var(--easy); }
.bulk-btn-4 { color: var(--accent-color); border-color: var(--accent-color); }
.bulk-btn-danger {
  color: #fff;
  background-color: #d73a49;
  border-color: #cb2431;
}
.bulk-btn-danger:hover {
  background-color: #cb2431;
}
.bulk-btn-cancel {
  margin-left: 0.5rem;
}
tr.is-selected td {
  background-color: rgba(88, 166, 255, 0.1);
}
</style>
