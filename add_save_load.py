import re

with open('src/App.vue', 'r') as f:
    content = f.read()

# 1. Update Header Template
old_header = """    <header class="site-header">
      <button class="hamburger-btn" @click="isSidebarOpen = true">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>
      </button>
      <h1>Practice <span class="color-yellow">SQL</span></h1>
    </header>"""

new_header = """    <header class="site-header" style="display: flex; justify-content: space-between; align-items: center;">
      <div style="display: flex; align-items: center; gap: 1rem;">
        <button class="hamburger-btn" @click="isSidebarOpen = true">
          <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>
        </button>
        <h1>Practice <span class="color-yellow">SQL</span></h1>
        
        <div style="display: flex; gap: 0.5rem; margin-left: 2rem;">
          <button class="icon-text-btn" style="width: auto; padding: 0.2rem 0.6rem; border-color: var(--border-color); color: var(--text-muted);" @click="saveProgress">
            <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 0.3rem;"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"></path><polyline points="17 21 17 13 7 13 7 21"></polyline><polyline points="7 3 7 8 15 8"></polyline></svg>
            Save Progress
          </button>
          <button class="icon-text-btn" style="width: auto; padding: 0.2rem 0.6rem; border-color: var(--border-color); color: var(--text-muted);" @click="triggerLoad">
            <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 0.3rem;"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>
            Load
          </button>
          <input type="file" ref="fileInput" @change="loadProgress" accept=".json" style="display: none;" />
        </div>
      </div>
    </header>"""

content = content.replace(old_header, new_header)

# 2. Add Save/Load Logic
save_load_logic = """const fileInput = ref(null);

const saveProgress = () => {
  const data = localStorage.getItem('sql-srs-state');
  if (!data) return alert("No progress found to save!");
  const blob = new Blob([data], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `sql-srs-progress-${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  URL.revokeObjectURL(url);
};

const loadProgress = (event) => {
  const file = event.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = (e) => {
    try {
      const json = JSON.parse(e.target.result);
      if (typeof json !== 'object') throw new Error("Invalid JSON structure");
      localStorage.setItem('sql-srs-state', JSON.stringify(json));
      alert("Progress loaded successfully! Reloading page...");
      window.location.reload();
    } catch (err) {
      alert("Failed to load progress file. Make sure it's a valid JSON file.");
      console.error(err);
    }
  };
  reader.readAsText(file);
};

const triggerLoad = () => {
  if (fileInput.value) fileInput.value.click();
};

const questions = ref([])"""

content = content.replace("const questions = ref([])", save_load_logic)

with open('src/App.vue', 'w') as f:
    f.write(content)

print("Save and Load implemented.")
