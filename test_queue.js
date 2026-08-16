import fs from 'fs';

const state = {};
const qbPool = JSON.parse(fs.readFileSync('src/guesstimates_data.json', 'utf8')).filter(q => q.tags.includes('Guesstimates'));

const newPool = qbPool.filter(q => {
  const isBt = q.tags && q.tags.includes('BT Assignment');
  return (!state[q.id] || state[q.id].review_count === 0) && !isBt;
});

function calculatePriorityScore() { return 1; }

function getTopQuestions(questionsPool, count) {
  const sorted = [...questionsPool].sort((a, b) => {
    return a.id.localeCompare(b.id);
  });
  return sorted.slice(0, count);
}

function allocateQueue(poolQuestions, selectedBuckets, totalQuota, sortOrder, ceilBuckets) {
  if (selectedBuckets.length === 0 || totalQuota <= 0) return [];
  let bucketMap = {};
  for (const b of sortOrder) bucketMap[b] = [];

  for (const q of poolQuestions) {
    for (const b of sortOrder) {
      if (selectedBuckets.includes(b)) {
        let belongs = false;
        if (b === 'Starred') belongs = state[q.id]?.starred && (!q.tags?.includes('BT Assignment'));
        else if (b === 'BT Starred') belongs = state[q.id]?.starred && q.tags?.includes('BT Assignment');
        else if (b === 'Miscellaneous') belongs = q.tags && !q.tags.includes('handwritten') && !q.tags.includes('180dc') && q.tags.includes('Guesstimates');
        else belongs = q.tags && q.tags.some(t => t.toLowerCase() === b.toLowerCase());

        if (belongs) {
          bucketMap[b].push(q);
          break; 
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
  
  return finalQueue;
}

const activeGsTabs = ['handwritten', '180dc'];
const gsTabs = ['handwritten', '180dc'];
console.log("newPool size:", newPool.length);
const newQueue = allocateQueue(newPool, activeGsTabs, 5, gsTabs, ['Starred']);
console.log("newQueue length:", newQueue.length);
console.log("newQueue:", newQueue.map(q => q.id));

