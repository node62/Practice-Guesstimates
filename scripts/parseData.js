import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const dataDir = path.join(__dirname, '../guesstimates_csv');

function parseCSV(content) {
    const lines = content.trim().split('\n');
    const headers = lines[0].split(',').map(h => h.trim().replace(/^"|"$/g, ''));
    const data = [];
    for (let i = 1; i < lines.length; i++) {
        if (!lines[i].trim()) continue;

        let cols = [];
        let inQuotes = false;
        let current = '';
        for (let j = 0; j < lines[i].length; j++) {
            const char = lines[i][j];
            if (char === '"') {
                inQuotes = !inQuotes;
            } else if (char === ',' && !inQuotes) {
                cols.push(current);
                current = '';
            } else {
                current += char;
            }
        }
        cols.push(current);

        cols = cols.map(c => c.trim().replace(/^"|"$/g, ''));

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

    const files = [
        { name: '180dc.csv', tag: '180dc' },
        { name: 'handwritten.csv', tag: 'handwritten' }
    ];

    files.forEach(f => {
        const filePath = path.join(dataDir, f.name);
        if (fs.existsSync(filePath)) {
            const content = fs.readFileSync(filePath, 'utf8');
            const data = parseCSV(content);
            data.forEach((row, i) => {
                let link = row['link to pdf and exact page of the question'] || '';

                // Strip absolute paths
                if (link.includes('/home/utheo/Guesstimates_SRS_site/')) {
                    link = link.split('/home/utheo/Guesstimates_SRS_site/')[1];
                } else if (link.includes('/home/utheo/SQL_SRS_site/')) {
                    link = link.split('/home/utheo/SQL_SRS_site/')[1];
                }

                questions.push({
                    id: `gs_${f.tag}_${i}`,
                    name: row.title || 'Unknown',
                    difficulty: 'Unknown',
                    link: link,
                    tags: ['Guesstimates', f.tag],
                    type: 'link'
                });
            });
        }
    });

    fs.writeFileSync(path.join(__dirname, '../src/guesstimates_data.json'), JSON.stringify(questions, null, 2));
    console.log(`Parsed ${questions.length} total guesstimates.`);
}

processFiles();
