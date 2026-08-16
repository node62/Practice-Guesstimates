import sys

with open('src/services/srs.js', 'r') as f:
    content = f.read()

old_stats_func = '''export function getTodayStats(questionsList = []) {
  const state = getSRSState();
  const today = new Date().toISOString().split('T')[0];
  
  let btRevised = 0;
  let qbRevised = 0;
  let qbNew = 0;

  for (const [id, record] of Object.entries(state)) {
    if (record.last_review_date && new Date(record.last_review_date).toISOString().startsWith(today)) {
      const q = questionsList.find(q => q.id === id);
      if (!q) continue;

      const isBt = q.tags && q.tags.includes('BT Assignment');
      
      if (isBt) {
        btRevised++;
      } else {
        if (record.review_count === 1) {
          qbNew++;
        } else {
          qbRevised++;
        }
      }
    }
  }

  return {
    total: btRevised + qbRevised + qbNew,
    btRevised,
    qbRevised,
    qbNew
  };
}'''

new_stats_func = '''export function getTodayStats(questionsList = []) {
  const state = getSRSState();
  const today = new Date().toISOString().split('T')[0];
  
  let hwNew = 0;
  let dcNew = 0;
  let revised = 0;

  for (const [id, record] of Object.entries(state)) {
    if (record.last_review_date && new Date(record.last_review_date).toISOString().startsWith(today)) {
      const q = questionsList.find(q => q.id === id);
      if (!q) continue;

      if (record.review_count === 1) {
        if (q.tags && q.tags.includes('handwritten')) {
          hwNew++;
        } else if (q.tags && q.tags.includes('180dc')) {
          dcNew++;
        } else {
          hwNew++; // fallback
        }
      } else {
        revised++;
      }
    }
  }

  return {
    total: hwNew + dcNew + revised,
    hwNew,
    dcNew,
    revised
  };
}'''

content = content.replace(old_stats_func, new_stats_func)

with open('src/services/srs.js', 'w') as f:
    f.write(content)
