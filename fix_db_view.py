import sys

with open('src/components/DatabaseView.vue', 'r') as f:
    lines = f.readlines()

content = "".join(lines)

# Replace db-header
header_repl = """    <div class="db-header">
      <button class="back-btn" @click="$emit('close')">
        <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>
        Back to Dashboard
      </button>
      <h2>{{ bucket }} Database</h2>
      
      <div class="db-header-toggles">
        <label class="hints-toggle"><input type="checkbox" v-model="showGlobalHints" /> Show Hints</label>
        <label class="hints-toggle"><input type="checkbox" v-model="showGlobalAnswers" /> Show Answers</label>
      </div>

      <div class="db-stats">
        <div class="stat-solved">{{ solvedCount }} solved</div>
        <div class="stat-unsolved">{{ unsolvedCount }} unsolved</div>
        <div class="stat-total">{{ sortedQuestions.length }} total questions</div>
      </div>
    </div>"""

import re
content = re.sub(r'    <div class="db-header">.*?</div>\n    </div>', header_repl, content, flags=re.DOTALL)


# Replace q-name-cell
qname_repl = """              <div class="q-name-cell">
                <div class="radial-container" :class="{ 'is-open': localRadials[q.id] }">
                  <input type="checkbox" class="expand-checkbox" :checked="localRadials[q.id]" @change="toggleRadial(q.id)" title="Rate Question" />
                  <button class="radial-btn radial-1" @click="rateQuestion(q.id, 'Looked Up')" title="Looked Up">1</button>
                  <button class="radial-btn radial-2" @click="rateQuestion(q.id, 'Hinted')" title="Hinted">2</button>
                  <button class="radial-btn radial-3" @click="rateQuestion(q.id, 'Solved')" title="Solved">3</button>
                  <button class="radial-btn radial-4" @click="rateQuestion(q.id, 'Trivial')" title="Trivial">4</button>
                </div>
                <a v-if="q.link" :href="q.link" target="_blank" class="question-link">
                  {{ q.name }}
                </a>
                <span v-else class="question-title-text no-link">{{ q.name }}</span>
                <svg v-if="q.starred" class="star-icon" xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="#ffd700" stroke="#ffd700" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
                
                <button class="icon-text-btn btn-hint" :class="{ active: localHints[q.id] || showGlobalHints }" @click="localHints[q.id] = !localHints[q.id]" title="Show Hints">H</button>
                <button class="icon-text-btn btn-answer" :class="{ active: localAnswers[q.id] || showGlobalAnswers }" @click="localAnswers[q.id] = !localAnswers[q.id]" title="Show Answer">A</button>
              </div>"""

content = re.sub(r'              <div class="q-name-cell">.*?</div>', qname_repl, content, flags=re.DOTALL)

# Wrap tr in template and add expanded row
tbody_repl = """        <tbody>
          <template v-for="q in sortedQuestions" :key="q.id">
            <tr class="db-row">
              <td class="text-center text-muted">
                {{ q.sno }}
              </td>
              <td>
                <div class="q-name-cell">
                  <div class="radial-container" :class="{ 'is-open': localRadials[q.id] }">
                    <input type="checkbox" class="expand-checkbox" :checked="localRadials[q.id]" @change="toggleRadial(q.id)" title="Rate Question" />
                    <button class="radial-btn radial-1" @click="rateQuestion(q.id, 'Looked Up')" title="Looked Up">1</button>
                    <button class="radial-btn radial-2" @click="rateQuestion(q.id, 'Hinted')" title="Hinted">2</button>
                    <button class="radial-btn radial-3" @click="rateQuestion(q.id, 'Solved')" title="Solved">3</button>
                    <button class="radial-btn radial-4" @click="rateQuestion(q.id, 'Trivial')" title="Trivial">4</button>
                  </div>
                  <a v-if="q.link" :href="q.link" target="_blank" class="question-link">
                    {{ q.name }}
                  </a>
                  <span v-else class="question-title-text no-link">{{ q.name }}</span>
                  <svg v-if="q.starred" class="star-icon" xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="#ffd700" stroke="#ffd700" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
                  
                  <button class="icon-text-btn btn-hint" :class="{ active: localHints[q.id] || showGlobalHints }" @click="localHints[q.id] = !localHints[q.id]" title="Show Hints">H</button>
                  <button class="icon-text-btn btn-answer" :class="{ active: localAnswers[q.id] || showGlobalAnswers }" @click="localAnswers[q.id] = !localAnswers[q.id]" title="Show Answer">A</button>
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
                <span class="review-badge" v-if="q.reviews > 0">{{ q.reviews }}</span>
                <span class="review-badge" v-else-if="q.isBt">1</span>
                <span class="review-badge new" v-else>New</span>
              </td>
              <td class="text-center">
                <span class="rating-badge" :class="getRatingClass(q.rating)" v-if="q.rating">
                  {{ q.rating }}
                </span>
                <span class="text-muted" v-else>-</span>
              </td>
            </tr>
            
            <!-- Expanded Row -->
            <tr class="db-expanded-row" v-if="localHints[q.id] || showGlobalHints || localAnswers[q.id] || showGlobalAnswers">
              <td colspan="6" class="p-0 border-0">
                <div class="row-expanded">
                  <div class="expanded-content" v-if="(localHints[q.id] || showGlobalHints) && q.hint">
                    <p class="hint-text"><strong>Author Hint:</strong> {{ q.hint }}</p>
                  </div>
                  <div class="expanded-content user-input-container">
                    <div class="user-input-col hint-col" v-show="localHints[q.id] || showGlobalHints">
                      <textarea 
                        class="user-hint-input" 
                        v-model="userHints[q.id]" 
                        @blur="saveUserHint(q.id)" 
                        placeholder="Write your techniques and hints here..."
                      ></textarea>
                    </div>
                    <div class="user-input-col answer-col" v-show="localAnswers[q.id] || showGlobalAnswers">
                      <textarea 
                        class="user-answer-input" 
                        v-model="userAnswers[q.id]" 
                        @blur="saveUserAnswer(q.id)" 
                        placeholder="Answer and other notes..."
                      ></textarea>
                    </div>
                  </div>
                </div>
              </td>
            </tr>
          </template>
        </tbody>"""

content = re.sub(r'        <tbody>.*?</tbody>', tbody_repl, content, flags=re.DOTALL)

# Script changes
script_top = """<script setup>
import { ref, computed, onMounted, reactive, onUnmounted } from 'vue'
import { getSRSState, submitReview, updateUserHint, updateUserAnswer } from '../services/srs'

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
const updateLocalRecord = () => {
  state.value = getSRSState()
}

const showGlobalHints = ref(false)
const showGlobalAnswers = ref(false)

const localRadials = reactive({})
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
}

const handleClickOutside = (e) => {
  if (!e.target.closest('.radial-container')) {
    Object.keys(localRadials).forEach(k => localRadials[k] = false)
  }
}

onMounted(() => {
  window.addEventListener('srs-updated', updateLocalRecord)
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
  window.removeEventListener('srs-updated', updateLocalRecord)
  document.removeEventListener('click', handleClickOutside)
})

const sortKey = ref('sno')"""

content = re.sub(r'<script setup>.*?const sortKey = ref\(\'sno\'\)', script_top, content, flags=re.DOTALL)

# Change state to state.value in enhancedQuestions
content = content.replace("state[q.id]", "state.value[q.id]")


# Add styles
css_add = """
.db-expanded-row td.p-0 {
  padding: 0 !important;
}

.db-header-toggles {
  display: flex;
  gap: 1rem;
}
"""
content = content.replace("</style>", css_add + "</style>")

with open('src/components/DatabaseView.vue', 'w') as f:
    f.write(content)

