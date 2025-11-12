# 🎓 Curriculum Dashboard - Complete Guide

## ✨ What You Have

A **fully functional, modern web application** that transforms your Excel curriculum data into an interactive dashboard with:

- ✅ **Real-time Search** - Find any course instantly
- ✅ **Advanced Filters** - Filter by type, semester, category
- ✅ **Beautiful Charts** - 5 different visualizations
- ✅ **Responsive Design** - Works on all devices
- ✅ **Professional UI** - Modern, clean interface

---

## 🚀 Running the Dashboard

### Option 1: Quick Start (Recommended)
```bash
cd /home/swayam/Desktop/baggi-dashboard/dashboard-app
npm run dev
```
Then open: http://localhost:3000

### Option 2: From Scratch
```bash
cd /home/swayam/Desktop/baggi-dashboard/dashboard-app
npm install
npm run dev
```

---

## 📊 Dashboard Sections

### 1️⃣ Overview (Home)
**What it shows:**
- Total courses, credits, and hours
- Core vs Elective pie chart
- Course categories bar chart
- Semester distribution table

**Best for:**
- Quick summary of curriculum
- Understanding course distribution
- Seeing overall structure

---

### 2️⃣ Courses (Searchable Table)
**Features:**
- **Search Box**: Type to find courses by name
- **Type Filter**: All / Core / Elective
- **Semester Filter**: All / Sem-1 to Sem-8
- **Category Filter**: All / Technology / Science / Math / Humanities / Others

**How to use:**
1. Type course name (e.g., "Data")
2. Select filters from dropdowns
3. See filtered results instantly
4. Results count updates automatically

**Table columns:**
- Course name and level
- Semester
- Type (Core/Elective badge)
- Category
- L (Lecture hours)
- T (Tutorial hours)
- P (Practical hours)
- Credits
- Total hours

---

### 3️⃣ Analytics (Visualizations)
**Charts included:**

1. **Class Type Distribution Bar Chart**
   - Shows Lecture, Practical, Project, Internship hours
   - Broken down by semester
   - Stacked bars for easy comparison

2. **Total Hours Pie Charts**
   - By class type (left)
   - By category (right)
   - Percentage breakdown
   - Interactive tooltips

3. **Core vs Elective Bar Chart**
   - Semester-wise comparison
   - Side-by-side bars
   - Clear visual difference

4. **Category Trend Line Chart**
   - Technology, Science, Math, Humanities, Others
   - Shows progression across semesters
   - Multiple colored lines

5. **Detailed Data Tables**
   - Exact numbers for all charts
   - Easy to read format
   - Hover effects

---

## 📱 Using on Mobile

### Opening the Menu
- Tap the **☰** icon in top-left corner
- Sidebar slides in from left
- Tap outside or **✕** to close

### Navigation
- All 3 tabs work the same
- Search and filters fully functional
- Charts resize automatically
- Tables scroll horizontally if needed

### Tips
- Rotate to landscape for better chart viewing
- Use two fingers to zoom on charts
- Scroll smoothly through analytics

---

## 🎨 Understanding the Colors

### Type Badges
- **Blue** = Core courses
- **Green** = Elective courses

### Statistics Cards
- **Blue** = Courses count
- **Green** = Credits total
- **Purple** = Hours total
- **Orange** = Core courses

### Charts
- **Blue** = Primary data (Core, Lecture, Technology)
- **Green** = Secondary data (Elective, Practical, Science)
- **Orange** = Tertiary data (Project, Math)
- **Red** = Special data (Internship, Humanities)
- **Purple** = Others category

---

## 🔍 Search Examples

Try these searches in the Courses tab:

1. **"Data"** - Finds Data Structures, Data Science, etc.
2. **"Engineering"** - Shows all engineering courses
3. **"Lab"** - Lists all laboratory courses
4. **"Elective"** - (Use filter instead)
5. **"Python"** - Finds Python programming course

### Combining Search + Filters
Example 1:
- Search: "Engineering"
- Type: Core
- Semester: Sem-1
- Result: Core engineering courses in Sem-1

Example 2:
- Search: (empty)
- Type: Elective
- Category: Technology
- Result: All technology electives

---

## 📈 Reading the Analytics

### Distribution by Class Type
- **High lecture hours** = Theory-heavy semester
- **High practical hours** = Lab-intensive semester
- **Project hours** = Capstone projects
- **Internship hours** = Industry exposure

### Core vs Elective
- **Higher core %** = Foundation semesters (1-4)
- **Higher elective %** = Specialization semesters (5-7)
- **100% elective** = Professional electives phase

### Category Distribution
- **Technology spike** = Technical courses peak
- **Science constant** = Basic sciences throughout
- **Math decline** = Math in early semesters
- **Humanities scattered** = Soft skills distribution

---

## 🛠️ Customization Guide

### Changing the Theme Color
Find and replace in component files:

**Current blue theme** → **Your color**
```
blue-600 → red-600 (for red theme)
blue-100 → red-100
blue-50 → red-50
```

Files to edit:
- `components/Sidebar.tsx`
- `components/Header.tsx`
- `components/Overview.tsx`
- `components/CourseTable.tsx`

### Adding a New Filter
In `components/CourseTable.tsx`:

1. Add state: `const [filterNew, setFilterNew] = useState('All')`
2. Get unique values: `const uniqueNew = useMemo(...)`
3. Add to filter logic: `const matchesNew = ...`
4. Add dropdown in JSX

### Adding a Chart
In `components/Analytics.tsx`:

1. Import chart type from Recharts
2. Prepare data: `const newData = analytics.data.map(...)`
3. Add chart JSX in a new `<div>` section
4. Style with Tailwind classes

---

## 🔄 Updating Data

### When you update the Excel file:

```bash
# Step 1: Extract new data
cd /home/swayam/Desktop/baggi-dashboard
python3 extract_data.py

# Step 2: Refresh browser
# Press Ctrl+R (Windows/Linux) or Cmd+R (Mac)
```

The dashboard will automatically load the new data!

---

## 🚀 Deployment Options

### Option 1: Vercel (Easiest)
1. Push code to GitHub
2. Import to Vercel
3. Deploy (free)

### Option 2: Local Server
```bash
npm run build
npm start
```
Access on network: http://192.168.0.124:3000

### Option 3: Docker
Create `Dockerfile`:
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY . .
RUN npm install
RUN npm run build
CMD ["npm", "start"]
```

---

## 📚 File Structure Explained

```
baggi-dashboard/
│
├── Dashboards.xlsx          # Your original Excel file
├── extract_data.py           # Python script to convert Excel → JSON
│
├── README.md                 # Full documentation
├── QUICK_START.md           # Quick start guide
├── PROJECT_SUMMARY.md       # Project overview
└── THIS_FILE.md             # Complete usage guide
│
└── dashboard-app/           # Next.js Application
    │
    ├── app/
    │   ├── page.tsx         # Main app (tab switching, data loading)
    │   ├── layout.tsx       # Page layout & metadata
    │   └── globals.css      # Global styles
    │
    ├── components/
    │   ├── Sidebar.tsx      # Left navigation menu
    │   ├── Header.tsx       # Top header with stats
    │   ├── Overview.tsx     # Overview tab content
    │   ├── CourseTable.tsx  # Courses tab content
    │   └── Analytics.tsx    # Analytics tab content
    │
    ├── public/
    │   └── data.json        # Extracted curriculum data
    │
    └── package.json         # Dependencies & scripts
```

---

## 🎯 Pro Tips

1. **Bookmark the page** - Add to browser favorites
2. **Use keyboard shortcuts** - Tab to navigate filters
3. **Export data** - Right-click table → Copy
4. **Print analytics** - Use browser print (Ctrl+P)
5. **Share filters** - Copy URL with filters applied (future feature)

---

## ❓ FAQ

**Q: Can I add more courses?**
A: Yes! Update Excel → Run extract_data.py → Refresh browser

**Q: Can I change colors?**
A: Yes! Edit Tailwind classes in component files

**Q: Can I export the filtered table?**
A: Copy table data, or add export button (future feature)

**Q: Can I save favorite filters?**
A: Not yet, but easy to add with localStorage

**Q: Works offline?**
A: Yes, once loaded! (Add PWA for full offline support)

**Q: Can I print?**
A: Yes! Use browser print function (Ctrl+P)

---

## 🎉 Success Metrics

Your dashboard successfully displays:
- ✅ 54 courses
- ✅ 8 semesters
- ✅ 5 chart types
- ✅ 3 filter types
- ✅ Real-time search
- ✅ 100% Excel data coverage

---

## 📞 Support

**Issues?**
1. Check `QUICK_START.md` for common fixes
2. Read `README.md` for detailed docs
3. Check browser console for errors (F12)

**Want to extend?**
1. Check component files for examples
2. Follow TypeScript patterns
3. Use existing components as templates

---

## 🎊 You're All Set!

You now have a production-ready curriculum dashboard with:
- Modern, professional design
- Full search and filter capabilities
- Comprehensive data visualizations
- Mobile-responsive layout
- Easy-to-maintain codebase

**Enjoy your dashboard!** 🚀📊

---

*Created with Next.js 15, TypeScript, Tailwind CSS, and Recharts*
*Data extracted from Dashboards.xlsx*
