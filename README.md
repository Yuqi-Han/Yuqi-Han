![Yuqi Han | Healthcare Data Governance and Analytics](assets/banner.png)

[LinkedIn](https://www.linkedin.com/in/washu-yuqi-han/) · [All ten projects](#project-directory) · [Technical examples](#how-i-check-the-data) · [Experience](#experience-and-education) · [Research](#research-interests)

[![Portfolio link check](https://github.com/Yuqi-Han/Yuqi-Han/actions/workflows/portfolio.yml/badge.svg)](https://github.com/Yuqi-Han/Yuqi-Han/actions/workflows/portfolio.yml) **10 read-only dashboards** · 9 synthetic studies · 1 public CMS analysis

I’m Yuqi, a data analyst at Tata Consultancy Services in Connecticut. My work centers on healthcare data quality and privacy. I use SQL, Python and Linux to check masked data, investigate exceptions and prepare evidence for reviewers.

A question I keep coming back to is **what would change my decision?** A file can balance to the cent and still contain a protected value. A hospital sample can cover most discharges while leaving out many facilities. These projects show how I investigate those differences.

## Three decisions to explore

### 01 / An owner approved access. Can the data leave?

The claims exchange field in request AR-001 lacks a handling rule. Supplying the rule clears the first hold. A failed masking test then puts the request back on hold. Follow the changing decision in **Access review**.

[![Four views of a synthetic access request, from catalog to failed mask test](assets/p6.gif)](https://yuqi-han.github.io/healthcare-data-governance-catalog/)

[Try the access review](https://yuqi-han.github.io/healthcare-data-governance-catalog/) · [Inspect the controls](https://github.com/Yuqi-Han/healthcare-data-governance-catalog) · [Still image](assets/p6.png)

### 02 / The totals match. What did the refresh miss?

[![Data quality dashboard showing a hold and its validation evidence](assets/p1.png)](https://yuqi-han.github.io/healthcare-data-quality-framework/refresh/dashboard.html)

Check the full set of protected values across records. In this synthetic example, a value moved to another row and escaped a same-row comparison.

[Investigate the refresh](https://yuqi-han.github.io/healthcare-data-quality-framework/refresh/dashboard.html) · [Watch the recovery sequence](assets/p1.gif) · [Read the validation SQL](https://github.com/Yuqi-Han/healthcare-data-quality-framework/blob/main/sql/vnv.sql)

### 03 / How much of Connecticut’s Medicare spending gap remains?

[![Medicare Atlas comparing Connecticut and national measures](assets/p9.png)](https://yuqi-han.github.io/cms-medicare-healthcare-analytics/)

In 2024, Connecticut exceeded the national payment per Original Medicare beneficiary by **$1,981.18**. Using standardized payments, the difference was **$453.09**. Neither comparison establishes care quality or efficiency.

[Explore Medicare Atlas](https://yuqi-han.github.io/cms-medicare-healthcare-analytics/) · [Watch the comparison](assets/p9.gif) · [Methods and sources](https://github.com/Yuqi-Han/cms-medicare-healthcare-analytics/blob/main/METHODS.md)

## Project directory

![Independent studies grouped by release decisions, analytics, and engineering](assets/map.png)

These independent projects use public aggregates or synthetic scenarios. The map groups related questions. Each repository has its own data and tests. No client data or internal systems are included.

### Governance & privacy

| Source and methods | Decision to investigate | Read-only dashboard |
| --- | --- | --- |
| [Data Governance & Catalog](https://github.com/Yuqi-Han/healthcare-data-governance-catalog) | Trace a missing handling rule through lineage, stewardship and release review. | [Dashboard](https://yuqi-han.github.io/healthcare-data-governance-catalog/) |
| [Data Quality & Masking](https://github.com/Yuqi-Han/healthcare-data-quality-framework) | Check six formats for residual identifiers across records and files. | [Dashboard](https://yuqi-han.github.io/healthcare-data-quality-framework/) |
| [AI Privacy Monitoring](https://github.com/Yuqi-Han/ai-privacy-governance-monitoring) | Separate missing scans from zero alerts before prioritizing the human review queue. | [Dashboard](https://yuqi-han.github.io/ai-privacy-governance-monitoring/) |
| [Patient Identity Resolution](https://github.com/Yuqi-Han/healthcare-master-data-management) | Inspect false merges that remain after simulated follow-up across six feeds. | [Dashboard](https://yuqi-han.github.io/healthcare-master-data-management/) |

### Analytics & interoperability

| Source and methods | Decision to investigate | Read-only dashboard |
| --- | --- | --- |
| [Medicare Analytics](https://github.com/Yuqi-Han/cms-medicare-healthcare-analytics) | Compare spending trends and quantify how hospital rating coverage changes with the denominator. | [Dashboard](https://yuqi-han.github.io/cms-medicare-healthcare-analytics/) |
| [Claims Analytics](https://github.com/Yuqi-Han/healthcare-claims-analytics) | Separate enrollment growth from changes in utilization and cost per service. | [Dashboard](https://yuqi-han.github.io/healthcare-claims-analytics/) |
| [FHIR & Prior Authorization](https://github.com/Yuqi-Han/fhir-prior-authorization) | Find missing and duplicate FHIR records before reporting on authorization turnaround. | [Dashboard](https://yuqi-han.github.io/fhir-prior-authorization/) |

### Engineering & responsible AI

| Source and methods | Decision to investigate | Read-only dashboard |
| --- | --- | --- |
| [Lakehouse Governance](https://github.com/Yuqi-Han/healthcare-cloud-data-platform) | Compare all arrivals with approved claims to quantify how a broad read can overstate spending. | [Dashboard](https://yuqi-han.github.io/healthcare-cloud-data-platform/) |
| [Claims ETL](https://github.com/Yuqi-Han/healthcare-data-engineering-etl-pipeline) | Replay corrected events and reconcile payments without double counting. | [Dashboard](https://yuqi-han.github.io/healthcare-data-engineering-etl-pipeline/) |
| [Responsible AI](https://github.com/Yuqi-Han/healthcare-responsible-ai-analytics) | Examine calibration, subgroup performance and the impact of limited review capacity. | [Dashboard](https://yuqi-han.github.io/healthcare-responsible-ai-analytics/) |

## How I check the data

<details>
<summary><strong>SQL · Find residual values that moved between records</strong></summary>

In this teaching example, the value on row B came from row A. The join checks the entire protected set. Return only the affected row key to the reviewer.

```sql
WITH source_values(token) AS (VALUES ('SYN-A'), ('SYN-B')),
     delivery(row_id, token) AS (VALUES ('A', 'MASK-1'), ('B', 'SYN-A'))
SELECT DISTINCT d.row_id
FROM delivery d
JOIN source_values s ON s.token = d.token;
```

```mermaid
flowchart TD
  A[Classify sensitive fields] --> B[Mask a test copy]
  B --> C{Residual value or quality failure?}
  C -->|Yes| D[Hold and investigate]
  D --> B
  C -->|No| E[Document evidence for release review]
```

</details>

<details>
<summary><strong>Python · Keep an incomplete scan separate from zero alerts</strong></summary>

```python
def alert_count(completed, alerts):
    return len(alerts) if completed else None

assert alert_count(True, []) == 0
assert alert_count(False, []) is None
```

```mermaid
flowchart TD
  A[Expected AI delivery] --> B{Scan completed?}
  B -->|No| C[Investigate missing coverage]
  B -->|Yes| D{Potential identifiers?}
  D -->|Yes| E[Human review]
  D -->|No| F[Record zero alerts]
  E --> G[Document outcome]
  F --> G
```

[Explore batch coverage and review performance](https://yuqi-han.github.io/ai-privacy-governance-monitoring/)

</details>

## Experience and education

**Tata Consultancy Services** · Data Analyst · May 2022 to present

- **The Cigna Group**, client engagement through TCS since October 2024. I support sensitive data classification, masking validation, exception reporting and the review of potential privacy findings in AI workflows.
- **Bayer**, client engagement through TCS from October 2022 to October 2024. I supported document migration, metadata validation, user acceptance and reporting on service requests and migration progress.

| Where I use the tools | Tools and methods |
| --- | --- |
| Professional practice | `SQL` `Python` `Linux` `Tableau` `Excel` `ServiceNow` |
| Database work | `SQL Server` `Oracle` `PostgreSQL` `MongoDB` |
| Portfolio labs | `Power BI` `Spark` `dbt` `Iceberg` `Docker` `GitHub Actions` |

The lakehouse study uses local tests and simulated cloud controls. BI project files are desktop previews.

I hold two master’s degrees from Washington University in St. Louis and a bachelor’s degree in Automation from the University of Electronic Science and Technology of China. I expect to complete an MS in Business Analytics at Trine University in May 2027.

## Research interests

I study how missing data, identity errors and privacy controls affect the conclusions people draw from healthcare data and AI.

<details>
<summary>Selected academic work</summary>

- **Centene capstone** · Analyzed electronic prior authorization workflows and proposed FHIR, CRD and DTR exchange designs. [Related independent study](https://github.com/Yuqi-Han/fhir-prior-authorization)
- **Mortality and medical transcript analysis** · Used CDC data, statistical comparisons and text similarity to explore mortality and medical terminology.
- **OpenVaccine** · Worked on RNA sequence preprocessing, recurrent models and graph representations.

</details>

[Connect on LinkedIn](https://www.linkedin.com/in/washu-yuqi-han/) · [Browse all repositories](https://github.com/Yuqi-Han?tab=repositories) · [Validation history](https://github.com/Yuqi-Han/Yuqi-Han/actions)
