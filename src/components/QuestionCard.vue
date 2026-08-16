<template>
  <div class="question-row" :class="{ 'is-expanded': showRadial || showNotes }">
    <div class="row-main">
      <div class="row-left">
        <!-- Menu for Rating -->
        <div class="radial-container" :class="{ 'is-open': isReviewing && reviewMode === 'radial' }" ref="radialContainerRef">
          <input type="checkbox" class="expand-checkbox" :checked="isReviewing" @change="toggleReviewMode" title="Rate Question" />
          
          <template v-if="reviewMode === 'radial'">
            <button class="radial-btn radial-1" @click="rateQuestion('Looked Up')" title="Looked Up">1</button>
            <button class="radial-btn radial-2" @click="rateQuestion('Hinted')" title="Hinted">2</button>
            <button class="radial-btn radial-3" @click="rateQuestion('Solved')" title="Solved">3</button>
            <button class="radial-btn radial-4" @click="rateQuestion('Trivial')" title="Trivial">4</button>
          </template>
        </div>
        
        <template v-if="question.type === 'link'">
          <a :href="question.link" target="_blank" class="question-title-link" :style="{ color: question.isPaid ? 'cyan' : '' }">
            {{ question.name }}
          </a>
        </template>
        <template v-else>
          <span class="question-title-text no-link">{{ question.name }}</span>
        </template>
      </div>
      <div class="row-right">
        <!-- Star Toggle Button -->
        <button class="star-btn" @click="toggleStarAction" title="Star Question">
          <svg v-if="record.starred" xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="#ffd700" stroke="#ffd700" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg v-else xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
        </button>

        <!-- Review Badges -->
        <span class="review-badge" :class="'level-' + Math.min(record.review_count, 5)" v-if="record.review_count > 0">
          {{ record.review_count }}
        </span>
        <span class="review-badge" v-else-if="isBTAssignment">
          1
        </span>
        <span class="review-badge new" v-else>
          New
        </span>

        
        
        <!-- Platform tag -->
        <span class="tag-platform" :class="platformTag?.toLowerCase() || 'unknown'" v-if="platformTag">
          {{ formatTag(platformTag) }}
        </span>
        <span class="tag-platform-placeholder" v-else></span>

        <!-- Notes/Hint/Answer Toggle Buttons -->
        <button class="icon-text-btn btn-hint" :class="{ active: showNotes || showGlobalHints }" @click="showNotes = !showNotes" title="Show Hints">H</button>
        <button class="icon-text-btn btn-answer" :class="{ active: showAnswer }" @click="showAnswer = !showAnswer" title="Show Answer">A</button>

        <!-- Skip Button -->
        <button class="icon-text-btn btn-skip" @click="$emit('skip', { queueName, question })" title="Skip Question" style="width: auto; padding: 0 0.4rem; font-size: 0.75rem;">Skip</button>

        <!-- BT source tag -->
        <span class="tag-bt" v-if="btTag">{{ formatTag(btTag) }}</span>
        <span class="tag-bt-placeholder" v-else></span>
      </div>
    </div>

    <div class="row-expanded" v-if="showNotes || showGlobalHints || showAnswer || (isReviewing && reviewMode === 'inline')">
      <!-- Inline Review Options -->
      <div class="inline-review-options" v-if="isReviewing && reviewMode === 'inline'">
        <button class="inline-btn btn-looked-up" @click="rateQuestion('Looked Up')">1: Looked Up</button>
        <button class="inline-btn btn-hinted" @click="rateQuestion('Hinted')">2: Hinted</button>
        <button class="inline-btn btn-solved" @click="rateQuestion('Solved')">3: Solved</button>
        <button class="inline-btn btn-trivial" @click="rateQuestion('Trivial')">4: Trivial</button>
      </div>
      <div class="expanded-content" v-if="(showNotes || (isReviewing && reviewMode === 'inline')) && question.hint">
        <p class="hint-text"><strong>Author Hint:</strong> {{ question.hint }}</p>
      </div>
      <div class="expanded-content user-input-container" v-if="showNotes || showGlobalHints || showAnswer || (isReviewing && reviewMode === 'inline')">
        <div class="user-input-col hint-col" v-show="showNotes || showGlobalHints || (isReviewing && reviewMode === 'inline')">
          <textarea 
            ref="hintTextarea"
            class="user-hint-input" 
            v-model="userHint" 
            @input="resizeHintTextarea"
            @blur="saveUserHint" 
            placeholder="Write your techniques and hints here..."
          ></textarea>
        </div>
        <div class="user-input-col answer-col" v-show="showAnswer || (isReviewing && reviewMode === 'inline')">
          <MarkdownInput 
            ref="answerTextarea"
            textareaClass="user-answer-input" 
            v-model="userAnswer" 
            @blur="saveUserAnswer" 
            placeholder="Answer and other notes..."
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick, watch } from 'vue'
import { submitReview, getSRSState, toggleStar, updateUserHint, updateUserAnswer, getReviewMode } from '../services/srs'
import MarkdownInput from './MarkdownInput.vue'

const props = defineProps({
  question: {
    type: Object,
    required: true
  },
  showGlobalHints: {
    type: Boolean,
    default: false
  },
  queueName: {
    type: String,
    default: ''
  }
})

const emit = defineEmits(['skip'])

const isReviewing = ref(false)
const reviewMode = ref(getReviewMode())
const showNotes = ref(false)
const showAnswer = ref(false)
const radialContainerRef = ref(null)
const hintTextarea = ref(null)
const answerTextarea = ref(null)
const record = ref({ review_count: 0, starred: false, user_hint: '', user_answer: '' })
const userHint = ref('')
const userAnswer = ref('')

const resizeHintTextarea = () => {
  if (hintTextarea.value) {
    hintTextarea.value.style.height = 'auto'
    hintTextarea.value.style.height = hintTextarea.value.scrollHeight + 'px'
  }
}

const resizeAnswerTextarea = () => {
  if (answerTextarea.value && answerTextarea.value.resize) {
    answerTextarea.value.resize()
  }
}

watch(() => props.showGlobalHints, async (newVal) => {
  if (newVal) {
    await nextTick()
    resizeHintTextarea()
  }
})

watch(showNotes, async (newVal) => {
  if (newVal) {
    await nextTick()
    resizeHintTextarea()
  }
})

watch(showAnswer, async (newVal) => {
  if (newVal) {
    await nextTick()
    resizeAnswerTextarea()
  }
})

const handleClickOutside = (e) => {
  if (reviewMode.value === 'inline') return;
  if (isReviewing.value && radialContainerRef.value && !radialContainerRef.value.contains(e.target)) {
    isReviewing.value = false
  }
}

const toggleReviewMode = (e) => {
  isReviewing.value = e.target.checked
  if (reviewMode.value === 'inline') {
    showNotes.value = isReviewing.value
    showAnswer.value = isReviewing.value
  }
}

const updateReviewMode = () => {
  reviewMode.value = getReviewMode()
}

const updateLocalRecord = () => {
  const state = getSRSState()
  if (state[props.question.id]) {
    record.value = state[props.question.id]
    if (userHint.value === '') {
      userHint.value = record.value.user_hint || ''
    }
    if (userAnswer.value === '') {
      userAnswer.value = record.value.user_answer || ''
    }
  }
}

const saveUserHint = () => {
  updateUserHint(props.question.id, userHint.value)
}

const saveUserAnswer = () => {
  updateUserAnswer(props.question.id, userAnswer.value)
}

onMounted(() => {
  updateLocalRecord()
  window.addEventListener('srs-updated', updateLocalRecord)
  window.addEventListener('settings-updated', updateReviewMode)
  document.addEventListener('click', handleClickOutside)
  if (props.showGlobalHints) {
    nextTick(resizeHintTextarea)
  }
})

onUnmounted(() => {
  window.removeEventListener('srs-updated', updateLocalRecord)
  window.removeEventListener('settings-updated', updateReviewMode)
  document.removeEventListener('click', handleClickOutside)
})

const toggleStarAction = () => {
  toggleStar(props.question.id)
}

const rateQuestion = (rating) => {
  submitReview(props.question.id, rating, props.queueName)
  isReviewing.value = false // Close radial menu automatically
}

const isBTAssignment = computed(() => {
  return props.question.tags && props.question.tags.includes('BT Assignment')
})

const formatTag = (tag) => {
  const map = {
    'Miscellaneous': 'Misc',
    'handwritten': 'Handwritten',
    '180dc': '180DC',
    'BT1': 'BT1',
    'BT3': 'BT3',
    'BT4': 'BT4'
  }
  return map[tag] || tag
}

const btTag = computed(() => {
  if (!props.question.tags) return null
  return props.question.tags.find(t => t.startsWith('BT') && t !== 'BT Assignment')
})

const platformTag = computed(() => {
  const platforms = [
    'Miscellaneous', 'handwritten', '180dc'
  ]
  if (!props.question.tags) return null
  const p = props.question.tags.find(t => platforms.includes(t))
  return p ? formatTag(p) : null
})
</script>
