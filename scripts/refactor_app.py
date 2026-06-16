import re

with open('src/App.vue', 'r') as f:
    app = f.read()

# Header and Logo
app = app.replace("SQL SRS", "Practice Guesstimates")
app = app.replace('<a href="#" class="active">SQL</a>', '<a href="#" class="active">Guesstimates</a>')

# Data Import
app = app.replace("import questionsData from './data.json'", "import questionsData from './guesstimates_data.json'")

# State keys
app = app.replace("'sql-srs-", "'gs-srs-")

# Remove BT sections
app = re.sub(r'<!-- BT Assignments Section -->.*?<!-- Question Bank Section -->', '<!-- Guesstimates Section -->', app, flags=re.DOTALL)

# Refactor the Question Bank Section into Guesstimates Section
# We'll just replace 'qb' variables with 'gs' equivalents to keep logic intact, but update the tabs
app = app.replace("qbTabs", "gsTabs")
app = app.replace("activeQbTabs", "activeGsTabs")
app = app.replace("qbTypes", "gsFilters")
app = app.replace("qbPracticeCount", "gsPracticeCount")
app = app.replace("activeQbQueue", "activeGsQueue")
app = app.replace("appliedQbFilters", "appliedGsFilters")
app = app.replace("showQbHints", "showGsHints")
app = app.replace("localQbRadials", "localGsRadials")
app = app.replace("qbNeedsRefresh", "gsNeedsRefresh")
app = app.replace("qbStarredNeedsRefresh", "gsStarredNeedsRefresh")
app = app.replace("qbStarredPracticeCount", "gsStarredPracticeCount")
app = app.replace("isQbStarredSectionOpen", "isGsStarredSectionOpen")

# Replace default tabs
app = app.replace(
    "['leetcode-sql-50', 'data-lemur', 'hackerrank', 'stratascratch', 'Miscellaneous']",
    "['handwritten', '180dc']"
)
app = app.replace(
    "['leetcode-sql-50', 'data-lemur', 'hackerrank', 'stratascratch']",
    "['handwritten', '180dc']"
)
app = app.replace(
    "['Starred', 'leetcode-sql-50', 'data-lemur', 'hackerrank', 'stratascratch', 'Miscellaneous']",
    "['Starred', 'handwritten', '180dc']"
)

# Replace UI Labels
app = app.replace("Question Bank", "Guesstimates")
app = app.replace("qbRevised", "hwRevised")
app = app.replace("qbNew", "hwNew")
app = app.replace("btRevised", "dcRevised") # We will replace the BT revised string in today stats

with open('src/App.vue', 'w') as f:
    f.write(app)

print("App.vue partially refactored.")
