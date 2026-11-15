# 📊 Program Governance Toolkit

**Battle-tested templates and tools for enterprise program delivery**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Markdown](https://img.shields.io/badge/Markdown-100%-brightgreen.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## Why This Exists

After managing **$25M+ in programs** across BFSI, SaaS, and EdTech—and leading teams through digital transformations, platform migrations, and complex enterprise delivery—I've distilled 20 years of delivery leadership into a lightweight, battle-tested toolkit.

This isn't theoretical PMO best practices. These are the frameworks, templates, and scripts I've used to:
- Keep $25M+ in programs on track
- De-risk enterprise transformations
- Communicate status to executive teams without drowning in process
- Scale delivery teams from 7 to 100+ people
- Ship on time, under budget, with quality intact

The toolkit is **intentionally light**. No bloatware. No Gantt charts. Just the core artifacts that actually drive decision-making and reduce friction in complex programs.

---

## What's Inside

### Templates (Ready-to-Use)
- **RAID Log** (`raid-log-template.md`) — Risk, Assumption, Issue, Dependency tracking. The single source of truth for program health.
- **Steering Committee Deck Outline** (`steering-committee-deck-outline.md`) — Structure for executive communication. Consistent format, no surprises.
- **Program Health Scorecard** (`program-health-scorecard.md`) — At-a-glance view of Schedule, Budget, Quality, Resources, Stakeholders, and Risk.
- **Stakeholder Mapping Matrix** (`stakeholder-mapping-matrix.md`) — Power/Interest grid to identify who matters and when.
- **Retrospective Template** (`retrospective-template.md`) — Lightweight sprint and program retros to capture learnings without bloat.

### Tools (Lightweight Scripts)
- **Risk Heatmap Generator** (`scripts/risk_heatmap_generator.py`) — Visualize risks by likelihood and impact. Turns CSV into actionable heat maps.
- **Velocity Tracker** (`scripts/velocity_tracker.py`) — Plot sprint velocity trends. Spot early warnings on delivery cadence. Detect when velocity dips and why.

---

## Who This Is For

- **Program Managers** — Running multi-team enterprise delivery. Need templates that fit into existing cadences.
- **Delivery Heads** — Leading large initiatives. Want lightweight governance without bureaucracy.
- **PMO Directors** — Standardizing how programs are managed across your organization. Use these as starting templates.
- **Scrum Masters at Scale** — Managing dependencies and risks across multiple teams.
- **Enterprise Architects** — Tracking program health alongside technical deliverables.

---

## Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/Satyapraveenv/program-governance-toolkit.git
cd program-governance-toolkit
```

### 2. Use Templates
All templates are in `/templates/`. Copy them into your program:
```bash
# Copy the RAID log template to your program folder
cp templates/raid-log-template.md my-program/RAID-Log.md

# Use the steering committee deck outline for your next executive update
cp templates/steering-committee-deck-outline.md my-program/Steering-Committee-Deck.md
```

### 3. Run the Scripts
Install dependencies:
```bash
pip install -r scripts/requirements.txt
```

**Generate a Risk Heatmap:**
```bash
python scripts/risk_heatmap_generator.py --input risks.csv --output risk_heatmap.png
```

Sample CSV format:
```csv
description,likelihood,impact
Supply chain delay,0.7,0.9
Team attrition,0.4,0.8
Scope creep,0.9,0.6
```

**Track Velocity:**
```bash
python scripts/velocity_tracker.py --input velocity.csv --output velocity_trend.png
```

Sample CSV format:
```csv
sprint,story_points_completed,planned_story_points
Sprint 1,24,25
Sprint 2,22,25
Sprint 3,28,25
Sprint 4,25,25
```

### 4. Customize for Your Program
- Edit templates to match your org's terminology
- Adjust color schemes in Python scripts for your brand
- Add your own fields to RAID Log and Scorecard as needed

---

## Templates Guide

### RAID Log
**Use this for:** Weekly program health checks, risk escalations, dependency management
- Track all Risks, Assumptions, Issues, Dependencies in one place
- Prioritize by severity and likelihood
- Assign owners and due dates
- Update weekly or as status changes

### Steering Committee Deck
**Use this for:** Executive updates, board reviews, go/no-go decisions
- Keep the structure consistent across programs
- Focus on decisions required, not details
- Use the scorecard and RAID log for backup data

### Program Health Scorecard
**Use this for:** Weekly status, portfolio reporting, trend analysis
- One-page view of all critical metrics
- Red/Amber/Green (RAG) status
- Track month-over-month changes

### Stakeholder Mapping
**Use this for:** Planning communication cadence and escalation paths
- Identify champions, influencers, resistors
- Tailor engagement by stakeholder type

### Retrospective Template
**Use this for:** Sprint retros, phase gates, program closure
- Celebrate wins
- Document what to stop, start, continue
- Create action items with owners

---

## Scripts Guide

### Risk Heatmap Generator
Visualizes your RAID log's risks on a 2x2 matrix (Likelihood × Impact).

**What it does:**
- Reads a CSV of risks
- Plots each risk as a bubble on the heat map
- Color-codes by severity (Green → Red)
- Outputs a PNG ready for presentations

**Why use it:**
- Executives understand visuals faster than tables
- Quickly identifies "critical path" risks
- Helps prioritize which risks to mitigate

### Velocity Tracker
Plots sprint velocity over time with a trend line.

**What it does:**
- Reads sprint velocity data from CSV
- Calculates moving average
- Highlights deviations from planned velocity
- Outputs a PNG for stakeholder reviews

**Why use it:**
- Spot delivery cadence issues early
- Adjust plans based on capacity reality
- Show trends to executives (not just one sprint)

---

## Example Workflow

**Monday 8 AM — Weekly Program Sync:**
1. Update RAID Log with new risks/issues from the weekend
2. Review Program Health Scorecard
3. Flag any Red items for escalation

**Wednesday 2 PM — Risk Review with Delivery Leads:**
1. Generate Risk Heatmap from updated RAID Log
2. Discuss top 5 risks with mitigation owners
3. Decide on escalations to steering committee

**Friday 3 PM — Steering Committee Prep:**
1. Fill in Steering Committee Deck Outline
2. Attach heat maps and scorecard
3. Prepare 2-3 key decisions for the committee

**Sprint Retrospective (Every 2 weeks):**
1. Run retro using template
2. Capture action items in RAID Log
3. Update Velocity Tracker with latest data

---

## Pro Tips

1. **Keep RAID Log alive** — It's your single source of truth. Update it in real-time, not just for steering committee prep. Distribute a weekly summary to the team.

2. **Scorecard is for trend-spotting** — Don't chase perfection. Aim for directional accuracy. Month-over-month changes matter more than absolute precision.

3. **Heat maps work for conversations** — Use them in real-time meetings to ask "Why is this risk High Impact?" and "What's our mitigation?"

4. **Velocity is a capacity signal, not a KPI** — Don't gamify it. Use it to spot when the team is over-committed or burnt out.

5. **Retros are for the team, not for executives** — Keep them honest. Create a safe space to discuss what broke and why.

6. **Tailor communication by audience** — Steering committees get the one-pager. Delivery leads get the RAID Log. Teams get transparency and support.

---

## Contributing

This toolkit is designed to evolve. If you've used these templates in your programs and found better formats, improvements, or new tools that work:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-improvement`)
3. Commit your changes
4. Push to the branch (`git push origin feature/my-improvement`)
5. Open a Pull Request

All contributions welcome. This is meant to be a community resource.

---

## About the Author

**Satya Praveen Vemuri** — Program Manager, Delivery Leader, Enterprise Architect

20+ years delivering large-scale enterprise programs across BFSI, SaaS, and EdTech. Expertise in:
- Complex program management (PMI-PgMP)
- Digital transformation and platform migrations
- Building and scaling delivery organizations
- Enterprise governance and risk management
- Agile at scale (SAFe, LeSS, Kanban)

Connect on LinkedIn: [linkedin.com/in/satyapraveen](https://linkedin.com/in/satyapraveen)

---

## License

MIT License — See [LICENSE](LICENSE) file for details.

Free to use, modify, and distribute. Attribution appreciated but not required.

---

## FAQ

**Q: Do I need Jira to use these templates?**
A: No. These are format-agnostic. Use Markdown files, Google Docs, Excel, Jira—whatever fits your workflow.

**Q: Can I customize the templates?**
A: Absolutely. They're meant to be starting points. Add fields, remove sections, adjust RAG criteria for your context.

**Q: Do the Python scripts work on Windows/Mac/Linux?**
A: Yes. Any Python 3.8+ environment works. See `scripts/requirements.txt`.

**Q: What if my organization already has templates?**
A: Use these as a benchmark. Ask: "Are we tracking the same things? Are we communicating status consistently? Are we missing anything?"

**Q: Can I use this for small projects?**
A: Yes, but probably scale it down. RAID Log works for 5-person teams. Steering committee deck might be overkill for a 2-week sprint.

---

**Last Updated:** January 2025

Feedback? Issues? Ideas? Open an issue on GitHub or reach out on LinkedIn.
