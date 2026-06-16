const fs = require('fs');
const data = require('./public/data.json');

const norm = (s) => s.trim().toLowerCase().replace(/^\d+\.\s+/, '');

const orders = {};

const csvFiles = ['leetcode-sql-50', 'data-lemur', 'hackerrank', 'stratascratch'];
csvFiles.forEach(file => {
  const content = fs.readFileSync(`./data/${file}`, 'utf-8');
  const lines = content.split('\n').filter(l => l.trim() && !l.startsWith('Problem Name'));
  orders[file] = {};
  lines.forEach((line, i) => {
    const parts = line.split(',');
    if (parts[2]) orders[file][norm(parts[2])] = i + 1;
    if (parts[0]) orders[file][norm(parts[0])] = i + 1;
  });
});

['BT1.txt', 'BT4.txt'].forEach(file => {
  const bucket = file.replace('.txt', '');
  const content = fs.readFileSync(`./data/${file}`, 'utf-8');
  const lines = content.split('\n').filter(l => l.trim() && l.startsWith('http'));
  orders[bucket] = {};
  lines.forEach((line, i) => {
    orders[bucket][norm(line)] = i + 1;
  });
});

const bt3 = fs.readFileSync('./data/BT3', 'utf-8');
const bt3Lines = bt3.split('\n').filter(l => /^\d+\./.test(l));
orders['BT3'] = {};
bt3Lines.forEach((line, i) => {
  orders['BT3'][norm(line)] = i + 1;
});

let missing = 0;

data.forEach(q => {
  q.order = {};
  
  q.tags.forEach(tag => {
    let t = tag === 'hackerrank' ? 'hackerrank' : tag;
    if (orders[t]) {
      const matchKeyName = norm(q.name);
      const matchKeyLink = q.link ? norm(q.link) : '';
      
      let idx = orders[t][matchKeyLink] || orders[t][matchKeyName];
      if (idx) {
        q.order[t] = idx;
      }
    }
  });
});

fs.writeFileSync('./public/data.json', JSON.stringify(data, null, 2));
console.log('Orders added!');
