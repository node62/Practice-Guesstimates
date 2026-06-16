import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const dataDir = path.join(__dirname, '../data');

function parseCSV(content) {
    const lines = content.trim().split('\n');
    const headers = lines[0].split(',').map(h => h.trim().replace(/^"|"$/g, ''));
    const data = [];
    for (let i = 1; i < lines.length; i++) {
        if (!lines[i].trim()) continue;
        const cols = lines[i].split(',').map(c => c.trim().replace(/^"|"$/g, ''));
        const row = {};
        headers.forEach((h, idx) => {
            row[h] = cols[idx];
        });
        data.push(row);
    }
    return data;
}

function processFiles() {
    const questions = [];

    // Process BT1.txt
    if (fs.existsSync(path.join(dataDir, 'BT1.txt'))) {
        const bt1Content = fs.readFileSync(path.join(dataDir, 'BT1.txt'), 'utf8');
        const lines = bt1Content.trim().split('\n');
        lines.forEach(line => {
            if (!line.trim()) return;
            const url = line.trim();
            let name = url.split('/').pop().replace(/-/g, ' ').replace(/\?.*$/, '');
            if (name === 'problem' || name === 'description' || name === '') {
                const parts = url.split('/');
                for (let i = parts.length - 1; i >= 0; i--) {
                    if (parts[i] && parts[i] !== 'problem' && parts[i] !== 'description' && !parts[i].includes('?')) {
                        name = parts[i].replace(/-/g, ' ').replace(/\?.*$/, '');
                        break;
                    }
                }
            }
            questions.push({
                id: `bt1_${questions.length}`,
                name: name.charAt(0).toUpperCase() + name.slice(1),
                difficulty: 'Unknown',
                link: url,
                tags: ['BT Assignment', 'BT1'],
                type: 'link'
            });
        });
    }

    // Process BT3
    if (fs.existsSync(path.join(dataDir, 'BT3'))) {
        const bt3Content = fs.readFileSync(path.join(dataDir, 'BT3'), 'utf8');
        const lines = bt3Content.split('\n');
        let currentQuestion = null;
        let currentHint = '';

        lines.forEach(line => {
            const numMatch = line.match(/^(\d+)\.\s+(.*)/);
            if (numMatch && !line.includes('–')) {
                if (currentQuestion) {
                    questions.push({
                        id: `bt3_${questions.length}`,
                        name: currentQuestion,
                        hint: currentHint.trim(),
                        difficulty: 'Unknown',
                        tags: ['BT Assignment', 'BT3'],
                        type: 'text'
                    });
                }
                currentQuestion = line.trim();
                currentHint = '';
            } else if (line.startsWith('Hint')) {
                currentHint += line.replace(/^Hint\s*:\s*/, '') + '\n';
            } else if (currentQuestion && line.trim() && !line.includes('–')) {
                currentQuestion += ' ' + line.trim();
            }
        });
        if (currentQuestion) {
            questions.push({
                id: `bt3_${questions.length}`,
                name: currentQuestion,
                hint: currentHint.trim(),
                difficulty: 'Unknown',
                tags: ['BT Assignment', 'BT3'],
                type: 'text'
            });
        }
    }

    // Process BT4.txt
    if (fs.existsSync(path.join(dataDir, 'BT4.txt'))) {
        const bt4Content = fs.readFileSync(path.join(dataDir, 'BT4.txt'), 'utf8');
        const bt4Data = parseCSV(bt4Content);
        bt4Data.forEach((row, i) => {
            questions.push({
                id: `bt4_${i}`,
                name: row.name,
                difficulty: row.difficulty,
                link: row.link,
                tags: ['BT Assignment', 'BT4', row.platform],
                type: 'link'
            });
        });
    }

    // Process Question Banks
    const qbs = ['leetcode-sql-50', 'hackerrank', 'data-lemur', 'stratascratch'];
    qbs.forEach(qb => {
        if (fs.existsSync(path.join(dataDir, qb))) {
            const content = fs.readFileSync(path.join(dataDir, qb), 'utf8');
            const data = parseCSV(content);
            data.forEach((row, i) => {
                const rowUrl = row.URL || row.link || row.Link;
                // Find existing BT questions with same URL
                const existing = questions.find(q => q.link && rowUrl && q.link.split('?')[0] === rowUrl.split('?')[0]);
                if (existing) {
                    if (!existing.tags.includes('Question Bank')) {
                        existing.tags.push('Question Bank');
                    }
                    if (!existing.tags.includes(qb)) {
                        existing.tags.push(qb);
                    }
                    if (existing.difficulty === 'Unknown' && row.Difficulty) {
                        existing.difficulty = row.Difficulty;
                    }
                } else {
                    questions.push({
                        id: `qb_${qb}_${i}`,
                        name: row['Problem Name'] || row.name || row.Name || 'Unknown',
                        difficulty: row.Difficulty || row.difficulty || 'Unknown',
                        link: rowUrl,
                        tags: ['Question Bank', qb],
                        type: 'link'
                    });
                }
            });
        }
    });

    // Mark paid Stratascratch questions (ones from BT4 not found in the free CSV list)
    questions.forEach(q => {
        if (q.link && q.link.includes('stratascratch.com')) {
            if (!q.tags.includes('stratascratch')) {
                q.isPaid = true;
                if (!q.tags.includes('Question Bank')) q.tags.push('Question Bank');
                q.tags.push('stratascratch');
            }
        }
    });

    // Write output
    fs.writeFileSync(path.join(__dirname, '../public/data.json'), JSON.stringify(questions, null, 2));
    console.log(`Parsed ${questions.length} total unique questions.`);
}

processFiles();
