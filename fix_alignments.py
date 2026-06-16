import re

# --- 1. QuestionCard.vue: Move Skip Button to left ---
with open('src/components/QuestionCard.vue', 'r') as f:
    qc_content = f.read()

skip_btn = """        
        <!-- Skip Button -->
        <button class="icon-text-btn" @click="$emit('skip', { queueName, question })" title="Skip Question" style="width: auto; padding: 0 0.4rem;">Skip</button>"""

qc_content = qc_content.replace(skip_btn, "")

left_row_end = """        </template>
      </div>"""
new_left_row_end = """        </template>
        <!-- Skip Button -->
        <button class="icon-text-btn" @click="$emit('skip', { queueName, question })" title="Skip Question" style="width: auto; padding: 0 0.4rem; margin-left: 0.5rem; font-size: 0.75rem;">Skip</button>
      </div>"""

qc_content = qc_content.replace(left_row_end, new_left_row_end)

with open('src/components/QuestionCard.vue', 'w') as f:
    f.write(qc_content)

# --- 2. style.css: Fix dashboard left alignment ---
with open('src/style.css', 'r') as f:
    style_content = f.read()

old_top_dashboard = """/* TOP DASHBOARD */
.top-dashboard {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border: 1px solid var(--border-color);
  border-radius: 6px;
  padding: 1.5rem 2rem;
  background-color: var(--bg-card);
}"""

new_top_dashboard = """/* TOP DASHBOARD */
.top-dashboard {
  display: flex;
  gap: 2rem;
  border: 1px solid var(--border-color);
  border-radius: 6px;
  padding: 1.5rem;
  background-color: var(--bg-card);
}

.dashboard-left {
  width: 220px;
  flex-shrink: 0;
  border-right: 1px solid var(--border-color);
  padding-right: 1.5rem;
}"""

style_content = style_content.replace(old_top_dashboard, new_top_dashboard)

old_divider = """.dashboard-divider {
  width: 1px;
  background-color: var(--border-color);
  align-self: stretch;
  margin: 0 2rem;
}"""

style_content = style_content.replace(old_divider, "")

with open('src/style.css', 'w') as f:
    f.write(style_content)

print("Alignment fixed.")
