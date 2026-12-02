# JMeter Enterprise Performance
**Performance engineering case study | Tihomir Lazarevski | v1.0.0**

Eight native Apache JMeter plans exercise a synthetic commerce API on loopback only. No external target is configured. The demo is stateless and uses a fixed synthetic token, not production authentication or payments.

## Windows quick start
Install Java and Apache JMeter 5.6.3 from https://jmeter.apache.org/download_jmeter.cgi and add its bin directory to PATH. Python 3.11+ is required. In terminal one:
```powershell
py demo-api/app.py
```
In terminal two:
```powershell
jmeter -v
py -m unittest discover -s tests -v
.\scripts\run.ps1 -Profile smoke
```
If script execution is restricted, use an approved terminal or run JMeter directly; do not disable organizational controls.

## Plans
Smoke, baseline, load, stress, spike, soak, scalability and recovery. Stages run sequentially; the soak is a short demonstration, not a production endurance test. Each iteration logs in, extracts a synthetic token, browses/searches, adds to cart, checks out and views orders. Search and order behavior are simulated. The plans are restricted to 127.0.0.1:8080, with think time and at most 50 threads.

## Case study
Stop the demo and restart with `$env:DEMO_MODE='degraded'` or `'optimized'` before launching it again. Run the same profile for each mode. Compare with `py analytics.py reports/CANDIDATE/results.jtl --baseline reports/BASELINE/summary.json` (replace paths). Synthetic delays are intentionally injected; differences are not evidence of a real optimization.

## Reports
JMeter produces JTL and HTML dashboards. Python produces JSON and HTML summaries with nearest-rank percentiles, error rate, throughput, per-endpoint metrics and SLA gates (p95 <=250 ms, p99 <=500 ms, errors <=1%). Nonzero exit indicates gate failure. Thresholds are illustrative. No measured benchmark is included.

## Validation status
Python tests and XML parsing are checked locally. JMeter execution, Windows scripts and hosted CI require validation. Grafana, InfluxDB, PostgreSQL, Docker and real payment integration are not included in this release.

## Author
Tihomir Lazarevski — QA Engineer / QA Automation Specialist. Built in Bitola, Macedonia — Designed for the world.
