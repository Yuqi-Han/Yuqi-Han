# Yuqi Han

**Healthcare Data Governance · Data Quality · Privacy & Analytics**

I’m a data analyst at Tata Consultancy Services in Connecticut. I use SQL, Python and Linux to check masked data, investigate quality issues and prepare evidence for privacy reviews. My client engagements through TCS include The Cigna Group and Bayer.

[LinkedIn](https://www.linkedin.com/in/washu-yuqi-han/) · [Governance & privacy](#governance--privacy) · [Analytics & interoperability](#analytics--interoperability) · [Engineering & responsible AI](#engineering--responsible-ai)

## Where to start

- **For a governance review**, [follow request AR-001](https://github.com/Yuqi-Han/healthcare-data-governance-catalog). An owner approved access. What evidence would still justify holding the release?
- **For a data quality investigation**, [open the refresh case](https://yuqi-han.github.io/healthcare-data-quality-framework/). Choose **03 Refresh** to see how a file can balance to the cent and still expose a protected value.
- **For a BI walkthrough**, [compare Medicare spending](https://yuqi-han.github.io/cms-medicare-healthcare-analytics/). In 2024, Connecticut’s per-beneficiary spending gap relative to the US shrinks from $1,981 to $453 after standardization. Which comparison fits the question?

## Governance & privacy

| Source and methods | Decision to investigate | Read-only dashboard |
| --- | --- | --- |
| [Data Governance & Catalog](https://github.com/Yuqi-Han/healthcare-data-governance-catalog) | Trace a missing handling rule through lineage, stewardship and release review. | [Open Data Governance & Catalog](https://yuqi-han.github.io/healthcare-data-governance-catalog/) |
| [Data Quality & Masking](https://github.com/Yuqi-Han/healthcare-data-quality-framework) | Check six formats for residual identifiers across records and files. | [Open Data Quality & Masking](https://yuqi-han.github.io/healthcare-data-quality-framework/) |
| [AI Privacy Monitoring](https://github.com/Yuqi-Han/ai-privacy-governance-monitoring) | Separate missing scans from zero alerts before prioritizing the human review queue. | [Open AI Privacy Monitoring](https://yuqi-han.github.io/ai-privacy-governance-monitoring/) |
| [Patient Identity Resolution](https://github.com/Yuqi-Han/healthcare-master-data-management) | Inspect false merges that remain after simulated follow-up across six feeds. | [Open Patient Identity Resolution](https://yuqi-han.github.io/healthcare-master-data-management/) |

## Analytics & interoperability

| Source and methods | Decision to investigate | Read-only dashboard |
| --- | --- | --- |
| [Medicare Analytics](https://github.com/Yuqi-Han/cms-medicare-healthcare-analytics) | Compare spending trends and quantify how hospital rating coverage changes with the denominator. | [Open Medicare Analytics](https://yuqi-han.github.io/cms-medicare-healthcare-analytics/) |
| [Claims Analytics](https://github.com/Yuqi-Han/healthcare-claims-analytics) | Separate enrollment growth from changes in utilization and cost per service. | [Open Claims Analytics](https://yuqi-han.github.io/healthcare-claims-analytics/) |
| [FHIR & Prior Authorization](https://github.com/Yuqi-Han/fhir-prior-authorization) | Find missing and duplicate FHIR records before reporting on authorization turnaround. | [Open FHIR & Prior Authorization](https://yuqi-han.github.io/fhir-prior-authorization/) |

## Engineering & responsible AI

| Source and methods | Decision to investigate | Read-only dashboard |
| --- | --- | --- |
| [Lakehouse Governance](https://github.com/Yuqi-Han/healthcare-cloud-data-platform) | Compare all arrivals with approved claims to quantify how a broad read can overstate spending. | [Open Lakehouse Governance](https://yuqi-han.github.io/healthcare-cloud-data-platform/) |
| [Claims ETL](https://github.com/Yuqi-Han/healthcare-data-engineering-etl-pipeline) | Replay corrected events and reconcile payments without double counting. | [Open Claims ETL](https://yuqi-han.github.io/healthcare-data-engineering-etl-pipeline/) |
| [Responsible AI](https://github.com/Yuqi-Han/healthcare-responsible-ai-analytics) | Examine calibration, subgroup performance and the impact of limited review capacity. | [Open Responsible AI](https://yuqi-han.github.io/healthcare-responsible-ai-analytics/) |

## Background

I hold two master’s degrees from Washington University in St. Louis and expect to complete an MS in Business Analytics at Trine University in May 2027. My academic work on electronic prior authorization introduced me to FHIR and the challenge of exchanging information across organizations.

I’m interested in how data quality and privacy controls affect the reliability of healthcare analytics and AI. I use Tableau for reporting and explore BI and engineering tools in the projects above.

**Data and scope.** These are independent portfolio projects. Medicare Analytics uses public CMS aggregates. The other nine use synthetic scenarios. No client records, internal code or employer results are presented here. The lakehouse project demonstrates local testing and simulated cloud controls.
