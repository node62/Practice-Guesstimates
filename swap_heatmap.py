import sys

with open('src/components/HeatMap.vue', 'r') as f:
    content = f.read()

content = content.replace('/* LeetCode brand yellow/orange heatmap colors */', '/* Guesstimates brand blue heatmap colors */')
content = content.replace('.heatmap-cell.level-1 { background-color: #0f3b5e; }', '.heatmap-cell.level-1 { background-color: #1e3a8a; }')
content = content.replace('.heatmap-cell.level-2 { background-color: #1a689f; }', '.heatmap-cell.level-2 { background-color: #2563eb; }')
content = content.replace('.heatmap-cell.level-3 { background-color: #2596be; }', '.heatmap-cell.level-3 { background-color: #3b82f6; }')
content = content.replace('.heatmap-cell.level-4 { background-color: #4a9eff; }', '.heatmap-cell.level-4 { background-color: #60a5fa; }')

old_text_css = '''/* Improve text contrast on lighter backgrounds */
.heatmap-cell.level-2 .cell-text,
.heatmap-cell.level-3 .cell-text,
.heatmap-cell.level-4 .cell-text {
  color: #fff;
}'''

new_text_css = '''/* Improve text contrast on lighter backgrounds */
.heatmap-cell.level-1 .cell-text,
.heatmap-cell.level-2 .cell-text,
.heatmap-cell.level-3 .cell-text,
.heatmap-cell.level-4 .cell-text {
  color: #000;
}'''

content = content.replace(old_text_css, new_text_css)

with open('src/components/HeatMap.vue', 'w') as f:
    f.write(content)
