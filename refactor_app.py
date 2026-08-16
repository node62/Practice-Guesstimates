import os
import re

app_file = '/home/utheo/Guesstimates_SRS_site/src/App.vue'

with open(app_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Remove inline style from header
content = content.replace('<header class="site-header" style="display: flex; justify-content: space-between; align-items: center;">', '<header class="site-header">')

# Header right buttons container
content = content.replace('<div style="display: flex; gap: 0.5rem; margin-left: 2rem;">', '<div class="header-actions" style="display: flex; gap: 0.5rem; margin-left: auto;">')

# Remove inline width from icon-text-btn inside header
content = content.replace('style="width: auto; padding: 0.2rem 0.6rem; border-color: var(--border-color); color: var(--text-muted);"', '')

# Remove inline style from top-dashboard
content = content.replace('<div class="top-dashboard" style="margin-bottom: 2rem;">', '<div class="top-dashboard">')

# Timer button clean up (remove hardcoded colors and borders so it inherits glassmorphism)
timer_btn_old = """style="background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.15); border-radius: 6px; color: #fff; padding: 8px 12px; cursor: pointer; text-align: left; display: flex; justify-content: space-between; align-items: center; font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; transition: background 0.2s;\""""
timer_btn_new = """class="refresh-btn" style="width: 100%; justify-content: space-between; font-family: 'JetBrains Mono', monospace;\""""
content = content.replace(timer_btn_old, timer_btn_new)

# Remove main-header inline styles
content = content.replace('<div class="main-header" style="justify-content: space-between;">', '<div class="main-header">')
content = content.replace('<div class="main-header" style="margin-top: 0.5rem; justify-content: flex-start;">', '<div class="main-header" style="justify-content: flex-start; flex-wrap: wrap; gap: 1rem;">')

# Ensure question list has no rigid margin-top
content = content.replace('<div class="question-list" style="margin-top: 1rem;">', '<div class="question-list">')

with open(app_file, 'w', encoding='utf-8') as f:
    f.write(content)

print("App.vue refactored successfully.")
