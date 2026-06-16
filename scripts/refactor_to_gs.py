import re

# 1. Update srs.js
with open('src/services/srs.js', 'r') as f:
    srs = f.read()

srs = srs.replace('sql-srs-', 'gs-srs-')

new_get_today_stats = """export function getTodayStats(questionsList = []) {
  const state = getSRSState();
  const today = new Date().toISOString().split('T')[0];

  let hwNew = 0;
  let hwRevised = 0;
  let dcNew = 0;
  let dcRevised = 0;

  for (const [id, record] of Object.entries(state)) {
    if (record.last_review_date && new Date(record.last_review_date).toISOString().startsWith(today)) {
      const q = questionsList.find(q => q.id === id);
      if (!q) continue;

      const isHw = q.tags && q.tags.includes('handwritten');
      const isDc = q.tags && q.tags.includes('180dc');

      if (isHw) {
        if (record.review_count === 1) hwNew++;
        else hwRevised++;
      } else if (isDc) {
        if (record.review_count === 1) dcNew++;
        else dcRevised++;
      }
    }
  }

  return { hwNew, hwRevised, dcNew, dcRevised };
}"""

srs = re.sub(r"export function getTodayStats.*?return \{ btRevised, qbRevised, qbNew \};\n\}", new_get_today_stats, srs, flags=re.DOTALL)

with open('src/services/srs.js', 'w') as f:
    f.write(srs)

# 2. Update QuestionCard.vue
with open('src/components/QuestionCard.vue', 'r') as f:
    qc = f.read()

qc = qc.replace(
    "'LeetCode', 'DataLemur', 'Hackerrank', 'StrataScratch'",
    "'LeetCode', 'DataLemur', 'Hackerrank', 'StrataScratch', 'handwritten', '180dc'"
)
qc = qc.replace(
    "'Miscellaneous': 'Misc',",
    "'Miscellaneous': 'Misc',\n    'handwritten': 'Handwritten',\n    '180dc': '180dc',"
)
qc = qc.replace("['BT Assignment']", "['Guesstimates']")

with open('src/components/QuestionCard.vue', 'w') as f:
    f.write(qc)

# 3. Update style.css (Blue Theme)
with open('src/style.css', 'r') as f:
    css = f.read()

css = css.replace("var(--primary-color)", "#4a9eff")
css = css.replace("#ffd700", "#4a9eff") # Replace raw yellow with blue

with open('src/style.css', 'w') as f:
    f.write(css)

print("srs.js, QuestionCard.vue, style.css refactored!")
