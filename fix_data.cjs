const fs = require('fs');

const path = '/home/utheo/SQL_SRS_site/public/data.json';
const data = JSON.parse(fs.readFileSync(path, 'utf8'));

const baseLinkMap = new Map();
const toRemove = new Set();

data.forEach((q, idx) => {
  // Fix tag capitalization
  if (q.tags) {
    q.tags = q.tags.map(t => t === 'stratascratch' ? 'StrataScratch' : t);
  }

  // Deduplicate
  if (!q.link) return;
  const baseLink = q.link.split('?')[0];
  if (baseLinkMap.has(baseLink)) {
    const existing = baseLinkMap.get(baseLink);
    // Keep the one that has 'BT Assignment' or just merge into existing
    const keep = existing.id.startsWith('bt') ? existing : q;
    const remove = existing.id.startsWith('bt') ? q : existing;

    // Merge tags
    remove.tags.forEach(t => {
      if (!keep.tags.includes(t)) keep.tags.push(t);
    });

    // Merge order
    if (remove.order) {
      keep.order = { ...keep.order, ...remove.order };
    }

    toRemove.add(remove.id);
    // Update map to point to the kept one
    baseLinkMap.set(baseLink, keep);
  } else {
    baseLinkMap.set(baseLink, q);
  }
});

const newData = data.filter(q => !toRemove.has(q.id));

fs.writeFileSync(path, JSON.stringify(newData, null, 2));
console.log(`Removed ${toRemove.size} duplicates. Total questions now: ${newData.length}`);
