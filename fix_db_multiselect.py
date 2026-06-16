import re

with open('src/components/DatabaseView.vue', 'r') as f:
    content = f.read()

# 1. Update script setup
script_imports = r"import { getSRSState, submitReview, updateUserHint, updateUserAnswer } from '../services/srs'"
new_imports = "import { getSRSState, submitReview, updateUserHint, updateUserAnswer, submitBulkReview, resetBulkProgress } from '../services/srs'"
content = content.replace(script_imports, new_imports)

script_additions = """
const selectedIds = ref([])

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
"""
content = re.sub(r"const sortKey = ref\('sno'\)", script_additions, content)

# 2. Update db-header
header_old = """      <div class="db-header-toggles">
        <label class="hints-toggle"><input type="checkbox" v-model="showGlobalHints" /> Show Hints</label>
        <label class="hints-toggle"><input type="checkbox" v-model="showGlobalAnswers" /> Show Answers</label>
      </div>"""
header_new = """      <div class="db-header-toggles" v-if="selectedIds.length === 0">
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
      </div>"""
content = content.replace(header_old, header_new)

# 3. Update thead
thead_old = """        <thead>
          <tr>
            <th @click="setSort('sno')" class="sortable text-center" style="width: 60px;">"""
thead_new = """        <thead>
          <tr>
            <th class="text-center" style="width: 40px;">
              <input type="checkbox" :checked="isAllSelected" @change="toggleSelectAll" />
            </th>
            <th @click="setSort('sno')" class="sortable text-center" style="width: 60px;">"""
content = content.replace(thead_old, thead_new)

# 4. Update tbody row
tbody_old = """            <tr class="db-row">
              <td class="text-center text-muted">"""
tbody_new = """            <tr class="db-row" :class="{ 'is-selected': selectedIds.includes(q.id) }">
              <td class="text-center">
                <input type="checkbox" :value="q.id" v-model="selectedIds" />
              </td>
              <td class="text-center text-muted">"""
content = content.replace(tbody_old, tbody_new)

# 5. Update colspan
content = content.replace('colspan="6"', 'colspan="7"')

# 6. Fix z-index of db-header
content = content.replace('z-index: 10;', 'z-index: 20;')

# 7. Add CSS
css_add = """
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
.bulk-btn-3 { color: var(--accent-color); border-color: var(--accent-color); }
.bulk-btn-4 { color: var(--easy); border-color: var(--easy); }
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
"""
content = content.replace("</style>", css_add + "</style>")

with open('src/components/DatabaseView.vue', 'w') as f:
    f.write(content)

