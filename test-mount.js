import puppeteer from 'puppeteer';
import { spawn } from 'child_process';

const server = spawn('npm', ['run', 'dev'], { cwd: '/home/utheo/Guesstimates_SRS_site' });

setTimeout(async () => {
  const browser = await puppeteer.launch({ args: ['--no-sandbox'] });
  const page = await browser.newPage();
  
  page.on('pageerror', err => console.log('PAGE ERROR:', err.message));
  page.on('console', msg => console.log('PAGE LOG:', msg.text()));

  await page.goto('http://localhost:5173');
  await new Promise(r => setTimeout(r, 1000));
  
  const refreshBtns = await page.$$('.refresh-btn');
  if (refreshBtns.length > 0) {
    await refreshBtns[0].click();
    console.log('Clicked Starred Refresh');
    await new Promise(r => setTimeout(r, 500));
  }
  
  await browser.close();
  server.kill();
  process.exit(0);
}, 3000);
