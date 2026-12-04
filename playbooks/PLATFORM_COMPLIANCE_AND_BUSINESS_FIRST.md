# Platform compliance and business-first policy

**Status:** Owner decision — mandatory for all current and future ForestMusic applications (2026-12-03).  
**Scope:** Platform rules (Google Play, RuStore, etc.), applicable law, and binding advertising-network requirements — applied to maximize legitimate business value.

## Objective

Maximize legitimate business value, advertising revenue, distribution and product growth **while complying with**:

1. Mandatory platform requirements  
2. Applicable laws  
3. Binding advertising network requirements  

## Decision hierarchy

| Priority | Kind | Action |
|----------|------|--------|
| 1 | Explicit mandatory requirements (`MUST`, `SHALL`, `REQUIRED`) | **Comply** |
| 2 | Explicit prohibitions (`MUST NOT`, `PROHIBITED`) | **Comply** |
| 3 | Recommendations (`SHOULD`, `RECOMMENDED`) | **Evaluate** against ForestMusic business interests |
| 4 | Optional requirements | Choose the **most commercially beneficial** compliant approach |
| 5 | Undefined / undocumented scenarios | Prioritize ForestMusic business interests unless another **binding** requirement prohibits the approach |

## No speculative restrictions

Agents and auditors **must not**:

- Invent platform requirements  
- Convert recommendations into mandatory requirements  
- Add restrictions solely because an AI auditor considers them “safer”  
- Treat a hypothetical moderation risk as a confirmed policy violation  
- Require paid compliance services unless necessity is established with evidence  
- Restrict monetization, advertising frequency, functionality or geographic distribution without a **documented** reason  

AI-generated opinions, unsupported assumptions and generic “best practices” are **not** authoritative policy sources.

## Evidence required for every proposed *mandatory* restriction

Each proposed mandatory compliance restriction must include:

1. **Official source URL**  
2. **Exact applicable requirement** (quote or precise paraphrase of the binding text)  
3. **Applicability** to our actual implementation  
4. **Classification:** mandatory · recommended · optional · undefined  
5. **Business impact**  
6. **Minimal necessary remediation**

If any of these are missing, the proposal is **not** a confirmed mandatory restriction — treat it as opinion or unresolved risk.

## Confirmed violations vs unresolved external risks

| Class | Meaning | Release impact |
|-------|---------|----------------|
| **Confirmed violation** | Binding requirement applies; current product fails it | **Release blocker** until remediated or owner waives with documented legal basis |
| **Unresolved external risk** | Uncertainty, vendor opacity, speculative reviewer reaction, or residual legal interpretation | **Escalate to owner** — **not** automatically a release blocker |
| **Recommendation / optional** | Non-binding guidance | Adopt only when net business value is positive |

Do **not** silently promote unresolved risks or recommendations into blockers.

## Advertising (primary revenue)

- Advertising is a **primary** ForestMusic revenue source.  
- Advertising availability is **enabled by default** wherever permitted.  
- Do **not** introduce a voluntary global advertising kill switch.  
- Personalization consent and analytics consent remain **independent** from advertising availability wherever legally and technically permitted.  
- Optimize advertising revenue within **documented** platform and network rules (see [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md)).

## How agents must use this playbook

1. Read this file before proposing any new compliance restriction or monetization cut.  
2. Classify every finding with the hierarchy and evidence template above.  
3. For Google Play gates, use [GOOGLE_PLAY_RELEASE.md](../checklists/GOOGLE_PLAY_RELEASE.md) status labels that distinguish blockers from owner decisions and external risks.  
4. Independent audits ([INDEPENDENT_REVIEW.md](../checklists/INDEPENDENT_REVIEW.md)) must cite official sources for Critical/High *policy* findings; otherwise label as risk/opinion.  

## Related

- [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md)  
- [FINAL_REGIONAL_CONSENT_DECISION.md](./FINAL_REGIONAL_CONSENT_DECISION.md)  
- [GOOGLE_PLAY_PUBLICATION.md](./GOOGLE_PLAY_PUBLICATION.md)  
- [PRIVACY_POLICY_CENTER.md](./PRIVACY_POLICY_CENTER.md)  
- [INDEPENDENT_REVIEW.md](../checklists/INDEPENDENT_REVIEW.md)
