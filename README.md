# Curriculum Dashboard

A modern, interactive dashboard built with Next.js to visualize and search curriculum data from Excel files. This application provides a comprehensive view of course information with powerful search, filtering, and data visualization capabilities.

## Features

### 📊 **Overview Dashboard**
- Quick statistics cards showing total courses, credits, and hours
- Visual charts displaying:
  - Core vs Elective course distribution
  - Course categories breakdown
  - Semester-wise distribution table

### 📚 **Searchable Course Table**
- Real-time search functionality
- Multiple filter options:
  - Filter by course type (Core/Elective)
  - Filter by semester
  - Filter by category
- Displays comprehensive course details:
  - Course name and level
  - Lecture, Tutorial, and Practical hours
  - Credits and total hours

### 📈 **Analytics Section**
- **Distribution by Class Type**: Bar charts showing lecture, practical, project, and internship hours across semesters
- **Pie Charts**: Visual breakdown of total hours by class type and category
- **Core vs Elective Analysis**: Semester-wise comparison of core and elective courses
- **Category Distribution**: Line charts tracking technology, science, math, humanities, and other courses
- **Detailed Tables**: Comprehensive data tables with all analytics

### 🎨 **Modern UI/UX**
- Clean, professional design with Tailwind CSS
- Fully responsive layout (mobile, tablet, desktop)
- Smooth animations and transitions
- Mobile-friendly sidebar with overlay
- Color-coded badges and indicators

## Tech Stack

- **Framework**: Next.js 15 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Charts**: Recharts
- **Icons**: Lucide React
- **Data Processing**: Python (pandas, openpyxl)

## Getting Started

### Prerequisites

- Node.js 18+ installed
- npm or yarn package manager
- Python 3 (for data extraction)

### Installation

1. **Navigate to the dashboard-app directory**:
   ```bash
   cd dashboard-app
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start the development server**:
   ```bash
   npm run dev
   ```

4. **Open your browser**:
   Navigate to [http://localhost:3000](http://localhost:3000)

## Project Structure

```
dashboard-app/
├── app/
│   ├── page.tsx              # Main application page
│   ├── layout.tsx            # Root layout
│   └── globals.css           # Global styles
├── components/
│   ├── Sidebar.tsx           # Navigation sidebar
│   ├── Header.tsx            # Dashboard header
│   ├── Overview.tsx          # Overview dashboard
│   ├── CourseTable.tsx       # Searchable course table
│   └── Analytics.tsx         # Analytics visualizations
├── public/
│   └── data.json            # Extracted curriculum data
├── package.json
└── tsconfig.json
```

## Usage

### Navigation
- Use the sidebar to switch between Overview, Courses, and Analytics views
- On mobile, tap the menu icon to open the sidebar

### Searching Courses
1. Go to the "Courses" tab
2. Type in the search box to find courses by name
3. Use the dropdown filters to narrow results by type, semester, or category

### Viewing Analytics
- The Analytics tab provides comprehensive visualizations
- Hover over charts for detailed information
- Scroll down to see detailed data tables

## Building for Production

```bash
npm run build
npm start
```

This will create an optimized production build and start the server.

## Customization

### Changing Colors
Edit the Tailwind classes in the component files. Main colors used:
- Blue (`blue-600`): Primary color
- Green (`green-600`): Secondary/success color
- Purple (`purple-600`): Accent color
- Orange (`orange-600`): Highlight color

## Troubleshooting

### Data not loading
- Ensure `data.json` exists in `dashboard-app/public/`
- Check browser console for errors
- Verify the JSON format matches expected structure

### Charts not rendering
- Ensure Recharts is installed: `npm install recharts`
- Check that data arrays are not empty

## License

This project is open source and available under the MIT License.
