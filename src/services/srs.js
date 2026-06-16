const STORAGE_KEY = 'srs_state';

// Load the entire SRS state dictionary
export function getSRSState() {
  const data = localStorage.getItem(STORAGE_KEY);
  return data ? JSON.parse(data) : {};
}

// Save the entire SRS state dictionary
function saveSRSState(state) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
}

// Initialize a default record for a new question
function getDefaultRecord() {
  return {
    interval: 0,
    ease_factor: 2.5,
    last_review_date: null,
    last_rating: null,
    review_count: 0,
    user_hint: '',
    user_answer: ''
  };
}

export function migrateMarkAllBtAsDone(questions) {
  const state = getSRSState();
  let modified = false;
  questions.forEach(q => {
    if (q.tags && q.tags.includes('BT Assignment')) {
      if (!state[q.id] || state[q.id].review_count === 0) {
        state[q.id] = state[q.id] || getDefaultRecord();
        state[q.id].review_count = 1;
        state[q.id].interval = 1;
        state[q.id].ease_factor = 2.5;
        state[q.id].last_review_date = Date.now();
        state[q.id].last_rating = 'Solved';
        modified = true;
      }
    }
  });
  if (modified) saveSRSState(state);
}

export function updateUserHint(questionId, hintText) {
  const state = getSRSState();
  if (!state[questionId]) {
    state[questionId] = getDefaultRecord();
  }
  state[questionId].user_hint = hintText;
  saveSRSState(state);
}

export function updateUserAnswer(questionId, answerText) {
  const state = getSRSState();
  if (!state[questionId]) {
    state[questionId] = getDefaultRecord();
  }
  state[questionId].user_answer = answerText;
  saveSRSState(state);
}

// Update the review record based on the user's rating
export function submitReview(questionId, rating) {
  const state = getSRSState();
  const record = state[questionId] || getDefaultRecord();
  
  const now = Date.now();
  let newInterval = record.interval;
  let newEF = record.ease_factor;

  // The 4-Tier Rating Logic
  if (rating === 'Looked Up') {
    newInterval = 1;
    newEF = Math.max(1.3, newEF - 0.2);
  } else if (rating === 'Hinted') {
    newInterval = record.interval === 0 ? 1 : record.interval * 1.2;
    newEF = Math.max(1.3, newEF - 0.15);
  } else if (rating === 'Solved') {
    newInterval = record.interval === 0 ? 1 : record.interval * newEF;
  } else if (rating === 'Trivial') {
    newInterval = record.interval === 0 ? 4 : record.interval * newEF * 1.3;
    newEF += 0.15;
  }

  // Update record
  record.interval = newInterval;
  record.ease_factor = newEF;
  record.last_review_date = now;
  record.last_rating = rating;
  record.review_count += 1;

  state[questionId] = record;
  saveSRSState(state);
  
  // Track daily stats
  trackDailyStat(rating, record.review_count === 1);
  
  // Notify UI
  window.dispatchEvent(new CustomEvent('srs-reviewed', { detail: { questionId } }));
  window.dispatchEvent(new Event('srs-updated'));
}

export function submitBulkReview(questionIds, rating) {
  if (!questionIds || questionIds.length === 0) return;
  const state = getSRSState();
  const now = Date.now();
  let firstTimeCount = 0;
  let subsequentCount = 0;

  for (const qId of questionIds) {
    const record = state[qId] || getDefaultRecord();
    let newInterval = record.interval;
    let newEF = record.ease_factor;

    if (rating === 'Looked Up') {
      newInterval = 1;
      newEF = Math.max(1.3, newEF - 0.2);
    } else if (rating === 'Hinted') {
      newInterval = record.interval === 0 ? 1 : record.interval * 1.2;
      newEF = Math.max(1.3, newEF - 0.15);
    } else if (rating === 'Solved') {
      newInterval = record.interval === 0 ? 1 : record.interval * newEF;
    } else if (rating === 'Trivial') {
      newInterval = record.interval === 0 ? 4 : record.interval * newEF * 1.3;
      newEF += 0.15;
    }

    record.interval = newInterval;
    record.ease_factor = newEF;
    record.last_review_date = now;
    record.last_rating = rating;
    record.review_count += 1;

    if (record.review_count === 1) firstTimeCount++;
    else subsequentCount++;

    state[qId] = record;
  }
  saveSRSState(state);

  const stats = getDailyStats();
  const todayDate = new Date().toISOString().split('T')[0];
  if (!stats[todayDate]) {
    stats[todayDate] = { total: 0, new: 0, revised: 0 };
  }
  stats[todayDate].total += questionIds.length;
  stats[todayDate].new += firstTimeCount;
  stats[todayDate].revised += subsequentCount;
  saveDailyStats(stats);

  window.dispatchEvent(new Event('srs-updated'));
}

export function resetBulkProgress(questionIds) {
  if (!questionIds || questionIds.length === 0) return;
  const state = getSRSState();
  
  for (const qId of questionIds) {
    if (state[qId]) {
      state[qId].review_count = 0;
      state[qId].last_rating = null;
      state[qId].last_review_date = null;
      state[qId].interval = 0;
      state[qId].ease_factor = 2.5;
    }
  }
  saveSRSState(state);
  window.dispatchEvent(new Event('srs-updated'));
}

export function toggleStar(questionId) {
  const state = getSRSState();
  const record = state[questionId] || getDefaultRecord();
  record.starred = !record.starred;
  state[questionId] = record;
  saveSRSState(state);
  window.dispatchEvent(new Event('srs-updated'));
}

// Calculate the dynamic Priority Score for a given question
export function calculatePriorityScore(question, srsState) {
  const record = srsState[question.id];
  
  if (!record || record.interval === 0 || !record.last_review_date) {
    // New question priority logic
    // We give it a high baseline so new questions naturally surface, 
    // but vary it slightly by difficulty so it's not totally random
    const diffWeight = getDifficultyWeight(question.difficulty);
    const starMulti = (record && record.starred) ? 1.001 : 1.0;
    return 1000 * diffWeight * starMulti; 
  }

  const daysSinceLast = (Date.now() - record.last_review_date) / (1000 * 60 * 60 * 24);
  const baseOverdueness = Math.max(0.1, daysSinceLast / record.interval);

  let ratingWeight = 1.0;
  if (record.last_rating === 'Looked Up') ratingWeight = 4.0;
  if (record.last_rating === 'Hinted') ratingWeight = 2.0;
  if (record.last_rating === 'Solved') ratingWeight = 1.0;
  if (record.last_rating === 'Trivial') ratingWeight = 0.5;

  const difficultyWeight = getDifficultyWeight(question.difficulty);

  let struggleMultiplier = 1.0;
  if (record.review_count > 3 && (record.last_rating === 'Looked Up' || record.last_rating === 'Hinted')) {
    struggleMultiplier = 1.0 + (record.review_count * 0.1);
  }

  const starMultiplier = record.starred ? 1.001 : 1.0;

  return baseOverdueness * ratingWeight * difficultyWeight * struggleMultiplier * starMultiplier;
}

function getDifficultyWeight(difficulty) {
  const d = (difficulty || '').toLowerCase();
  if (d === 'hard') return 1.5;
  if (d === 'medium') return 1.2;
  if (d === 'easy') return 1.0;
  return 1.1; // Default
}

// Get the top N questions for a given array of questions
export function getTopQuestions(questionsPool, count) {
  const state = getSRSState();
  const sorted = [...questionsPool].sort((a, b) => {
    const scoreA = calculatePriorityScore(a, state);
    const scoreB = calculatePriorityScore(b, state);
    if (scoreB !== scoreA) {
      return scoreB - scoreA;
    }
    // Deterministic tie-breaker for questions with identical scores (e.g. brand new questions)
    return a.id.localeCompare(b.id);
  });
  return sorted.slice(0, count);
}

// --- Daily Stats & Heatmap tracking ---
const STATS_KEY = 'srs_daily_stats';

function getDailyStats() {
  const data = localStorage.getItem(STATS_KEY);
  return data ? JSON.parse(data) : {};
}

function saveDailyStats(stats) {
  localStorage.setItem(STATS_KEY, JSON.stringify(stats));
}

function getTodayKey() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

function trackDailyStat(rating, isNew) {
  const stats = getDailyStats();
  const today = getTodayKey();
  
  if (!stats[today]) {
    stats[today] = { total: 0, new: 0, revised: 0 };
  }
  
  stats[today].total += 1;
  if (isNew) {
    stats[today].new += 1;
  } else {
    stats[today].revised += 1;
  }
  
  saveDailyStats(stats);
}

export function getTodayStats(questionsList = []) {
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
}

export function getHeatmapData() {
  const stats = getDailyStats();
  const data = [];
  const today = new Date();
  
  // Last 60 days exactly (12x5 rectangle)
  for (let i = 59; i >= 0; i--) {
    const d = new Date(today);
    d.setDate(d.getDate() - i);
    const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
    data.push({
      date: key,
      count: stats[key] ? stats[key].total : 0
    });
  }
  return data;
}

export function undoReviewState(questionId, oldRecord, rating, isNew) {
  const state = getSRSState();
  if (!oldRecord || !oldRecord.review_count) {
    if (state[questionId]) {
      state[questionId].review_count = 0;
      state[questionId].last_rating = null;
      state[questionId].last_review_date = null;
      state[questionId].interval = 0;
      state[questionId].ease_factor = 2.5;
    }
  } else {
    state[questionId] = { ...oldRecord };
  }
  saveSRSState(state);

  const stats = getDailyStats();
  const today = new Date().toISOString().split('T')[0];
  if (stats[today]) {
    stats[today].total = Math.max(0, stats[today].total - 1);
    if (isNew) {
      stats[today].new = Math.max(0, stats[today].new - 1);
    } else {
      stats[today].revised = Math.max(0, stats[today].revised - 1);
    }
    saveDailyStats(stats);
  }
}

export function allocateQueue(poolQuestions, selectedBuckets, totalQuota, sortOrder, ceilBuckets) {
  if (selectedBuckets.length === 0 || totalQuota <= 0) return [];
  const state = getSRSState();
  let bucketMap = {};
  for (const b of sortOrder) bucketMap[b] = [];

  for (const q of poolQuestions) {
    for (const b of sortOrder) {
      if (selectedBuckets.includes(b)) {
        let belongs = false;
        if (b === 'Starred') belongs = state[q.id]?.starred && (!q.tags?.includes('BT Assignment'));
        else if (b === 'BT Starred') belongs = state[q.id]?.starred && q.tags?.includes('BT Assignment');
        else if (b === 'Miscellaneous') belongs = q.tags && !q.tags.includes('leetcode-sql-50') && !q.tags.includes('data-lemur') && !q.tags.includes('hackerrank') && !q.tags.some(t => t.toLowerCase() === 'stratascratch') && q.tags.includes('Question Bank');
        else belongs = q.tags && q.tags.some(t => t.toLowerCase() === b.toLowerCase());

        if (belongs) {
          bucketMap[b].push(q);
          break; // Only place in highest priority bucket
        }
      }
    }
  }

  const activeBuckets = sortOrder.filter(b => selectedBuckets.includes(b));
  for (const b of activeBuckets) {
    bucketMap[b] = getTopQuestions(bucketMap[b], bucketMap[b].length);
  }

  let finalQueue = [];
  let quotaLeft = totalQuota;
  let changed = true;
  while (quotaLeft > 0 && changed) {
    changed = false;
    for (const b of activeBuckets) {
      if (quotaLeft > 0 && bucketMap[b].length > 0) {
        finalQueue.push(bucketMap[b].shift());
        quotaLeft--;
        changed = true;
      }
    }
  }
  
  const ceilQuestions = [];
  const normalQuestions = [];
  for (const q of finalQueue) {
    let isCeil = false;
    for (const b of ceilBuckets || []) {
      if ((q.tags && q.tags.some(t => t.toLowerCase() === b.toLowerCase())) || (b === 'Starred' && state[q.id]?.starred && (!q.tags || !q.tags.includes('BT Assignment')))) {
        isCeil = true;
        break;
      }
    }
    if (isCeil) ceilQuestions.push(q);
    else normalQuestions.push(q);
  }
  return [...ceilQuestions, ...normalQuestions];
}
