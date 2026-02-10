# RAID Log Template

**Program:** [Program Name]
**Period:** [Month/Quarter]
**Last Updated:** [Date]
**Owner:** [Program Manager Name]

---

## Overview

This RAID (Risks, Assumptions, Issues, Dependencies) Log is the single source of truth for program health. It is updated weekly and reviewed in real-time as conditions change. Each entry is tracked until resolution or escalation.

**RAG Status Legend:**
- 🟢 **GREEN** — Mitigated, on track, or resolved
- 🟡 **AMBER** — Escalation path defined, mitigation in progress
- 🔴 **RED** — Urgent, requires immediate action

---

## RISKS

**Definition:** Potential future events that could negatively impact the program. Tracked by likelihood and impact.

| Risk ID | Description | Likelihood | Impact | RAG | Owner | Mitigation | Target Resolution | Status | Last Updated |
|---------|-------------|-----------|--------|-----|-------|-----------|-------------------|--------|--------------|
| R-001 | Key subject matter expert (SME) departure mid-program | 0.6 | 0.9 | 🟡 | [PM Name] | Cross-training backup SME; retention bonus offered | Q2 2025 | In Mitigation | 2025-01-15 |
| R-002 | Third-party vendor misses platform integration deadline | 0.7 | 0.8 | 🟡 | [Delivery Lead] | Weekly check-ins with vendor; parallel contingency dev | Q1 2025 | In Mitigation | 2025-01-18 |
| R-003 | Budget cut mid-program due to economic downturn | 0.4 | 1.0 | 🟡 | [Executive Sponsor] | Prioritized feature roadmap; cost optimization plan ready | Q1 2025 | Monitoring | 2025-01-10 |
| R-004 | Scope creep from stakeholder requests | 0.9 | 0.7 | 🟡 | [PM Name] | Change control process; scope freeze at Phase 2 gate | Q2 2025 | Active Management | 2025-01-16 |
| R-005 | Data migration corruption affecting production | 0.5 | 1.0 | 🟡 | [Technical Architect] | Detailed migration plan; test in staging; rollback procedure | Q1 2025 | Testing | 2025-01-18 |
| R-006 | Regulatory compliance gap discovered late | 0.3 | 1.0 | 🟢 | [Compliance Lead] | Early compliance review completed; all gaps identified and remediated | Q1 2025 | Resolved | 2025-01-08 |
| R-007 | Resource leveling conflict across portfolio | 0.6 | 0.6 | 🟡 | [PMO Director] | Portfolio prioritization meeting scheduled; resource reallocation plan | Q1 2025 | In Planning | 2025-01-14 |

---

## ASSUMPTIONS

**Definition:** Statements believed to be true that underpin the program plan. If they prove false, the program is at risk.

| Assumption ID | Description | Validation Method | Assumption Owner | Target Validation Date | Status | Notes |
|---------------|-------------|-------------------|------------------|----------------------|--------|-------|
| A-001 | Executive sponsor will provide final sign-off on architecture by Jan 31 | Steering committee sign-off | [Sponsor Name] | 2025-01-31 | 🟢 On Track | Sponsor confirmed availability. Design review scheduled Jan 28. |
| A-002 | Business users will be available 20% of their time for UAT | UAT participation tracking | [Business Lead] | 2025-02-15 | 🟡 At Risk | One key stakeholder on leave Feb-Mar. Requesting alternate. |
| A-003 | Current infrastructure supports 10x load scaling without upgrades | Load testing results | [Infrastructure Lead] | 2025-02-28 | 🟢 Validated | Preliminary testing shows 8x capacity. Further validation in progress. |
| A-004 | Third-party API will be production-ready by Q2 2025 | API availability confirmation | [Vendor PM] | 2025-04-01 | 🟡 Monitored | Vendor reports 2-week delay possible. Contingency plan drafted. |
| A-005 | Team will adopt new development framework with < 5% ramp-up loss | Sprint velocity tracking | [Tech Lead] | 2025-03-31 | 🟢 On Track | First sprint with framework: 85% of baseline velocity. Improving. |

---

## ISSUES

**Definition:** Current problems that are actively impacting the program. Require immediate resolution or escalation.

| Issue ID | Description | Priority | Impact | RAG | Owner | Resolution Plan | Target Date | Status | Last Updated |
|----------|-------------|----------|--------|-----|-------|-----------------|-------------|--------|--------------|
| I-001 | Quality assurance bottleneck delaying testing phase | HIGH | 0.8 | 🔴 | [QA Lead] | Hire 2 contract QA engineers; streamline test scripts | 2025-02-01 | Hiring in Progress | 2025-01-18 |
| I-002 | Design approval delays blocking front-end development | MEDIUM | 0.6 | 🟡 | [Design Lead] | Daily design-dev sync; pre-approval of component library | 2025-01-25 | Weekly Sync Started | 2025-01-17 |
| I-003 | Conflicting requirements between Finance and Operations teams | HIGH | 0.7 | 🔴 | [PM Name] | Joint requirements workshop scheduled; arbitration with CFO if needed | 2025-01-20 | Workshop Scheduled | 2025-01-18 |
| I-004 | Database schema changes causing data layer rework | MEDIUM | 0.7 | 🟡 | [Tech Architect] | Schema finalization meeting; lock requirements by Jan 25 | 2025-01-25 | In Design Review | 2025-01-16 |
| I-005 | Communication gaps between distributed teams causing rework | MEDIUM | 0.5 | 🟢 | [Delivery Manager] | Implemented daily standup rotation; shared decision log | 2025-02-01 | Improvement Evident | 2025-01-15 |

---

## DEPENDENCIES

**Definition:** External or internal factors that the program depends on to progress. Blocking if not met.

| Dependency ID | Description | Depends On | Provides To | Target Date | Owner | Status | Risk |
|----------------|-------------|-----------|-------------|------------|-------|--------|------|
| D-001 | Platform team delivers API contract | Platform Team | Integration Team | 2025-02-15 | [Platform PM] | 🟡 Delayed 1 week | Could delay integration testing by 1 sprint |
| D-002 | Infrastructure provisioning for staging environment | Ops/Infrastructure | QA & Dev Teams | 2025-01-22 | [Ops Manager] | 🟢 On Track | Minor: could add 3 days if hardware unavailable |
| D-003 | Executive steering committee budget approval | Steering Committee | Program Continuation | 2025-01-27 | [Sponsor] | 🟢 Confirmed | None: already approved in principle |
| D-004 | Security clearance for vendor personnel | HR/Security | Vendor Team Access | 2025-02-01 | [Security Officer] | 🟡 Slow Processing | 2-week delay would push dev start to Phase 2 |
| D-005 | Data migration tooling POC from vendor | Vendor | Migration Team | 2025-03-01 | [Vendor PM] | 🟢 In Development | Low: fallback manual migration available |
| D-006 | Compliance audit completion for go-live readiness | Compliance Team | Go-Live Decision | 2025-04-15 | [Compliance Lead] | 🟢 On Schedule | Low: parallel workstream; ahead of schedule |

---

## Summary Dashboard

### Risk Heat Map
| High Likelihood × High Impact | High Impact Only | High Likelihood Only |
|-----|-----|-----|
| • Supply chain (R-002) | • Budget cut (R-003) | • Scope creep (R-004) |
| • Key person departure (R-001) | • Data migration (R-005) | • Resource conflict (R-007) |
| | • Compliance (discovered, mitigated) | |

### Current Status
- **Total Active Items:** 21 (7 Risks, 5 Assumptions, 5 Issues, 4 Dependencies)
- **RED Items:** 2 (both with active resolution plans)
- **AMBER Items:** 11 (all with mitigation in progress)
- **GREEN Items:** 8 (resolved or on track)

### This Week's Actions
1. **I-001 (QA Bottleneck):** HR to present 3 contract QA candidates by COB Thursday
2. **I-003 (Requirements Conflict):** Workshop with Finance/Ops teams on Monday 10 AM
3. **R-001 (Key SME Risk):** Cross-training plan kicks off; first shadow session scheduled
4. **D-001 (API Contract):** Follow-up call with Platform PM to confirm Feb 8 revised target

---

## Process Notes

### Updating the RAID Log
- **Frequency:** Weekly or as conditions change
- **Review Meeting:** Every Monday 10 AM with delivery leads
- **Escalation Threshold:** Any RED item or new HIGH-priority issues reported within 24 hours to Executive Sponsor
- **Archive:** Resolved items moved to archive section after 1 month with resolution notes

### RAG Status Definitions
- **GREEN:** Fully mitigated, resolved, or no longer a threat. Can be archived.
- **AMBER:** Known risk/issue with mitigation plan in place. Requires continued monitoring. Escalate if mitigation effectiveness questions arise.
- **RED:** Critical and immediate action required. Escalate to sponsor. Update daily until resolved or moved to AMBER.

### Change Log
| Date | Change | By |
|------|--------|-----|
| 2025-01-18 | Updated R-002, I-001, I-003; Added D-005 | [PM Name] |
| 2025-01-15 | Resolved R-006 (Compliance); Archived A-obsolete items | [PM Name] |
| 2025-01-10 | Initial RAID Log creation for Program kickoff | [PM Name] |

---

## Templates for New Entries

### New Risk Template
```
| R-### | [Specific risk description. What could go wrong? When? Who's affected?] | [0.0-1.0] | [0.0-1.0] | 🟢/🟡/🔴 | [Owner Name] | [How we reduce likelihood or impact] | [Target date] | [Current state] | [Date] |
```

### New Issue Template
```
| I-### | [What's broken now? How does it affect the schedule/budget/quality?] | [HIGH/MEDIUM/LOW] | [0.0-1.0] | 🟢/🟡/🔴 | [Owner Name] | [Step-by-step resolution steps] | [Target date] | [Current state] | [Date] |
```

### New Assumption Template
```
| A-### | [What are we assuming is true? If false, what breaks?] | [How we'll verify] | [Owner] | [When to validate] | [Status] | [Notes] |
```

### New Dependency Template
```
| D-### | [What do we need from outside the program?] | [Who provides it?] | [Who uses it?] | [When needed] | [Owner] | [Current status] | [If missed, what breaks?] |
```

---

## Example RAID Log Evolution

**Week 1 (Kickoff):**
- 4 major risks identified
- 5 key assumptions documented
- 2 critical dependencies flagged

**Week 4 (Mid-Phase 1):**
- Risk R-001 escalated from AMBER to RED → mitigation ramped up
- Assumption A-002 challenged in team standup → validation accelerated
- New Issue I-003 surfaced → escalated immediately

**Week 8 (Phase 1 Gate):**
- R-001 moved to AMBER (SME retention confirmed)
- A-002 validated (UAT schedule confirmed)
- I-003 resolved → root cause was miscommunication (solved with joint process)
- 3 new risks identified from Phase 1 learnings

This iterative, honest updating of RAID Log ensures the program team is always aligned on what could derail delivery and what's actively being done about it.

---

**End of RAID Log Template**
