import re

# 1. index.html
with open('index.html', 'r') as f:
    html = f.read()
html = html.replace("<title>SQL SRS site</title>", "<title>Practice Guesstimates</title>")
with open('index.html', 'w') as f:
    f.write(html)

# 2. QuestionCard.vue
with open('src/components/QuestionCard.vue', 'r') as f:
    qc = f.read()
qc = re.sub(r'<!-- Difficulty tag -->\s*<span class="tag-difficulty"[^>]*>\s*\{\{\s*question\.difficulty[^}]*\}\}\s*</span>', '', qc, flags=re.DOTALL)
with open('src/components/QuestionCard.vue', 'w') as f:
    f.write(qc)

# 3. HeatMap.vue
with open('src/components/HeatMap.vue', 'r') as f:
    hm = f.read()
hm = hm.replace('background-color: #5e4512;', 'background-color: #0f3b5e;')
hm = hm.replace('background-color: #966315;', 'background-color: #1a689f;')
hm = hm.replace('background-color: #d68518;', 'background-color: #2596be;')
hm = hm.replace('background-color: #ffa116;', 'background-color: #4a9eff;')
hm = hm.replace('color: #111;', 'color: #fff;')
with open('src/components/HeatMap.vue', 'w') as f:
    f.write(hm)

print("index, questioncard, heatmap fixed")
