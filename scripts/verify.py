"""Verify the public portfolio inventory. No credentials or third-party packages required."""
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
from zipfile import ZipFile
from io import BytesIO
from xml.etree import ElementTree
import json
import time

inventory = {
    "https://yuqi-han.github.io/healthcare-data-quality-framework/": ".",
    "https://yuqi-han.github.io/healthcare-data-quality-framework/incident/": "dashboard.html checkout.csv ai_queue.csv findings.csv inventory.csv decision.csv encounter_findings.csv",
    "https://yuqi-han.github.io/healthcare-data-quality-framework/replay/": "dashboard.html checkout.csv ai_queue.csv findings.csv inventory.csv decision.csv encounter_findings.csv",
    "https://yuqi-han.github.io/healthcare-data-quality-framework/refresh/": "dashboard.html checkout.csv ai_queue.csv findings.csv inventory.csv decision.csv encounter_findings.csv",
    "https://yuqi-han.github.io/healthcare-data-quality-framework/recovery/": "dashboard.html checkout.csv ai_queue.csv findings.csv inventory.csv decision.csv encounter_findings.csv",
    "https://yuqi-han.github.io/healthcare-data-quality-framework/demo/": "dashboard.html rules.csv exceptions.csv encounters.csv patients.csv",
    "https://yuqi-han.github.io/healthcare-data-quality-framework/clean/": "dashboard.html rules.csv exceptions.csv encounters.csv patients.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-data-quality-framework/main/reports/incident/": "findings.csv controls.csv follow_up.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-data-quality-framework/main/reports/replay/": "decision.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-data-quality-framework/main/reports/refresh/": "findings.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-data-quality-framework/main/reports/recovery/": "decision.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-data-quality-framework/main/config/": "reviews.csv",
    "https://yuqi-han.github.io/ai-privacy-governance-monitoring/": ".",
    "https://github.com/Yuqi-Han/ai-privacy-governance-monitoring/archive/refs/heads/": "main.zip",
    "https://raw.githubusercontent.com/Yuqi-Han/ai-privacy-governance-monitoring/main/reports/": "batches.csv receipts.csv cases.csv history.csv service.csv performance.csv backlog.csv daily.csv weekly.csv monthly.csv project.csv",
    "https://yuqi-han.github.io/healthcare-claims-analytics/": ". Claims-BI.zip",
    "https://github.com/Yuqi-Han/healthcare-claims-analytics/raw/refs/heads/main/Tableau/": "Healthcare-Claims-Tableau.twbx",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-claims-analytics/main/Tableau/": "PaymentBridge.csv Reconciliation.csv",
    "https://yuqi-han.github.io/fhir-prior-authorization/": ". audit.xlsx comparison.csv rules.csv executive.csv quality.csv exceptions.csv tickets.csv sla.csv audit.csv privacy.csv root_cause.csv replay.csv reconciliation.csv mapping.csv missing.csv quarantine.csv trends.csv providers.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/fhir-prior-authorization/main/docs/": "rules.csv reconciliation.csv replay.csv root_cause.csv audit.csv quality.csv mapping.csv quarantine.csv sla.csv exceptions.csv tickets.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/fhir-prior-authorization/main/": "lineage.csv",
    "https://yuqi-han.github.io/healthcare-data-engineering-etl-pipeline/": ". audit.xlsx bridge.csv operations.csv holds.csv privacy.csv incidents.csv remediation.csv reprocessing.csv mart.csv trace.csv recovery.csv controls.csv sla.csv sources.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-data-engineering-etl-pipeline/main/docs/": "audit.xlsx reprocessing.csv recovery.csv remediation.csv sla.csv mart.csv",
    "https://yuqi-han.github.io/healthcare-data-governance-catalog/": ". governance.xlsx domains.csv sources.csv assets.csv fields.csv terms.csv controls.csv issues.csv access_log.csv audit.csv lineage.csv impact.csv score.csv critical.csv policies.csv tickets.csv trends.csv decisions.csv mapping.csv risk.csv quality.csv unresolved.csv register.csv raci.csv lifecycle.csv changes.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-data-governance-catalog/main/docs/": "governance.xlsx critical.csv sources.csv lineage.csv controls.csv issues.csv",
    "https://yuqi-han.github.io/healthcare-master-data-management/": ". identity.xlsx bundle.json summary.csv benchmark.csv thresholds.csv quality.csv weights.csv inputs.csv normalized.csv pairs.csv audit.csv replay.csv errors.csv truth.csv golden.csv crosswalk.csv survivorship.csv queue.csv case_events.csv progress.csv after_masters.csv after_crosswalk.csv after_donors.csv changes.csv policies.csv splits.csv seeds.csv intervals.csv tuning.csv calibration.csv privacy.csv legacy.csv controls.csv exchange.csv operations.csv lineage.csv batches.csv bi.csv performance.csv cohorts.csv reconciliation.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-master-data-management/main/docs/": "identity.xlsx progress.csv errors.csv controls.csv cohorts.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-master-data-management/main/": "performance.csv",
    "https://yuqi-han.github.io/healthcare-responsible-ai-analytics/": ". risk.xlsx cohorts.csv tuning.csv coefficients.csv contract.csv models.csv calibration.csv subgroups.csv gaps.csv lift.csv thresholds.csv importance.csv risk_bands.csv capacity.csv quality.csv periods.csv edits.csv pr_curve.csv checks.csv actions.csv calibration_error.csv scenario_cost.csv loss.csv case_mix.csv source_quality.csv controls.csv quantiles.csv uncertainty.csv drift.csv bins.csv cases.csv explanations.csv scenarios.csv eda.csv correlations.csv flags.csv coverage.csv policy.csv bi.csv features.csv topk.csv paired.csv retests.csv intersections.csv trials.csv diagnostics.csv tickets.csv sensitivity.csv queue.csv inventory.csv ranking.csv events_log.csv faults.csv privacy.csv validation_summary.csv settings.csv drivers.csv monthly.csv repaired.csv verdict.csv lifecycle.csv framework.csv manifest.csv reconciliation.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-responsible-ai-analytics/main/docs/": "trials.csv retests.csv queue.csv paired.csv inventory.csv events_log.csv verdict.csv manifest.csv",
    "https://yuqi-han.github.io/cms-medicare-healthcare-analytics/": ". Medicare.twbx Medicare-PowerBI.zip release_manifest.json medicare.xlsx sources.csv panel.csv excluded.csv services.csv bi.csv age_bands.csv new_england.csv benchmarks.csv ranks.csv spreads.csv movement.csv growth.csv service_gaps.csv associations.csv decomposition.csv readmission.csv activity.csv counties.csv ct_regions.csv boundaries.csv coverage.csv sensitivity.csv hospitals.csv ct_hospitals.csv hospital_states.csv payment_mix.csv linkage.csv unlinked.csv kind.csv ownership.csv emergency.csv ratings.csv hospital_bands.csv suppression.csv checks.csv probes.csv incidents.csv lineage.csv definitions.csv exposure.csv adjusted.csv peers.csv bridge.csv missingness.csv rating_review.csv catalog.csv actions.csv reconciliation.csv portfolio.csv",
    "https://data.cms.gov/sites/default/files/2026-04/cc600d1e-d475-4b0e-80dc-1f64c01ca68c/": "2014-2024%20Original%20Medicare%20Geographic%20Variation%20Public%20Use%20File.csv",
    "https://data.cms.gov/sites/default/files/2026-04/d9525c59-002b-45b3-af22-c81061a62dcd/": "mup_inp_ry26_p04_v10_dy24_prv.csv",
    "https://data.cms.gov/provider-data/sites/default/files/resources/d3bf87c5505155f549d603688414f3c6_1793059553/": "Hospital_General_Information_2.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/cms-medicare-healthcare-analytics/main/docs/": "Medicare.twbx Medicare-PowerBI.zip bi.csv sensitivity.csv unlinked.csv checks.csv probes.csv missingness.csv catalog.csv actions.csv",
    "https://yuqi-han.github.io/healthcare-cloud-data-platform/": ". lakehouse.xlsx Lakehouse.twbx Lakehouse-PowerBI.zip release_manifest.json batches.csv exceptions.csv registry.csv events.csv checks.csv controls.csv partitions.csv privacy.csv all_findings.csv gold.csv monthly.csv service_rank.csv provider_audit.csv scans.csv cohort.csv geography.csv entities.csv changes.csv benchmark.csv snapshot_compare.csv health.csv incidents.csv validation.csv masking.csv lineage.csv thresholds.csv drills.csv architecture.csv",
    "https://raw.githubusercontent.com/Yuqi-Han/healthcare-cloud-data-platform/main/docs/": "controls.csv checks.csv drills.csv lineage.csv incidents.csv all_findings.csv benchmark.csv",
}
urls = [base + ('' if file == '.' else file)
        for base, files in inventory.items() for file in files.split()]


def check(url):
    for attempt in range(3):
        try:
            with urlopen(url, timeout=55) as response:
                assert response.status == 200, response.status
                data = response.read()
            assert data, 'empty response'
            html = b'<html' in data[:1024].lower()
            if url.endswith(('/', '.html')):
                assert html and b'<title' in data.lower(), 'missing page'
            else:
                assert not html, 'unexpected HTML'
            if url.endswith(('.zip', '.xlsx', '.twbx')):
                with ZipFile(BytesIO(data)) as z:
                    assert z.namelist() and z.testzip() is None, 'archive error'
                    if url.endswith('.xlsx'):
                        ElementTree.fromstring(z.read('xl/workbook.xml'))
                    if url.endswith('.twbx'):
                        book = next(n for n in z.namelist() if n.endswith('.twb'))
                        assert ElementTree.fromstring(z.read(book)).tag == 'workbook'
                    if url.endswith(('PowerBI.zip','Claims-BI.zip')):
                        assert any(n.lower().endswith('.pbip') for n in z.namelist()), 'missing PBIP'
            if url.endswith('.json'):
                json.loads(data)
            if url.endswith('.csv'):
                assert b',' in data[:8192] or b'\n' in data[:8192], 'missing header'
            return f'OK {len(data)} {url}'
        except Exception as e:
            error = repr(e)
            time.sleep(1 + attempt)
    return f'FAIL {url} {error}'


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(check, urls))
    for result in results:
        print(result)
    failed = sum(r.startswith('FAIL') for r in results)
    print(f'{len(results)} checked, {failed} failed')
    raise SystemExit(bool(failed))
