# U.S. State Energy Production Analysis

## Assignment: Interactive Choropleth Map of Energy Security

This project analyzes state-level energy production patterns to understand regional strengths and vulnerabilities for U.S. energy security.

---

## 📁 Files Included

| File | Description |
|------|-------------|
| `energy_choropleth_map.html` | **Interactive Leaflet map** - Open in browser |
| `energy_security_analysis.pdf` | **PDF submission document** with analysis |
| `state_energy_data.py` | Python module with energy production data |
| `create_energy_map_standalone.py` | Script to generate the map |
| `create_submission_pdf.py` | Script to generate the PDF |
| `fetch_eia_data.py` | Script to fetch LIVE data from EIA API |

---

## 🚀 Quick Start

### Step 1: View the Interactive Map
Open `energy_choropleth_map.html` in any web browser (Chrome, Firefox, Edge, Safari).

**Map Features:**
- Color-coded states by total energy production
- Click on state markers for detailed breakdowns
- Hover to highlight states
- Fullscreen mode available
- Legend showing energy status categories

### Step 2: Take a Screenshot for PDF
1. Open the map and zoom to show all 50 states
2. Take a screenshot:
   - **Windows**: `Win + Shift + S`
   - **Mac**: `Cmd + Shift + 4`
3. Save as PNG or JPG

### Step 3: Complete the PDF
The PDF (`energy_security_analysis.pdf`) has a placeholder for your map screenshot.

**To add your screenshot:**
1. Open PDF in Adobe Acrobat or similar editor
2. Replace the placeholder box with your screenshot
3. Update the GitHub/RPubs URL with your hosted link

---

## 🌐 Hosting Your Map (Required for Submission)

### Option A: GitHub Pages (Recommended)
```bash
# 1. Create a new GitHub repository
# 2. Upload energy_choropleth_map.html
# 3. Go to Settings > Pages
# 4. Select "main" branch, root folder
# 5. Your URL will be: https://yourusername.github.io/repo-name/energy_choropleth_map.html
```

### Option B: RPubs (for R users)
If you recreate in R, publish directly from RStudio to RPubs.

---

## 📊 Using Live EIA Data (Optional)

To fetch the most current data from the EIA API:

### 1. Get a Free API Key
1. Go to https://www.eia.gov/opendata/
2. Click "Register"
3. Enter email and accept terms
4. Your key will be emailed immediately

### 2. Update the Script
Open `fetch_eia_data.py` and replace:
```python
EIA_API_KEY = "YOUR_API_KEY_HERE"
```
With your actual API key.

### 3. Run the Script
```bash
pip install requests pandas
python fetch_eia_data.py
```

This will create `eia_state_energy_data.csv` with live data.

---

## 📐 Technical Implementation

### Libraries Used
- **Python**: folium, pandas, branca, reportlab
- **JavaScript**: Leaflet.js (via Folium)
- **Data Source**: EIA State Energy Data System (SEDS)

### Color Palette (Colorblind-Accessible)
- 🟡 Yellow (#fde725): Minimal production (<200 TBtu)
- 🟢 Green (#5ec962): Low production (200-500 TBtu)
- 🔵 Teal (#21918c): Moderate production (500-1500 TBtu)
- 🔵 Blue (#3b528b): High production (1500-3500 TBtu)
- 🟣 Purple (#440154): Highest production (>3500 TBtu)

### Data Structure
Production values are in **Trillion BTU (TBtu)**.

Key metrics per state:
- Total energy production
- Production by source (coal, natural gas, crude oil, nuclear, renewables)
- Percentage breakdown by source
- Net energy position (producer vs. consumer)
- Import dependency percentage
- State-specific vulnerabilities

---

## 📝 Written Analysis Summary

### Paragraph 1: Regional Patterns
The analysis reveals stark geographic disparities, with Texas producing over 18,500 TBtu annually. The Gulf Coast (TX, LA, OK) and Appalachian regions (PA, WV, WY) dominate fossil fuel production, while Northeastern states show import dependencies exceeding 90%.

### Paragraph 2: Policy Implications
Key recommendations include:
1. Enhance grid interconnections between regions
2. Accelerate renewable development in import-dependent states
3. Strengthen infrastructure resilience in major production states
4. Support workforce transition in coal-dependent regions

---

## 📚 Data Sources

- **EIA SEDS**: https://www.eia.gov/state/seds/
- **EIA State Profiles**: https://www.eia.gov/state/
- **EIA API**: https://www.eia.gov/opendata/

---

## 🔧 Regenerating Files

### Regenerate the Map
```bash
pip install folium pandas branca
python create_energy_map_standalone.py
```

### Regenerate the PDF
```bash
pip install reportlab
python create_submission_pdf.py
```

---

## ❓ Troubleshooting

**Map not loading?**
- Try a different browser
- Check that JavaScript is enabled
- Ensure you have internet connection (map tiles load from web)

**PDF placeholder not editable?**
- Use Adobe Acrobat Pro, Preview (Mac), or an online PDF editor
- Alternatively, screenshot the map and combine in Google Docs/Word, then export to PDF

**API errors?**
- Verify your API key is correct
- Check EIA API status at https://www.eia.gov/opendata/
- Ensure you haven't exceeded rate limits (100 requests/hour)

---

## 📄 License

This analysis uses public domain data from the U.S. Energy Information Administration. The Census Bureau requests citation as the source for geographic boundary data.

---

*Created for Data Visualization Assignment*
*Data as of 2023*
