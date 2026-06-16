import re

# 1. Update style.css
with open('src/style.css', 'r') as f:
    css = f.read()

# Fix bottom row alignments
old_bt_tag = ".row-right > .tag-bt, .row-right > .tag-bt-placeholder { grid-column: 3; grid-row: 2; width: 100%; box-sizing: border-box; }"
new_bt_tag = ".row-right > .tag-bt, .row-right > .tag-bt-placeholder { grid-column: 3; grid-row: 2; justify-self: end; }"

old_skip_btn = ".row-right > .btn-skip { grid-column: 4; grid-row: 2; width: 100%; box-sizing: border-box; justify-content: center; }"
new_skip_btn = ".row-right > .btn-skip { grid-column: 4; grid-row: 2; justify-self: end; }"

css = css.replace(old_bt_tag, new_bt_tag)
css = css.replace(old_skip_btn, new_skip_btn)

with open('src/style.css', 'w') as f:
    f.write(css)

# 2. Update App.vue SVGs
with open('src/App.vue', 'r') as f:
    app = f.read()

old_svg_closed = '<svg v-if="!isBtSectionOpen" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M8 5v14l11-7z"/></svg>'
old_svg_open = '<svg v-else xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M7 10l5 5 5-5z"/></svg>'

new_svg_closed = '<svg v-if="!isBtSectionOpen" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>'
new_svg_open = '<svg v-else xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>'

# Replace for BT section
app = app.replace(old_svg_closed, new_svg_closed, 1)
app = app.replace(old_svg_open, new_svg_open, 1)

# Replace for QB section (they use the same SVG variables but named isQbSectionOpen)
old_qb_svg_closed = '<svg v-if="!isQbSectionOpen" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M8 5v14l11-7z"/></svg>'
old_qb_svg_open = '<svg v-else xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M7 10l5 5 5-5z"/></svg>'

new_qb_svg_closed = '<svg v-if="!isQbSectionOpen" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>'
new_qb_svg_open = '<svg v-else xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>'

app = app.replace(old_qb_svg_closed, new_qb_svg_closed, 1)
app = app.replace(old_qb_svg_open, new_qb_svg_open, 1)

with open('src/App.vue', 'w') as f:
    f.write(app)

print("SVG and CSS fixed.")
