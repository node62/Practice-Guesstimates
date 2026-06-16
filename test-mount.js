import puppeteer from 'puppeteer';
import path from 'path';
import { spawn } from 'child_process';

const server = spawn('npm', ['run', 'dev'], { cwd: '/home/utheo/Guesstimates_SRS_site' });

setTimeout(async () => {
  const browser = await puppeteer.launch({ args: ['--no-sandbox'] });
  const page = await browser.newPage();
  
  page.on('console', msg => console.log('PAGE LOG:', msg.text()));
  page.on('pageerror', err => console.log('PAGE ERROR:', err.message));

  await page.goto('http://localhost:5173');
  await new Promise(r => setTimeout(r, 1000));
  
  const cards = await page.$$('.question-row');
  console.log('Mounted cleanly. Number of cards in queue:', cards.length);

  await browser.close();
  server.kill();
  process.exit(0);
}, 3000);
