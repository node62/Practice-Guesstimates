const fs = require('fs');
const data = JSON.parse(fs.readFileSync('./public/data.json', 'utf8'));

let maxId = 0;
data.forEach(q => {
  if (q.id && q.id.startsWith('ss_')) {
     const num = parseInt(q.id.split('_')[1] || 0);
     if (num > maxId) maxId = num;
  }
});

const ssCsv = fs.readFileSync('./data/stratascratch', 'utf8');
const lines = ssCsv.split('\n').filter(l => l.trim() && !l.startsWith('"Problem Name"'));

let newCount = 0;

lines.forEach((line, index) => {
  const matches = line.match(/"([^"]*)"/g);
  if (matches && matches.length >= 3) {
    const name = matches[0].replace(/"/g, '');
    const link = matches[1].replace(/"/g, '');
    const diff = matches[2].replace(/"/g, '');

    const exists = data.find(q => q.link === link);
    if (!exists) {
      maxId++;
      data.push({
        id: `ss_${maxId}`,
        name: name,
        difficulty: diff,
        link: link,
        tags: ["Question Bank", "stratascratch"],
        type: "link",
        order: { "stratascratch": index + 1 }
      });
      newCount++;
    } else {
      if (!exists.tags.includes('stratascratch')) {
        exists.tags.push('stratascratch');
      }
      if (!exists.tags.includes('Question Bank')) {
        exists.tags.push('Question Bank');
      }
      if (!exists.order) exists.order = {};
      exists.order['stratascratch'] = index + 1;
    }
  }
});

fs.writeFileSync('./public/data.json', JSON.stringify(data, null, 2));
console.log('Appended ' + newCount + ' questions');
