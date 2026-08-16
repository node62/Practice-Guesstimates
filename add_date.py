import sys

with open('src/components/DatabaseView.vue', 'r') as f:
    content = f.read()

# 1. Add Last Reviewed header
old_header = '''            <th @click="setSort('rating')" class="sortable text-center">
              Last Rating
              <span class="sort-icon" v-if="sortKey === 'rating'">{{ sortDir === 'asc' ? '↑' : '↓' }}</span>
            </th>'''
new_header = '''            <th @click="setSort('rating')" class="sortable text-center">
              Last Rating
              <span class="sort-icon" v-if="sortKey === 'rating'">{{ sortDir === 'asc' ? '↑' : '↓' }}</span>
            </th>
            <th @click="setSort('last_review')" class="sortable text-center">
              Last Reviewed
              <span class="sort-icon" v-if="sortKey === 'last_review'">{{ sortDir === 'asc' ? '↑' : '↓' }}</span>
            </th>'''
content = content.replace(old_header, new_header)

# 2. Add Last Reviewed cell
old_cell = '''              <td class="text-center">
                <span class="rating-badge" :class="getRatingClass(q.rating)" v-if="q.rating">
                  {{ q.rating }}
                </span>
                <span class="text-muted" v-else>-</span>
              </td>'''
new_cell = '''              <td class="text-center">
                <span class="rating-badge" :class="getRatingClass(q.rating)" v-if="q.rating">
                  {{ q.rating }}
                </span>
                <span class="text-muted" v-else>-</span>
              </td>
              <td class="text-center">
                <span class="text-muted" v-if="q.last_review" style="font-size: 0.8rem">{{ formatDateTime(q.last_review) }}</span>
                <span class="text-muted" v-else>-</span>
              </td>'''
content = content.replace(old_cell, new_cell)

# 3. Colspan from 7 to 8
content = content.replace('<td colspan="7" class="p-0 border-0">', '<td colspan="8" class="p-0 border-0">')

# 4. FormatDateTime function
old_format = '''const formatPlatform = (tag) => {'''
new_format = '''const formatDateTime = (timestamp) => {
  if (!timestamp) return '-'
  const d = new Date(timestamp)
  return d.toLocaleString('en-US', { month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' })
}

const formatPlatform = (tag) => {'''
content = content.replace(old_format, new_format)

# 5. Add to enhancedQuestions
old_enhanced = '''      rating: record.last_rating || null,'''
new_enhanced = '''      rating: record.last_rating || null,
      last_review: record.last_review_date || null,'''
content = content.replace(old_enhanced, new_enhanced)

# 6. Add to sortedQuestions
old_sorted = '''      case 'rating':
        const rateMap = { 'Looked Up': 1, 'Hinted': 2, 'Solved': 3, 'Trivial': 4, null: 0 }
        valA = rateMap[a.rating]; valB = rateMap[b.rating];
        break;'''
new_sorted = '''      case 'rating':
        const rateMap = { 'Looked Up': 1, 'Hinted': 2, 'Solved': 3, 'Trivial': 4, null: 0 }
        valA = rateMap[a.rating]; valB = rateMap[b.rating];
        break;
      case 'last_review':
        valA = a.last_review || 0; valB = b.last_review || 0;
        break;'''
content = content.replace(old_sorted, new_sorted)

with open('src/components/DatabaseView.vue', 'w') as f:
    f.write(content)
