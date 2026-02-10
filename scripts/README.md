# Program Governance Toolkit — Scripts

Lightweight Python scripts for visualizing program data and generating governance artifacts.

---

## Overview

These scripts help program managers and delivery leaders visualize key program metrics, turning raw data into actionable insights for executive communication.

- **Risk Heatmap Generator** — Visualize program risks by likelihood and impact
- **Velocity Tracker** — Track sprint/delivery velocity trends with moving averages

Both scripts are:
- **Lightweight** — Single-file, no unnecessary dependencies
- **Data-agnostic** — Work with any CSV format you have
- **Presentation-ready** — Output PNG files suitable for steering committee decks
- **Command-line friendly** — Easy integration into automation pipelines

---

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup

1. **Install dependencies:**
```bash
cd program-governance-toolkit
pip install -r scripts/requirements.txt
```

2. **Verify installation:**
```bash
python scripts/risk_heatmap_generator.py --help
python scripts/velocity_tracker.py --help
```

Both should print usage information if installed correctly.

---

## Quick Start

### Risk Heatmap Generator

**What it does:** Creates a visual heatmap of program risks, plotting each risk by likelihood (X-axis) and impact (Y-axis).

**When to use:**
- Steering committee presentations
- Risk prioritization discussions
- Go/no-go gate reviews
- Program health dashboards

**Basic usage:**
```bash
python scripts/risk_heatmap_generator.py \
  --input risks.csv \
  --output risk_heatmap.png
```

**With sample data:**
```bash
python scripts/risk_heatmap_generator.py \
  --input samples/sample_risks.csv \
  --output outputs/risk_heatmap.png
```

**CSV Format:**
```csv
description,likelihood,impact,owner,status
Supply chain delay,0.7,0.9,John Doe,Active
Team attrition,0.4,0.8,Jane Smith,Mitigating
Scope creep,0.9,0.6,Program Manager,Monitoring
```

**Required columns:**
- `description` (string) — Risk description
- `likelihood` (0.0-1.0) — Probability of risk occurring
- `impact` (0.0-1.0) — Business impact if risk occurs

**Optional columns:**
- `owner` — Risk owner name
- `status` — Current mitigation status

**Output:**
- PNG file (300 DPI, suitable for presentations)
- Color-coded by risk severity:
  - **Red (Critical):** Risk Score ≥ 60% (Likelihood × Impact)
  - **Orange (High):** Risk Score 35-59%
  - **Gold (Medium):** Risk Score 15-34%
  - **Green (Low):** Risk Score < 15%
- Bubble size represents risk score
- Includes summary statistics

**Example output:**
```
✓ Loaded 10 risks from samples/sample_risks.csv

======================================================================
RISK SUMMARY
======================================================================

Risks by Severity:
  CRITICAL:  2 risks
  HIGH:      5 risks
  MEDIUM:    2 risks
  LOW:       1 risk

Top 5 Risks (by score):
  1. Supply chain delay on hardware
     Score: 0.63 (Likelihood: 70.0% × Impact: 90.0%)
  2. Key technical architect departure
     Score: 0.57 (Likelihood: 60.0% × Impact: 95.0%)
  3. Third-party API integration delay
     Score: 0.60 (Likelihood: 75.0% × Impact: 80.0%)
  4. Data migration corruption in production
     Score: 0.47 (Likelihood: 50.0% × Impact: 95.0%)
  5. Regulatory compliance gap discovery
     Score: 0.31 (Likelihood: 35.0% × Impact: 90.0%)

Average Risk Score: 0.48

✓ Risk heatmap saved to outputs/risk_heatmap.png
```

---

### Velocity Tracker

**What it does:** Plots sprint velocity over time with trend line and moving average. Highlights deviations from planned velocity.

**When to use:**
- Sprint planning and capacity planning
- Identifying early warnings on delivery cadence
- Trend analysis (improving, stable, or declining)
- Capacity forecasting for future programs

**Basic usage:**
```bash
python scripts/velocity_tracker.py \
  --input velocity.csv \
  --output velocity_trend.png
```

**With sample data:**
```bash
python scripts/velocity_tracker.py \
  --input samples/sample_velocity.csv \
  --output outputs/velocity_trend.png
```

**CSV Format:**
```csv
sprint,story_points_completed,planned_story_points
Sprint 1,24,25
Sprint 2,22,25
Sprint 3,28,25
Sprint 4,25,25
```

**Required columns:**
- `sprint` (string) — Sprint name/number
- `story_points_completed` (number) — Actual velocity
- `planned_story_points` (number) — Target/planned velocity

**Optional parameters:**
```bash
--window 3    # Moving average window (default: 3)
--window 5    # Larger window smooths more variation
```

**Output:**
- PNG file (300 DPI, suitable for presentations)
- Blue line: Actual velocity achieved
- Purple dashed line: Planned/target velocity
- Orange dotted line: Moving average (smooth trend)
- Green shaded areas: Sprints where velocity exceeded plan
- Red shaded areas: Sprints where velocity missed plan
- Grid and reference lines for easy reading

**Example output:**
```
======================================================================
VELOCITY ANALYSIS SUMMARY
======================================================================

OVERALL METRICS:
  Total Sprints Completed:     10
  Average Actual Velocity:     25.3 points
  Average Planned Velocity:    25.0 points
  Average Variance:            +0.3 points (+1.2%)

TREND ANALYSIS:
  Last 3 Sprints Avg:          25.7 points
  First 3 Sprints Avg:         24.7 points
  Trend:                        IMPROVING

CONSISTENCY:
  Standard Deviation:          2.2 points
  Coefficient of Variation:    8.7%
  Assessment:                  EXCELLENT (very predictable)

SPRINT-BY-SPRINT DETAIL:
Sprint              Actual     Planned    Variance        Status
────────────────────────────────────────────────────────────────
Sprint 1             24.0       25.0      -1.0 (-4.0%)   ✗ MISSED
Sprint 2             22.0       25.0      -3.0 (-12.0%)  ✗ MISSED
Sprint 3             28.0       25.0      +3.0 (+12.0%)  ✓ EXCEEDED
Sprint 4             25.0       25.0      +0.0 (0.0%)    = MET
Sprint 5             26.0       25.0      +1.0 (+4.0%)   ✓ EXCEEDED
...

INSIGHTS & RECOMMENDATIONS:
  ✓  HEALTHY VELOCITY: Consistent delivery with stable/improving trend
      Team is well-calibrated and predictable
```

---

## Advanced Usage

### Risk Heatmap Generator

**Filtering high-risk items:**
```bash
# Generate heatmap, then identify critical/high risks from summary
# Use CSV filtering to focus on specific categories
awk -F',' '$2 >= 0.6 || $3 >= 0.7' risks.csv > high_priority_risks.csv
python scripts/risk_heatmap_generator.py \
  --input high_priority_risks.csv \
  --output outputs/critical_risks.png
```

**Batch processing multiple programs:**
```bash
for program in program1 program2 program3; do
  python scripts/risk_heatmap_generator.py \
    --input data/$program/risks.csv \
    --output outputs/$program/risk_heatmap.png
done
```

**Integration with RAID Log:**
1. Export RAID Log's Risk section as CSV
2. Ensure columns: description, likelihood, impact
3. Run heatmap generator
4. Include PNG in steering committee deck

---

### Velocity Tracker

**Detecting velocity degradation:**
```bash
# Generate chart for visual inspection
python scripts/velocity_tracker.py \
  --input velocity.csv \
  --output outputs/velocity.png

# If variance > 30% or recent avg < early avg, investigate
# Possible causes: scope creep, team attrition, technical debt
```

**Baseline establishment:**
```bash
# First 3 sprints: establish team baseline
# Sprints 4+: use baseline to identify deviations
# Recommend: Run this before program planning phase
```

**Capacity forecasting:**
If 10-sprint average velocity = 25 points, and remaining program scope = 250 points:
- Planned sprints needed = 250 ÷ 25 = 10 sprints
- Add 20% buffer for unknowns = 12 sprints (3 months with 2-week sprints)

---

## CSV Data Preparation

### From Jira
```bash
# Export risks from Jira custom fields
# Then transform to match expected CSV format:
# description, likelihood, impact, owner, status
```

### From Excel
1. Open spreadsheet in Excel
2. Select data range
3. Copy as CSV (File → Save As → CSV format)
4. Verify columns match expected format
5. Run script

### From Google Sheets
1. Go to File → Download → Comma Separated Values (.csv)
2. Save locally
3. Run script

### From other sources
Transform your data to match the expected CSV format:

**Risk Heatmap:**
```csv
description,likelihood,impact
Your risk description,0.7,0.9
```

**Velocity Tracker:**
```csv
sprint,story_points_completed,planned_story_points
Sprint 1,24,25
```

---

## Troubleshooting

### Error: "Module not found: matplotlib"
**Solution:** Install dependencies
```bash
pip install -r scripts/requirements.txt
```

### Error: "Input file not found"
**Solution:** Provide full path or verify file exists
```bash
# This works:
python scripts/risk_heatmap_generator.py --input /full/path/to/risks.csv --output output.png

# Verify file exists:
ls -la /path/to/risks.csv
```

### Error: "Missing required columns"
**Solution:** Check CSV headers match expected format
```bash
# View headers:
head -1 risks.csv

# Expected:
description,likelihood,impact
```

### Error: "Invalid numeric data"
**Solution:** Ensure likelihood/impact are numbers (0.0-1.0), not percentages or text
```bash
# Correct:
description,likelihood,impact
Risk A,0.7,0.9

# Incorrect (will fail):
description,likelihood,impact
Risk A,70%,90%
Risk B,high,medium
```

### Output file is very large or small
**Solution:** Image DPI is controlled by the script (300 DPI)
- Large file (~2-3 MB) is normal for 300 DPI PNG
- If too large, reduce in presentation tool
- Don't modify DPI as it affects presentation quality

---

## Integration Examples

### 1. Steering Committee Deck
```bash
# Generate heatmap from latest RAID Log
python scripts/risk_heatmap_generator.py \
  --input program_data/raid_log_risks.csv \
  --output outputs/steering_deck_attachments/risk_heatmap.png

# Embed PNG in PowerPoint or Google Slides
# Use for "Risks & Mitigations" slide
```

### 2. Program Dashboard
```bash
#!/bin/bash
# Weekly program status automation

# Update data from JIRA/Confluence
python fetch_program_data.py

# Generate charts
python scripts/risk_heatmap_generator.py \
  --input data/risks.csv \
  --output dashboard/risk_heatmap.png

python scripts/velocity_tracker.py \
  --input data/velocity.csv \
  --output dashboard/velocity.png

# Update wiki/confluence with latest charts
python update_wiki.py
```

### 3. Weekly Program Sync
```bash
# Before weekly standup, generate latest visuals
cd program-governance-toolkit
python scripts/velocity_tracker.py --input data/velocity.csv --output /tmp/velocity.png
python scripts/risk_heatmap_generator.py --input data/risks.csv --output /tmp/risks.png

# Share output images in Slack/Teams
echo "Latest program metrics ready for sync"
```

---

## Customization

### Modify colors
Edit the `SEVERITY_COLORS` dict in `risk_heatmap_generator.py`:
```python
SEVERITY_COLORS = {
    "critical": "#8B0000",      # Dark red
    "high": "#FF4500",          # Orange red
    "medium": "#FFD700",        # Gold
    "low": "#90EE90"            # Light green
}
```

### Change figure size
Modify the `figsize` parameter in `generate_heatmap()` or `generate_chart()`:
```python
fig, ax = plt.subplots(figsize=(14, 10))  # Wider for more data
```

### Adjust moving average window
```bash
python scripts/velocity_tracker.py \
  --input velocity.csv \
  --output output.png \
  --window 5  # Larger window = smoother trend line
```

---

## Contributing

Found a bug? Have an improvement idea?

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-improvement`)
3. Make your changes
4. Test with sample data
5. Submit a pull request

---

## License

MIT License — Free to use, modify, and distribute.

---

**Need help?** Check the main README.md in the repository root for more context and examples.
