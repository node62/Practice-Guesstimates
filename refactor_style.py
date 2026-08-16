import os

css_content = """@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap');

:root {
  --bg-color: #09090b;
  --bg-card: rgba(24, 24, 27, 0.6);
  --bg-hover: rgba(39, 39, 42, 0.8);
  --text-main: #f4f4f5;
  --text-muted: #a1a1aa;
  --border-color: #27272a;
  
  --accent-color: #8b5cf6; /* Vibrant Purple */
  --accent-glow: rgba(139, 92, 246, 0.4);
  
  --easy: #10b981;
  --medium: #f59e0b;
  --hard: #ef4444;
}

body {
  margin: 0;
  font-family: 'Outfit', system-ui, -apple-system, sans-serif;
  background-color: var(--bg-color);
  color: var(--text-main);
  -webkit-font-smoothing: antialiased;
  background-image: radial-gradient(circle at 50% 0%, rgba(139, 92, 246, 0.05) 0%, transparent 50%);
  background-attachment: fixed;
}

h1, h2, h3, h4, h5, h6 {
  font-family: 'Outfit', sans-serif;
}

code, .mono {
  font-family: 'JetBrains Mono', monospace;
}

.app-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem;
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

/* HEADER */
.site-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 1rem;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.hamburger-btn {
  background: transparent;
  border: none;
  color: var(--text-main);
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
}

.hamburger-btn:hover {
  background-color: var(--bg-hover);
  color: var(--accent-color);
}

.site-header h1 {
  font-size: 1.8rem;
  color: var(--text-main);
  margin: 0;
  font-weight: 600;
  letter-spacing: -0.5px;
}

.site-header h1 span {
  color: var(--accent-color);
  text-shadow: 0 0 10px var(--accent-glow);
}

/* SLIDE MENU */
.sidebar-overlay {
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background-color: rgba(0, 0, 0, 0.6);
  z-index: 999;
  backdrop-filter: blur(4px);
  animation: fadeIn 0.2s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.slide-menu {
  position: fixed;
  top: 0; left: 0; bottom: 0;
  width: 300px;
  background-color: rgba(9, 9, 11, 0.95);
  backdrop-filter: blur(20px);
  border-right: 1px solid var(--border-color);
  z-index: 1000;
  transform: translateX(-100%);
  transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  display: flex;
  flex-direction: column;
  box-shadow: 10px 0 30px rgba(0,0,0,0.5);
}

.slide-menu.is-open {
  transform: translateX(0);
}

.slide-menu-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
  border-bottom: 1px solid var(--border-color);
}

.close-btn {
  background: transparent;
  border: none;
  color: var(--text-muted);
  font-size: 2rem;
  cursor: pointer;
  line-height: 1;
  transition: color 0.2s;
}

.close-btn:hover {
  color: var(--accent-color);
}

.slide-menu-nav {
  flex: 1;
  display: flex;
  flex-direction: column;
  padding: 1.5rem;
  gap: 0.5rem;
  overflow-y: auto;
}

.slide-menu-footer {
  padding: 1.5rem;
  border-top: 1px solid var(--border-color);
  background: rgba(24, 24, 27, 0.3);
}

.reset-btn {
  width: 100%;
  padding: 0.75rem;
  background-color: rgba(239, 68, 68, 0.1);
  color: #ef4444;
  border: 1px solid rgba(239, 68, 68, 0.2);
  border-radius: 8px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
}

.reset-btn:hover {
  background-color: #ef4444;
  color: #fff;
}

/* TOP DASHBOARD */
.top-dashboard {
  display: flex;
  gap: 2rem;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 1.5rem;
  background: var(--bg-card);
  backdrop-filter: blur(10px);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
}

.dashboard-left {
  width: 250px;
  flex-shrink: 0;
  border-right: 1px solid var(--border-color);
  padding-right: 1.5rem;
}

.stats-card {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.stats-main {
  font-size: 2rem;
  color: var(--text-main);
  font-weight: 600;
  line-height: 1;
}

.stats-sub {
  font-size: 0.85rem;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 1.5px;
  font-weight: 500;
}

.stats-breakdown {
  font-size: 0.9rem;
  color: var(--text-muted);
  display: flex;
  flex-direction: column;
  gap: 0.3rem;
  margin-top: 0.5rem;
}

.dashboard-right {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

/* SECTIONS */
.assignment-section {
  display: flex;
  gap: 2rem;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 1.5rem;
  background: var(--bg-card);
  backdrop-filter: blur(10px);
  transition: all 0.3s ease;
}

.bt-section {
  border-color: rgba(245, 158, 11, 0.2);
}

.qb-section {
  border-color: rgba(139, 92, 246, 0.2);
}

.section-sidebar {
  width: 250px;
  flex-shrink: 0;
  border-right: 1px solid var(--border-color);
  padding-right: 1.5rem;
}

.assignment-section.collapsed .section-sidebar {
  width: 100%;
  border-right: none;
  padding-right: 0;
}

.assignment-section.collapsed .sidebar-tabs,
.assignment-section.collapsed .section-main {
  display: none;
}

.sidebar-title {
  font-size: 1.2rem;
  color: var(--text-main);
  margin-bottom: 1rem;
  font-weight: 600;
}

.toggle-title {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  cursor: pointer;
  user-select: none;
  transition: color 0.2s;
}

.toggle-title:hover {
  color: var(--accent-color);
}

.sidebar-tabs {
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}

.sidebar-tab-row {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  background: rgba(255,255,255,0.02);
  color: var(--text-muted);
  padding: 0.8rem 1rem;
  border-radius: 8px;
  transition: all 0.2s;
  border: 1px solid transparent;
  min-height: 48px;
}

.sidebar-tab-row .tab-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
  cursor: pointer;
}

.sidebar-tab-row .tab-name {
  font-size: 1rem;
  font-weight: 500;
  transition: color 0.2s;
}

.sidebar-tab-row:hover {
  background-color: var(--bg-hover);
  color: var(--text-main);
  transform: translateX(4px);
}

.sidebar-tab-row.active {
  background-color: rgba(139, 92, 246, 0.1);
  color: var(--accent-color);
  border: 1px solid rgba(139, 92, 246, 0.3);
}

.sidebar-tab-row.active .tab-progress {
  color: var(--accent-color);
  opacity: 0.8;
}

.section-main {
  flex: 1;
  min-width: 0; /* Important for flex child */
}

/* BUTTONS & INPUTS */
.practice-count-input {
  background-color: rgba(0,0,0,0.2);
  border: 1px solid var(--border-color);
  color: var(--accent-color);
  border-radius: 6px;
  padding: 0.2rem 0.5rem;
  font-size: 1rem;
  font-family: 'JetBrains Mono', monospace;
  font-weight: 600;
  width: 60px;
  text-align: center;
  transition: border-color 0.2s;
}

.practice-count-input:focus {
  outline: none;
  border-color: var(--accent-color);
  box-shadow: 0 0 0 2px rgba(139, 92, 246, 0.2);
}

.segmented-control {
  display: flex;
  background-color: rgba(0,0,0,0.3);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  overflow: hidden;
  padding: 2px;
}

.seg-btn {
  background: transparent;
  border: none;
  color: var(--text-muted);
  padding: 0.4rem 1rem;
  font-size: 0.9rem;
  font-weight: 500;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s;
}

.seg-btn:hover {
  color: var(--text-main);
}

.seg-btn.active {
  background-color: rgba(255,255,255,0.1);
  color: var(--text-main);
  box-shadow: 0 1px 3px rgba(0,0,0,0.3);
}

.refresh-btn {
  background-color: rgba(255,255,255,0.05);
  border: 1px solid var(--border-color);
  color: var(--text-main);
  border-radius: 8px;
  padding: 0.5rem 1rem;
  cursor: pointer;
  font-size: 0.9rem;
  font-weight: 500;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.refresh-btn:hover {
  background-color: rgba(255,255,255,0.1);
  transform: translateY(-1px);
}

.refresh-btn.glow {
  border-color: rgba(139, 92, 246, 0.5);
  color: var(--accent-color);
  background-color: rgba(139, 92, 246, 0.1);
  box-shadow: 0 0 15px rgba(139, 92, 246, 0.2);
}

.icon-btn, .icon-text-btn {
  background: transparent;
  border: 1px solid transparent;
  color: var(--text-muted);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 6px;
  transition: all 0.2s;
}

.icon-text-btn {
  padding: 0.4rem 0.8rem;
  border-color: var(--border-color);
  font-size: 0.85rem;
  font-weight: 500;
  gap: 0.4rem;
}

.icon-text-btn:hover, .icon-btn:hover {
  background-color: var(--bg-hover);
  color: var(--text-main);
}

/* QUESTION ROWS */
.question-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  margin-top: 1.5rem;
}

.question-row {
  border: 1px solid var(--border-color);
  border-radius: 10px;
  background: rgba(24, 24, 27, 0.4);
  transition: all 0.2s ease;
  overflow: visible; /* For radial menu */
}

.question-row:hover {
  border-color: rgba(255,255,255,0.2);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.2);
}

.question-row.is-expanded {
  border-color: var(--accent-color);
  background: rgba(24, 24, 27, 0.8);
  box-shadow: 0 0 0 1px var(--accent-color);
}

.row-main {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem 1rem;
  gap: 1rem;
}

.row-left {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  flex: 1;
  min-width: 0;
}

.question-title-link, .question-title-text {
  font-size: 1rem;
  line-height: 1.5;
  color: var(--text-main);
  text-decoration: none;
  font-weight: 400;
}

.question-title-link:hover {
  color: var(--accent-color);
}

.row-right {
  display: flex;
  align-items: center;
  gap: 1rem;
  flex-shrink: 0;
}

.review-badge {
  font-size: 1.4rem;
  font-family: 'Outfit', sans-serif;
  font-weight: 700;
  min-width: 24px;
  text-align: center;
}

.tag-difficulty {
  font-size: 0.75rem;
  padding: 0.2rem 0.6rem;
  border-radius: 20px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}
.tag-difficulty.easy { background: rgba(16, 185, 129, 0.1); color: var(--easy); }
.tag-difficulty.medium { background: rgba(245, 158, 11, 0.1); color: var(--medium); }
.tag-difficulty.hard { background: rgba(239, 68, 68, 0.1); color: var(--hard); }

/* RESPONSIVE DESIGN */
@media (max-width: 900px) {
  .top-dashboard, .assignment-section {
    flex-direction: column;
    gap: 1.5rem;
  }
  
  .dashboard-left, .section-sidebar {
    width: 100%;
    border-right: none;
    border-bottom: 1px solid var(--border-color);
    padding-right: 0;
    padding-bottom: 1.5rem;
  }
  
  .sidebar-tabs {
    flex-direction: row;
    overflow-x: auto;
    padding-bottom: 0.5rem;
  }
  
  .sidebar-tab-row {
    flex: 0 0 auto;
    min-width: 140px;
  }
}

@media (max-width: 600px) {
  .app-container {
    padding: 1rem;
  }
  
  .site-header {
    flex-wrap: wrap;
    gap: 1rem;
  }
  
  .header-actions {
    width: 100%;
    display: flex;
    justify-content: flex-start;
  }
  
  .row-main {
    flex-direction: column;
    align-items: flex-start;
  }
  
  .row-right {
    width: 100%;
    justify-content: flex-end;
    border-left: none;
    border-top: 1px solid var(--border-color);
    padding-top: 0.75rem;
    padding-left: 0;
  }
}

/* UTILS */
.color-pink { color: #f472b6; }
.color-red { color: #ef4444; }
.color-green { color: #10b981; }
.color-yellow { color: #f59e0b; }

.empty-state {
  color: var(--text-muted);
  text-align: center;
  padding: 2rem;
  border: 1px dashed var(--border-color);
  border-radius: 8px;
  background: rgba(0,0,0,0.2);
}

/* --- Toggles and Radial from old CSS --- */
.toggle-switch { position: relative; display: inline-block; width: 44px; height: 24px; }
.toggle-switch input { opacity: 0; width: 0; height: 0; }
.toggle-slider { position: absolute; cursor: pointer; top: 0; left: 0; right: 0; bottom: 0; background-color: rgba(255,255,255,0.1); border-radius: 24px; transition: .3s; }
.toggle-slider:before { position: absolute; content: ""; height: 18px; width: 18px; left: 3px; bottom: 3px; background-color: #fff; border-radius: 50%; transition: .3s; }
input:checked + .toggle-slider { background-color: var(--accent-color); }
input:checked + .toggle-slider:before { transform: translateX(20px); }

.radial-container { position: relative; display: flex; align-items: center; justify-content: center; z-index: 10; width: 18px; height: 18px; margin-right: 0.5rem; }
.radial-container input[type="checkbox"] { position: relative; z-index: 11; margin: 0; cursor: pointer; width: 100%; height: 100%; opacity: 0.5; }
.radial-container input[type="checkbox"]:hover { opacity: 1; }
.radial-btn { position: absolute; width: 28px; height: 28px; border-radius: 50%; border: none; color: #fff; font-weight: 600; font-size: 0.85rem; cursor: pointer; opacity: 0; pointer-events: none; transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1); display: flex; align-items: center; justify-content: center; top: -5px; left: -5px; z-index: 10; box-shadow: 0 4px 10px rgba(0,0,0,0.3); }
.radial-1 { background-color: var(--hard); }
.radial-2 { background-color: var(--medium); }
.radial-3 { background-color: var(--easy); }
.radial-4 { background-color: var(--accent-color); }
.radial-container.is-open .radial-btn { opacity: 1; pointer-events: auto; }
.radial-container.is-open .radial-1 { transform: translateY(-32px); }
.radial-container.is-open .radial-2 { transform: translateX(-32px); }
.radial-container.is-open .radial-3 { transform: translateX(32px); }
.radial-container.is-open .radial-4 { transform: translateY(32px); }

/* --- Inlines from old CSS --- */
.inline-review-options { display: flex; gap: 0.5rem; margin-bottom: 1rem; width: 100%; }
.inline-btn { flex: 1; padding: 0.6rem; border: none; border-radius: 6px; cursor: pointer; font-weight: 600; font-size: 0.9rem; color: #fff; transition: all 0.2s; opacity: 0.9; }
.inline-btn:hover { opacity: 1; transform: translateY(-1px); }
.btn-looked-up { background-color: var(--hard); }
.btn-hinted { background-color: var(--medium); }
.btn-solved { background-color: var(--easy); }
.btn-trivial { background-color: var(--accent-color); }

.review-badge.level-1 { color: #ff5555; text-shadow: 0 0 8px rgba(255, 85, 85, 0.4); }
.review-badge.level-2 { color: #f59e0b; text-shadow: 0 0 8px rgba(245, 158, 11, 0.4); }
.review-badge.level-3 { color: #f1c40f; text-shadow: 0 0 8px rgba(241, 196, 15, 0.4); }
.review-badge.level-4 { color: #10b981; text-shadow: 0 0 8px rgba(16, 185, 129, 0.4); }
.review-badge.level-5 { color: #8b5cf6; text-shadow: 0 0 8px rgba(139, 92, 246, 0.4); }
.review-badge.new { color: #3b82f6; text-shadow: 0 0 8px rgba(59, 130, 246, 0.4); }

.row-expanded { padding: 1rem; border-top: 1px solid var(--border-color); background: rgba(0,0,0,0.2); border-bottom-left-radius: 10px; border-bottom-right-radius: 10px; }
.hint-text { margin: 0 0 1rem 0; font-size: 0.95rem; color: var(--text-main); background: rgba(255,255,255,0.03); padding: 1rem; border-radius: 8px; border-left: 4px solid var(--accent-color); line-height: 1.5; }
.user-input-container { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; width: 100%; }
.user-hint-input, .user-answer-input { width: 100%; min-height: 40px; background: rgba(0,0,0,0.3); border: 1px solid var(--border-color); color: var(--text-main); border-radius: 8px; padding: 0.5rem; font-family: 'Outfit', sans-serif; font-size: 0.9rem; resize: vertical; transition: all 0.2s; box-sizing: border-box; }
.user-hint-input:focus { outline: none; border-color: #8b5cf6; box-shadow: 0 0 0 2px rgba(139, 92, 246, 0.2); }
.user-answer-input:focus { outline: none; border-color: #f59e0b; box-shadow: 0 0 0 2px rgba(245, 158, 11, 0.2); }

"""

with open('/home/utheo/Guesstimates_SRS_site/src/style.css', 'w') as f:
    f.write(css_content)

print("style.css rewritten successfully.")
