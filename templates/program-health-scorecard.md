# Program Health Scorecard Template

**Program:** [Program Name]
**Period:** [Month/Quarter]
**Last Updated:** [Date]
**Program Manager:** [Name]

---

## Executive Summary (One-Pager)

**Overall Status:** 🟢 ON TRACK / 🟡 AT RISK / 🔴 CRITICAL

| Dimension | Current | Previous | Trend | Status |
|-----------|---------|----------|-------|--------|
| **Schedule** | On Track (+3 days) | On Track | ↔️ Stable | 🟢 GREEN |
| **Budget** | 87% spent, 85% planned | 76% spent | ↗️ Improving | 🟢 GREEN |
| **Quality** | 3 open critical issues | 5 open | ↗️ Improving | 🟡 AMBER |
| **Resources** | 92% utilization | 88% utilization | → Stable | 🟢 GREEN |
| **Stakeholders** | 4.2/5 satisfaction | 3.8/5 satisfaction | ↗️ Improving | 🟢 GREEN |
| **Risk Exposure** | 2 RED, 8 AMBER | 3 RED, 7 AMBER | ↗️ Improving | 🟡 AMBER |

**Key Achievements This Period:**
- ✓ [Specific milestone completed on/ahead of schedule]
- ✓ [Specific quality gate passed / defect reduction achieved]
- ✓ [Specific stakeholder or team achievement]

**Items Requiring Attention:**
- ⚠️ [Specific issue with owner and mitigation status]
- ⚠️ [Specific risk escalation with owner]

**Decisions Needed:**
→ [Specific decision or approval from sponsor]

---

## 1. Schedule Health

**Target Completion Date:** [Date]
**Current Phase:** [Phase Name] — [X]% Complete
**Overall Program Progress:** [X]% Complete

### Schedule Metrics

| Metric | Target | Current | Status |
|--------|--------|---------|--------|
| Schedule Variance | 0 days | +3 days (favorable) | 🟢 GREEN |
| % Milestones On-Time | 100% | 95% | 🟡 AMBER |
| Current Buffer | +5 days | +3 days | 🟡 AMBER |
| Critical Path Health | No delays | No delays | 🟢 GREEN |

### Phase Progress

| Phase | Planned Duration | % Complete | Status | Key Deliverables |
|-------|------------------|-----------|--------|-------------------|
| **Phase 1: Planning** | 4 weeks | 100% | ✓ COMPLETE | Requirements, Scope, Schedule |
| **Phase 2: Design** | 6 weeks | 67% | ⏳ IN PROGRESS | Architecture, UI/UX, Tech Specs |
| **Phase 3: Build** | 12 weeks | 0% | 🔄 PENDING | Features, API integrations, Data layer |
| **Phase 4: Testing** | 4 weeks | 0% | 🔄 PENDING | Test results, defect closure, Sign-off |
| **Phase 5: Deploy** | 2 weeks | 0% | 🔄 PENDING | Go-live, Training, Cutover |

### Upcoming Milestones (Next 90 Days)

| Milestone | Planned Date | Current Forecast | Owner | Status |
|-----------|--------------|------------------|-------|--------|
| Phase 2 Design Gate | Feb 15 | Feb 12 (3d early) | [Name] | 🟢 ON TRACK |
| Infrastructure Ready | Feb 28 | Mar 5 (5d late) | [Name] | 🟡 AT RISK |
| Phase 3 Development Starts | Mar 1 | Mar 8 (pending gate) | [Name] | 🟡 PENDING |
| 1st Integration Ready | Apr 15 | Apr 15 | [Name] | 🟢 ON TRACK |
| UAT Opens | May 1 | May 8 (7d late) | [Name] | 🟡 AT RISK |

### Schedule Variance Analysis

**Current Variance:** +3 days (favorable)

**Reasons for Favorable Variance:**
- Phase 1 workshops ran 2 days shorter than planned (efficient requirements gathering)
- Early vendor response on API contracts (+1 day saved)

**Risks to Schedule (See RAID Log for details):**
- **R-002:** Vendor integration delay could push Phase 3 start by 5 days
- **I-001:** QA staffing bottleneck could delay testing start by 7-10 days
- **D-001:** Infrastructure provisioning delay could impact Phase 2 gate

**Mitigation Status:**
- Contingency dev started in parallel (reduces R-002 impact by ~60%)
- Contract QA hiring underway; fills expected gap in 2 weeks
- Expedited infrastructure request submitted; confirmation expected by end of week

### Schedule Narrative
Currently maintaining a +3 day buffer, which is healthy given that Phase 3 (Build) has the most schedule risk. The main concern is QA resource leveling, which we're addressing through contract hiring. Infrastructure provisioning is a secondary risk, but Ops team is escalating internally.

If R-002 (vendor delay) materializes, Phase 3 would start ~1 week late, which could compress the buffer. However, contingency development mitigates this risk by ~60%.

**Recommendation:** Continue weekly schedule reviews. Escalate infrastructure delays to sponsor if confirmation isn't received by [date].

---

## 2. Budget Health

**Total Approved Budget:** $[Amount]
**Total Spent to Date:** $[Amount] ([X]%)
**Forecast at Completion (FAC):** $[Amount] ([X]% of budget)
**Variance:** $[Amount] ([X]% — Favorable / Adverse)

### Budget Metrics

| Metric | Target | Current | Status |
|--------|--------|---------|--------|
| Budget Utilization | 80-90% | 87% | 🟢 GREEN |
| Cost Performance Index (CPI) | >1.0 | 0.98 | 🟡 AMBER |
| Contingency Remaining | >10% | 8% | 🟡 AMBER |
| Cost Variance | <$50K | +$35K | 🟢 GREEN |

### Spend by Category

| Category | Budgeted | Spent | % Spent | Remaining | FAC | Variance |
|----------|----------|-------|---------|-----------|-----|----------|
| **Personnel** | $[amt] | $[amt] | XX% | $[amt] | $[amt] | [+/-] |
| **Contractors** | $[amt] | $[amt] | XX% | $[amt] | $[amt] | [+/-] |
| **Tools/Licenses** | $[amt] | $[amt] | XX% | $[amt] | $[amt] | [+/-] |
| **Infrastructure** | $[amt] | $[amt] | XX% | $[amt] | $[amt] | [+/-] |
| **Vendor Services** | $[amt] | $[amt] | XX% | $[amt] | $[amt] | [+/-] |
| **Contingency** | $[amt] | $[amt] | XX% | $[amt] | $[amt] | [+/-] |
| **TOTAL** | $[amt] | $[amt] | XX% | $[amt] | $[amt] | [+/-] |

### Key Cost Drivers

**Favorable Variances:**
- ✓ Personnel costs: $15K under due to delayed contractor ramp (offset by quality risk — see Quality section)
- ✓ Infrastructure: $20K favorable due to vendor volume discount negotiated in Phase 1

**Adverse Variances:**
- ✗ Tools/Licenses: $8K over due to additional dev tools needed for new architecture
- ✗ Contingency used: $25K of $50K contingency allocated (50% used at 67% program completion)

### Monthly Spend Trend

| Month | Planned | Actual | Variance | Cumulative Spent | Cumulative % |
|-------|---------|--------|----------|------------------|--------------|
| January | $[amt] | $[amt] | [+/-] | $[amt] | XX% |
| February | $[amt] | $[amt] | [+/-] | $[amt] | XX% |
| March (Projected) | $[amt] | $[amt] (forecast) | [+/-] | $[amt] | XX% |
| April (Projected) | $[amt] | $[amt] (forecast) | [+/-] | $[amt] | XX% |

### Contingency Status

**Total Contingency:** $[Amount] ([X]% of budget)
**Used Contingency:** $[Amount] ([X]%)
**Remaining Contingency:** $[Amount] ([X]%)
**Burn Rate:** $[Amount]/week

**Contingency Allocation:**
| Use | Amount | Status | Approval |
|-----|--------|--------|----------|
| Extended Phase 1 (requirements rework) | $[amt] | ✓ Used | Sponsor approved Jan 10 |
| Additional test infrastructure | $[amt] | ✓ Used | Sponsor approved Jan 25 |
| QA contractor acceleration | $[amt] | ⏳ Approved, pending spend | Sponsor approved Feb 1 |
| Reserve for risk mitigation | $[amt] | 🔄 Unallocated | Available for escalations |

### Budget Narrative

The program is currently tracking at 87% budget utilization at 67% program completion, which is reasonable and indicates we're spending appropriately relative to work completed. CPI is slightly under 1.0 (0.98), suggesting we're getting slightly less value per dollar spent—primarily due to rework in Phase 1 and additional tools acquisition.

The contingency burn is on track, but we're at 50% contingency usage at 67% completion, which is a concern. The Build phase (Phase 3) carries the highest uncertainty in the budget, as it includes critical integrations and infrastructure that could exceed estimates.

**Risk:** If R-002 (vendor delay) occurs, contingency development could add $30-50K to costs. If I-001 (QA bottleneck) requires extended contractor engagement, that's another $20-30K.

**Mitigation:** Currently holding $25K in reserve. All new spending requires sponsor pre-approval. Weekly budget reviews in place.

**Recommendation:** Tighten cost controls in Phase 3. Require change control approval for any spend exceeding $10K. Revisit vendor contract terms to reduce risk of scope creep charges.

---

## 3. Quality Metrics

**Target Quality Level:** High (Production-ready by Phase 5)
**Current Quality Status:** On Track with minor concerns

### Quality Metrics Dashboard

| Metric | Target | Current | Status | Trend |
|--------|--------|---------|--------|-------|
| Test Coverage | >85% | 78% | 🟡 AMBER | ↗️ Improving |
| Critical Defects | 0 | 3 | 🟡 AMBER | ↗️ Improving |
| Medium Defects | <5 | 8 | 🟡 AMBER | ↘️ Declining |
| Code Review Pass Rate | >95% | 94% | 🟡 AMBER | ↔️ Stable |
| Requirements Traceability | 100% | 96% | 🟡 AMBER | ↗️ Improving |
| Documentation Completion | 100% | 88% | 🟡 AMBER | ↗️ Improving |

### Defect Status

**Open Critical Defects:** 3

| ID | Description | Phase | Owner | Target Close Date | Status |
|----|-------------|-------|-------|-------------------|--------|
| D-001 | Login timeout not handling session refresh | Dev | [Dev Lead] | Feb 8 | In Fix |
| D-002 | Payment API integration missing error handling | Dev | [Dev Lead] | Feb 10 | Code Review |
| D-003 | Batch process fails on large data sets | Dev | [Dev Lead] | Feb 15 | Investigation |

**Open Medium Defects:** 8 (Listed in backlog, prioritized for Phase 4 Testing)

**Defect Trend:**
- Week 1: 2 critical defects
- Week 2: 4 critical defects
- Week 3: 3 critical defects (improvement)
- Forecast at Phase 4 Gate: 0 critical defects

### Code Quality Metrics

| Metric | Current | Target | Status |
|--------|---------|--------|--------|
| Code Coverage | 78% | 85% | 🟡 AMBER |
| Cyclomatic Complexity | 6.2 (avg) | <6.0 | 🟡 AMBER |
| Code Review Turnaround | 24 hours | <12 hours | 🟡 AMBER |
| Technical Debt | $[Amount] | <$[Amount] | 🟢 GREEN |

### Test Coverage by Module

| Module | Target | Current | Status |
|--------|--------|---------|--------|
| Authentication | 90% | 85% | 🟡 AMBER |
| Payment Processing | 95% | 92% | 🟡 AMBER |
| Reporting | 80% | 78% | 🟡 AMBER |
| Admin Console | 75% | 72% | 🟡 AMBER |
| **Overall** | **85%** | **78%** | 🟡 AMBER |

### Quality Narrative

Quality is currently on track, but we're behind on test coverage and have a few critical defects that need closure before Phase 4. The good news: defect trend is improving (down from 4 to 3 critical defects this week), and the team is being diligent about code reviews.

**Key Concerns:**
1. Test coverage is 7 points behind target. QA staffing bottleneck is directly impacting this (see I-001 in RAID Log).
2. Code review turnaround is longer than target, which could become a bottleneck as Build phase accelerates.

**Mitigation:**
- Contract QA engineers starting next week (should improve coverage by 5+ points by Phase 4)
- Implementing code review SLA to improve turnaround
- Daily standup focus on critical defect closure

**Recommendation:** Prioritize test coverage improvement. Delay non-critical feature work if needed to get test coverage to 85% by Phase 3 gate review.

---

## 4. Resource Utilization

**Total Team Size:** [X] people
**Planned Utilization:** 90-95%
**Current Utilization:** 92%
**Satisfaction Score:** 3.8/5 (Moderate concern for burnout)

### Team Composition

| Role | Planned | Current | % Utilized | Status |
|------|---------|---------|-----------|--------|
| Program Manager | 1.0 FTE | 1.0 FTE | 100% | 🟢 ON TRACK |
| Business Analyst | 2.0 FTE | 1.8 FTE | 90% | 🟡 AMBER |
| Solution Architect | 1.5 FTE | 1.3 FTE | 87% | 🟡 AMBER |
| Lead Developer | 2.0 FTE | 2.0 FTE | 100% | 🟢 ON TRACK |
| Developers | 6.0 FTE | 5.5 FTE | 92% | 🟡 AMBER |
| QA Engineers | 2.5 FTE | 1.8 FTE | 72% | 🔴 RED |
| DevOps/Infra | 1.5 FTE | 1.2 FTE | 80% | 🟡 AMBER |
| Business SME | 1.0 FTE | 0.8 FTE | 80% | 🟡 AMBER |
| **TOTAL** | **17.5 FTE** | **15.4 FTE** | **88%** | 🟡 AMBER |

### Resource Gaps

**Critical Gaps:**
- 🔴 QA Engineering: 0.7 FTE shortage (40% gap)
- 🟡 Business Analyst: 0.2 FTE shortage (10% gap)
- 🟡 Business SME: 0.2 FTE shortage (20% gap)

**Impact:**
- QA shortage is directly impacting test coverage and Phase 4 readiness (see Quality section and I-001 in RAID Log)
- BA and SME gaps causing requirements clarification delays

**Mitigation:**
- Contract QA engineers hired; start next week (should close 80% of gap)
- BA workload being redistributed; Solution Architect taking on additional requirements work
- SME participation being scheduled more strategically (weekly deep-dives instead of ad-hoc)

### Skill Gaps

| Skill | Needed | Available | Gap | Mitigation |
|-------|--------|-----------|-----|-----------|
| New Platform Framework | 3 people trained | 2 trained | 1 person | Training scheduled for next sprint |
| API Security | 2 people | 1 person | 1 person | Contractor specialist being hired |
| Data Migration | 1 person | 0 people | 1 person | Vendor providing migration lead |

### Team Health & Burnout Risk

**Utilization Risk Level:** 🟡 MODERATE

| Indicator | Score | Status | Concern |
|-----------|-------|--------|---------|
| Avg Hours/Week | 48 hours | 🟡 MODERATE | Overtime tracking |
| Satisfaction Score | 3.8/5 | 🟡 MODERATE | Some burnout signals |
| Turnover Risk | 2 people flagged | 🟡 MODERATE | 1 senior dev considering external offer |
| Unplanned Absences | 5% | 🟡 MODERATE | Above target of 2-3% |

**Mitigation Actions:**
- Weekly check-ins with at-risk team members (senior dev, 1 QA lead)
- Workload rebalancing in progress
- Mentoring time protected (not allowed to be pre-empted)
- Team morale event scheduled for end of Phase 2

---

## 5. Stakeholder Satisfaction

**Target Satisfaction:** >4.0/5 across all stakeholder groups
**Current Average:** 4.1/5 (Improving)

### Stakeholder Satisfaction Scores

| Stakeholder Group | Current | Previous Month | Trend | Status |
|-------------------|---------|-----------------|-------|--------|
| Executive Sponsors | 4.5/5 | 4.3/5 | ↗️ Improving | 🟢 GREEN |
| Business Users (Operations) | 4.0/5 | 3.6/5 | ↗️ Improving | 🟢 GREEN |
| IT Operations | 3.8/5 | 3.5/5 | ↗️ Improving | 🟡 AMBER |
| Finance | 4.2/5 | 4.0/5 | ↗️ Improving | 🟢 GREEN |
| Vendor Partners | 3.9/5 | 4.2/5 | ↘️ Declining | 🟡 AMBER |
| Project Delivery Team | 3.7/5 | 3.5/5 | ↗️ Improving | 🟡 AMBER |

### Key Feedback Themes

**Positive:**
- ✓ "Clear communication from PM and delivery team" — Exec Sponsors
- ✓ "Good progress on schedule and transparency" — Finance
- ✓ "More engaged than typical projects" — Operations

**Concerns:**
- ✗ "Lack of clarity on infrastructure readiness" — IT Operations
- ✗ "Slow response from vendor on API questions" — Delivery Team
- ✗ "Team working too hard; concerned about quality" — Project Team

### Engagement Activities This Period

| Activity | Target Audience | Frequency | Last Executed | Status |
|----------|-----------------|-----------|---------------|--------|
| Steering Committee Briefing | Executives | Monthly | Jan 27 | 🟢 DONE |
| Town Hall Update | All Stakeholders | Monthly | Jan 20 | 🟢 DONE |
| Business User Sessions | Operations | Bi-weekly | Feb 1 (upcoming) | ⏳ SCHEDULED |
| IT Ops Deep-Dive | Infrastructure | Monthly | Jan 15 | 🟢 DONE |
| Executive Sponsor 1:1 | Sponsor | Weekly | Ongoing | 🟢 ON TRACK |

### Stakeholder Actions for Next Period

**For Executives:**
- Continue monthly steering committee briefings (high satisfaction here)
- Escalation path for decisions clear; maintain weekly sponsor sync

**For Business Users:**
- Increase UAT planning activities (only 3 months to go-live)
- Identify super-users for training delivery
- Monthly business user sessions starting Feb 1

**For IT Ops:**
- Weekly infrastructure status briefing (address confidence gap)
- Early access to technical architecture for feedback
- Involve in Phase 2 gate design review

**For Vendor:**
- Escalate API delivery timeline concern (3 vendors are asking where the API is)
- Weekly touchpoint meeting to unblock any vendor issues
- Clarify integration expectations and testing plan

---

## 6. Risk Exposure

**Overall Risk Level:** 🟡 AMBER
**Active Risks:** 2 RED, 8 AMBER, 3 GREEN
**Top Risk:** Vendor Platform Delay (R-002)

### Risk Summary

| Risk ID | Description | Likelihood | Impact | RAG | Trend | Owner |
|---------|-------------|-----------|--------|-----|-------|-------|
| R-001 | Key SME departure | 0.6 | 0.9 | 🔴 RED | ↘️ Improving | [Name] |
| R-002 | Vendor API delay | 0.7 | 0.8 | 🔴 RED | ↔️ Stable | [Name] |
| R-003 | Budget cut (economic) | 0.4 | 1.0 | 🟡 AMBER | ↔️ Monitoring | [Name] |
| R-004 | Scope creep | 0.9 | 0.7 | 🟡 AMBER | ↔️ Active | [Name] |
| R-005 | Data migration issues | 0.5 | 1.0 | 🟡 AMBER | ↔️ Testing | [Name] |
| R-006 | Compliance discovery | 0.3 | 1.0 | 🟢 GREEN | ↗️ Resolved | [Name] |
| R-007 | Resource conflicts | 0.6 | 0.6 | 🟡 AMBER | ↔️ Managing | [Name] |

### Risk Heat Map

```
                LOW              HIGH
                LIKELIHOOD       LIKELIHOOD
        │                │
HIGH    │ R-003           │ R-002
        │ (Budget)        │ (Vendor)
        │                 │ R-001
IMPACT  │ R-006           │ (SME)
        │                 │
        │                 │
LOW     │                 │ R-004
        │                 │ (Scope)
        │ R-007           │
        │ (Resource)      │ R-005
        │                 │ (Data)
        └─────────────────┘
```

### Mitigation Status

**R-001 (SME Departure) — 🔴 RED:**
- Likelihood: 0.6 | Impact: 0.9 | Risk Score: 0.54 (CRITICAL)
- Mitigation: Cross-training started; retention bonus offered; backup SME identified
- Status: Improving (likelihood down from 0.8 to 0.6 with incentives)
- Target: Move to AMBER by end of Phase 2

**R-002 (Vendor Delay) — 🔴 RED:**
- Likelihood: 0.7 | Impact: 0.8 | Risk Score: 0.56 (CRITICAL)
- Mitigation: Weekly vendor syncs; parallel contingency development; contingency dev 60% complete
- Status: Stable (contingency reduces impact to 0.3 if needed)
- Target: Vendor confirms Feb 8 API delivery date → move to AMBER

**Top 5 by Risk Score:**
1. R-002 (0.56) — Vendor delay
2. R-001 (0.54) — SME departure
3. R-005 (0.50) — Data migration issues
4. R-003 (0.40) — Budget cut
5. R-004 (0.36) — Scope creep

### Risk Trend

- Week 1 (Kickoff): 1 RED, 5 AMBER, 4 GREEN
- Week 2: 2 RED, 6 AMBER, 4 GREEN (R-002 escalated)
- Week 3: 2 RED, 8 AMBER, 3 GREEN (R-007 added; R-006 resolved)
- **Current trend:** Risk exposure stable overall, but critical risks (R-001, R-002) require continued focus

---

## Scorecard Summary & Recommendations

### Overall Health Assessment

| Dimension | Status | Confidence | Action Required |
|-----------|--------|------------|-----------------|
| **Schedule** | 🟢 GREEN | High | Continue monitoring Phase 3 start date |
| **Budget** | 🟢 GREEN | High | Tighten controls in Build phase |
| **Quality** | 🟡 AMBER | Medium | Hire QA resources; improve test coverage |
| **Resources** | 🟡 AMBER | Medium | Manage burnout risk; close skill gaps |
| **Stakeholders** | 🟢 GREEN | High | Maintain engagement; address IT Ops concerns |
| **Risk** | 🟡 AMBER | Medium | Monitor R-001 & R-002 weekly |

### Program Health Narrative

The program is **ON TRACK overall** with solid progress in Phase 2 (Design). Schedule is favorable (+3 days buffer), budget is healthy (87% utilization at 67% completion), and stakeholder satisfaction is improving.

**Main Concerns:**
1. **QA Resource Gap** — Most critical issue. Directly impacting test coverage and team morale. Mitigation (contract hires) underway; should resolve in 2 weeks.
2. **Vendor API Delay Risk** — Contingency development is mitigating this, but it remains a high-likelihood, high-impact risk. Requires weekly vendor engagement.
3. **Team Burnout** — Utilization at 92% with emerging burnout signals. Workload rebalancing needed; monitor at-risk personnel.

**Strengths:**
- ✓ Strong communication and transparency (stakeholder feedback)
- ✓ Proactive risk management (RAID Log being actively updated)
- ✓ Favorable schedule performance (buffer growing, not shrinking)
- ✓ Executive alignment and sponsorship (high satisfaction)

### Recommended Actions (Next 30 Days)

**Immediate (This Week):**
1. Finalize contract QA engineer onboarding (close R-001 gap)
2. Vendor API timeline confirmation meeting (resolve R-002 uncertainty)
3. Team morale check-in (address burnout signals)

**Short-term (Next 2-4 Weeks):**
1. Phase 2 design gate review (on track for Feb 15)
2. Test coverage push (target 85% by Phase 3 start)
3. IT Ops infrastructure readiness review (improve confidence)
4. Code review process optimization (reduce turnaround time)

**Medium-term (Next 30-60 Days):**
1. Phase 3 (Build) kickoff planning (resource allocation confirmed)
2. UAT preparation (business user engagement ramping)
3. Risk review focus: R-001 & R-002 movement to AMBER status

### Escalations

**None currently escalated to Executive Sponsor.** The following items are being monitored and may require escalation if status changes:
- R-002 (Vendor delay) — Escalate if API delivery date pushed past Feb 15
- I-001 (QA bottleneck) — Escalate if contract hiring delayed past Feb 8
- Burnout signals — Escalate if any team departures occur

---

## Historical Trend (Previous 3 Months)

| Metric | Month 1 | Month 2 | Month 3 (Current) | Trend |
|--------|---------|---------|-------------------|-------|
| Schedule Variance | +5 days | +4 days | +3 days | ↘️ Using buffer |
| Budget Variance | +$50K | +$20K | +$35K | ↗️ Improving |
| Test Coverage | — | 65% | 78% | ↗️ Improving |
| Critical Defects | — | 6 | 3 | ↗️ Improving |
| Stakeholder Satisfaction | — | 3.8/5 | 4.1/5 | ↗️ Improving |
| Risk RED Items | — | 1 | 2 | ↘️ More risks visible |

**Interpretation:** Overall trajectory is positive. Program started in Phase 1 (Planning) with limited data. As we've progressed into Phase 2 (Design), we have better visibility into quality and risks. The additional RED risks identified (R-001, R-002) were likely hiding before Phase 1 was complete. This is expected and indicates the program team is doing good risk identification work.

---

## How to Use This Scorecard

- **For Program Manager:** Use this as the source of truth for program status. Update weekly. Share with delivery team for alignment.
- **For Executive Sponsor:** Use this to stay informed and spot trends. Deep-dive into AMBER items. Escalate RED items immediately.
- **For Steering Committee:** Use for monthly review. Pair with RAID Log for detailed risk assessment. Use to inform go/no-go gate decisions.
- **For PMO/Portfolio:** Use to roll up program status into portfolio dashboards. Benchmark against other programs.

---

**End of Program Health Scorecard**
