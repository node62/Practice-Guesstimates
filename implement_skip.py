import re

with open('src/App.vue', 'r') as f:
    content = f.read()

# 1. Bind @skip to QuestionCards
content = content.replace(
    'queue-name="bt"',
    'queue-name="bt"\n              @skip="skipQuestion"'
)
content = content.replace(
    'queue-name="qb"',
    'queue-name="qb"\n                @skip="skipQuestion"'
)

# 2. Add skipOffset and skipQuestion to script setup
skip_logic = """const skipOffset = ref(parseInt(localStorage.getItem('sql-srs-skip-offset')) || 5);

watch(skipOffset, (newVal) => {
  localStorage.setItem('sql-srs-skip-offset', newVal);
});

const skipQuestion = (payload) => {
  const { queueName, question } = payload;
  let queueRef = queueName === 'bt' ? activeBtQueue : activeQbQueue;
  const index = queueRef.value.findIndex(q => q.id === question.id);
  if (index > -1) {
    const [removed] = queueRef.value.splice(index, 1);
    const newIndex = Math.min(index + skipOffset.value, queueRef.value.length);
    queueRef.value.splice(newIndex, 0, removed);
  }
};"""

content = content.replace(
    "const activeBtQueue = ref([])",
    f"{skip_logic}\n\nconst activeBtQueue = ref([])"
)

# 3. Add Skip Offset input to hamburger menu
old_hamburger = """    <div class="slide-menu-footer">
      <button class="reset-btn" @click="resetProgress">Reset All Progress</button>
    </div>"""

new_hamburger = """    <div class="slide-menu-footer" style="display: flex; flex-direction: column; gap: 1rem;">
      <div style="display: flex; align-items: center; justify-content: space-between; color: var(--text-main); font-size: 0.9rem;">
        Skip questions forward by:
        <input type="number" v-model="skipOffset" min="1" max="50" class="practice-count-input" style="width: 50px;" />
      </div>
      <button class="reset-btn" @click="resetProgress">Reset All Progress</button>
    </div>"""

content = content.replace(old_hamburger, new_hamburger)

with open('src/App.vue', 'w') as f:
    f.write(content)

print("Skip functionality implemented.")
