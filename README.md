
<div align="center">

# ⚡ JMeter Enterprise Performance

### Enterprise Performance Engineering & Regression Testing Framework

**Measure performance. Detect regressions. Deliver reliable software.**

![Version](https://img.shields.io/badge/Version-1.0.0-blue?style=for-the-badge)
![JMeter](https://img.shields.io/badge/Apache%20JMeter-5.6.3-D22128?style=for-the-badge&logo=apachejmeter)
![Java](https://img.shields.io/badge/Java-21_LTS-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)

![Tests](https://img.shields.io/badge/Unit_Tests-4_Passed-success?style=flat-square)
![Smoke Test](https://img.shields.io/badge/Smoke_Test-31%2F31_Passed-success?style=flat-square)
![Error Rate](https://img.shields.io/badge/Smoke_Error_Rate-0%25-success?style=flat-square)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub_Actions-blue?style=flat-square&logo=githubactions)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey?style=flat-square)

**Designed and developed by Tihomir Lazarevski**

</div>

---

## 📖 Overview

**JMeter Enterprise Performance** is a performance engineering framework designed to demonstrate professional approaches to application performance testing, workload simulation, automated quality gates, and performance regression analysis.

Built around Apache JMeter, the framework provides eight configurable performance testing profiles, a controlled synthetic e-commerce API, automated Python-based analytics, and professional reporting capabilities.

The project demonstrates how performance testing can be integrated into modern software quality engineering workflows, enabling teams to identify performance degradation before software reaches production.

### Project Objectives

- Establish repeatable performance baselines.
- Evaluate application responsiveness under different workloads.
- Identify potential performance bottlenecks.
- Detect performance regressions between executions.
- Automate SLA validation and quality gates.
- Integrate performance testing into CI/CD pipelines.
- Generate actionable performance reports.
- Demonstrate controlled performance engineering experiments.

---

## 📑 Table of Contents

- [Core Features](#-core-features)
- [Performance Testing Profiles](#-performance-testing-profiles)
- [System Architecture](#-system-architecture)
- [Business Scenarios](#-business-scenarios)
- [Performance Case Study](#-performance-case-study)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Running Performance Tests](#-running-performance-tests)
- [Performance Metrics](#-performance-metrics)
- [SLA Quality Gates](#-sla-quality-gates)
- [Performance Regression Analysis](#-performance-regression-analysis)
- [Reporting](#-reporting)
- [Verified Results](#-verified-results)
- [CI/CD Integration](#-cicd-integration)
- [Enterprise Use Cases](#-enterprise-use-cases)
- [Security and Limitations](#-security-and-limitations)
- [Roadmap](#-roadmap)
- [Author](#-author)

---

## 🚀 Core Features

| Feature | Description |
|---|---|
| Native JMeter Test Plans | Eight reusable JMX performance testing profiles |
| Load Testing | Controlled concurrent user simulation |
| Stress Testing | Evaluation under increased workloads |
| Spike Testing | Sudden workload changes |
| Soak Testing | Short-duration endurance testing demonstration |
| Scalability Testing | Progressive workload increases |
| Recovery Testing | Evaluation following workload changes |
| API Performance Testing | HTTP-based synthetic commerce workflows |
| Dynamic Correlation | Extraction and reuse of synthetic authentication tokens |
| HTTP Assertions | Automated request validation |
| Performance Analytics | Python-based statistical analysis |
| SLA Validation | Automated performance quality gates |
| Regression Analysis | P95 comparison between test executions |
| HTML Reporting | Native JMeter dashboards and custom analytics |
| JSON Reporting | Machine-readable performance results |
| CI/CD Configuration | GitHub Actions workflow |
| Cross-platform Execution | PowerShell, Bash and direct JMeter commands |
| Local Demo API | Controlled testing without external dependencies |

---

## 🧪 Performance Testing Profiles

The framework includes eight dedicated Apache JMeter test plans.

| Profile | Test Plan | Objective |
|---|---|---|
| Smoke | `smoke.jmx` | Verify basic performance and application availability |
| Baseline | `baseline.jmx` | Establish reference performance measurements |
| Load | `load.jmx` | Evaluate performance under expected workloads |
| Stress | `stress.jmx` | Observe behavior under increased load |
| Spike | `spike.jmx` | Evaluate sudden workload changes |
| Soak | `soak.jmx` | Demonstrate sustained workload testing |
| Scalability | `scalability.jmx` | Observe performance as concurrency increases |
| Recovery | `recovery.jmx` | Evaluate behavior following workload changes |

All included plans target the local demonstration environment.

Workloads are intentionally bounded to a maximum of 50 threads to support controlled execution on development machines.

The included soak profile is a demonstration rather than a production-scale endurance benchmark.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[QA Engineer / CI Pipeline] --> B[Apache JMeter Engine]

    B --> C[Performance Test Plans]
    C --> D[Smoke and Baseline]
    C --> E[Load and Stress]
    C --> F[Spike and Soak]
    C --> G[Scalability and Recovery]

    D --> H[Local Commerce API]
    E --> H
    F --> H
    G --> H

    H --> I[Healthy Mode]
    H --> J[Degraded Mode]
    H --> K[Optimized Mode]

    B --> L[JTL Execution Results]
    L --> M[JMeter HTML Dashboard]
    L --> N[Python Analytics Engine]

    N --> O[SLA Quality Gates]
    N --> P[Regression Analysis]
    N --> Q[JSON and HTML Reports]

    O --> R[Quality Engineering Decision]
    P --> R
    Q --> R
```

### Architectural Principles

- Separation of test execution and results analysis.
- Reusable performance testing profiles.
- Controlled and reproducible test environments.
- Automated quality evaluation.
- Machine-readable reporting.
- Minimal external dependencies.
- Safe local execution.

---

## 🛒 Business Scenarios

The framework simulates a synthetic e-commerce customer journey.

```mermaid
sequenceDiagram
    participant U as Virtual Customer
    participant J as Apache JMeter
    participant A as Commerce API

    U->>J: Start customer journey
    J->>A: Login request
    A-->>J: Synthetic authentication token
    J->>J: Extract and store token
    J->>A: Browse product catalog
    A-->>J: Product response
    J->>A: Search products
    A-->>J: Search response
    J->>A: Add product to cart
    A-->>J: Cart response
    J->>A: Checkout
    A-->>J: Simulated checkout response
    J->>A: View orders
    A-->>J: Order response
    J->>J: Record performance metrics
```

### Covered Workflows

- Synthetic user authentication.
- Authentication token correlation.
- Product catalog browsing.
- Product search.
- Shopping cart operations.
- Simulated checkout.
- Order retrieval.
- Concurrent customer journeys.
- HTTP response validation.
- Transaction response time measurement.

The commerce API is stateless and intended for performance testing demonstrations. It does not implement real payments, persistent shopping carts, or production authentication.

---

## 🔬 Performance Case Study

One of the main objectives of this project is to demonstrate how performance engineering can identify measurable differences between application configurations.

The local demonstration API supports three execution modes.

| Environment | Injected Delay | Purpose |
|---|---:|---|
| Healthy | 25 ms | Reference application behavior |
| Degraded | 350 ms | Simulated performance degradation |
| Optimized | 5 ms | Simulated improved responsiveness |

These values represent configured synthetic delays, not measured response times.

### Experimental Workflow

```mermaid
flowchart LR
    A[Healthy Environment] --> D[Execute Baseline]
    B[Degraded Environment] --> E[Execute Candidate]
    C[Optimized Environment] --> F[Execute Candidate]

    D --> G[Performance Analytics]
    E --> G
    F --> G

    G --> H[Compare P95 Latency]
    G --> I[Evaluate SLA Gates]
    G --> J[Generate Reports]
```

The same performance profile should be executed against each mode using identical workload parameters.

This demonstrates regression detection under controlled conditions. It does not represent optimization of a real production application.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Apache JMeter 5.6.3 | Performance testing engine |
| Java 21 LTS | Validated JMeter runtime |
| Python 3.11+ | Analytics and demonstration API |
| JMX / XML | Performance test plan configuration |
| HTTP / REST | Application communication |
| JSON | Structured reporting |
| CSV / JTL | Raw execution results |
| HTML | Performance dashboards |
| PowerShell | Windows execution automation |
| Bash | Linux execution automation |
| Python unittest | Automated framework validation |
| GitHub Actions | Continuous integration configuration |
| Mermaid | Architecture and workflow documentation |
| Git | Source control |

---

## 📁 Project Structure

```text
JMeter-Enterprise-Performance/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── demo-api/
│   └── app.py
│
├── test-plans/
│   ├── smoke.jmx
│   ├── baseline.jmx
│   ├── load.jmx
│   ├── stress.jmx
│   ├── spike.jmx
│   ├── soak.jmx
│   ├── scalability.jmx
│   └── recovery.jmx
│
├── scripts/
│   ├── run.ps1
│   └── run.sh
│
├── tests/
│   └── test_analytics.py
│
├── docs/
│   └── TEST-STRATEGY.md
│
├── reports/                 # Generated locally
├── analytics.py
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### Prerequisites

| Requirement | Recommended Version |
|---|---|
| Java | 21 LTS |
| Apache JMeter | 5.6.3 |
| Python | 3.11 or newer |
| Git | Latest supported version |
| Operating System | Windows or Linux |

### Clone Repository

```bash
git clone https://github.com/TihomirLazarevski/JMeter-Enterprise-Performance.git

cd JMeter-Enterprise-Performance
```

### Install Java on Windows

```powershell
winget install --id EclipseAdoptium.Temurin.21.JDK --exact
```

Verify Java:

```powershell
java -version
```

### Install Apache JMeter

Download Apache JMeter from the official website:

https://jmeter.apache.org/download_jmeter.cgi

Extract the distribution and add its `bin` directory to your PATH.

Verify installation:

```powershell
jmeter -v
```

### Verify Python

```powershell
py --version
```

The demonstration API and analytics engine use Python's standard library. No additional Python packages are required.

---

## ▶️ Running Performance Tests

### Step 1   Start the Demo API

Open a terminal from the project directory.

```powershell
py demo-api/app.py
```

Local environment:

```text
http://127.0.0.1:8080
```

Keep the API running during test execution.

### Step 2   Verify Framework Tests

Open a second terminal.

```powershell
py -m unittest discover -s tests -v
```

### Step 3   Create the Reports Directory

```powershell
New-Item -ItemType Directory -Force -Path reports
```

### Step 4   Execute Smoke Testing

```powershell
jmeter -n -t test-plans/smoke.jmx -l reports/smoke.jtl -e -o reports/smoke-html
```

### Step 5   Open the JMeter Dashboard

```powershell
Start-Process .\reports\smoke-html\index.html
```

### Step 6   Execute Automated Analytics

```powershell
py analytics.py reports/smoke.jtl
```

### Step 7   Open the Custom Performance Report

```powershell
Start-Process .\reports\summary.html
```

### Execution Parameters

| Parameter | Description |
|---|---|
| `-n` | Execute JMeter in non-GUI mode |
| `-t` | Specify the JMX test plan |
| `-l` | Save raw execution results |
| `-e` | Generate HTML dashboard |
| `-o` | Specify dashboard output directory |

Use unique result files and output directories for each execution to avoid mixing historical results.

---

## 🔄 Executing Additional Profiles

### Baseline Testing

```powershell
New-Item -ItemType Directory -Force -Path reports/baseline

jmeter -n -t test-plans/baseline.jmx -l reports/baseline/results.jtl -e -o reports/baseline/html

py analytics.py reports/baseline/results.jtl
```

### Load Testing

```powershell
New-Item -ItemType Directory -Force -Path reports/load

jmeter -n -t test-plans/load.jmx -l reports/load/results.jtl -e -o reports/load/html

py analytics.py reports/load/results.jtl
```

### Stress Testing

```powershell
New-Item -ItemType Directory -Force -Path reports/stress

jmeter -n -t test-plans/stress.jmx -l reports/stress/results.jtl -e -o reports/stress/html

py analytics.py reports/stress/results.jtl
```

### Automated Execution Scripts

Windows:

```powershell
.\scripts\run.ps1 -Profile smoke
```

Linux:

```bash
bash scripts/run.sh smoke
```

If PowerShell script execution is restricted by organizational security policies, use the direct JMeter commands where permitted.

Do not disable organizational security controls.

---

## 📊 Performance Metrics

The analytics engine processes JMeter execution results and calculates the following metrics.

| Metric | Description |
|---|---|
| Total Samples | Total number of recorded requests |
| Mean Response Time | Average request duration |
| P50 | Median response time |
| P95 | Response time threshold covering at least 95% of samples |
| P99 | Response time threshold covering at least 99% of samples |
| Error Rate | Percentage of unsuccessful requests |
| Throughput | Requests processed per second |
| Endpoint Metrics | Performance statistics grouped by request label |

Percentiles are calculated using the nearest-rank method.

### Why Percentiles Matter

Average response time alone may hide slow requests.

P95 and P99 measurements help quality engineers identify tail latency and understand the experience of users receiving slower responses.

---

## 🎯 SLA Quality Gates

The framework includes automated performance acceptance criteria.

| Quality Gate | Threshold |
|---|---:|
| P95 Response Time | ≤ 250 ms |
| P99 Response Time | ≤ 500 ms |
| Error Rate | ≤ 1% |

```mermaid
flowchart TD
    A[JMeter Execution Results] --> B[Calculate Metrics]
    B --> C{P95 within threshold?}

    C -->|Yes| D{P99 within threshold?}
    C -->|No| F[Quality Gate Failed]

    D -->|Yes| E{Error rate within threshold?}
    D -->|No| F

    E -->|Yes| G[Quality Gate Passed]
    E -->|No| F

    G --> H[Exit Code 0]
    F --> I[Exit Code 1]
```

The analytics engine returns a nonzero exit code when a quality gate fails, allowing integration with automated delivery pipelines.

The included thresholds are illustrative acceptance criteria for the demonstration environment. Production SLAs should be established according to actual business and technical requirements.

---

## 📈 Performance Regression Analysis

The framework supports comparison between historical and candidate test executions.

### Healthy Environment

```powershell
$env:DEMO_MODE = "healthy"
py demo-api/app.py
```

Execute the baseline profile and preserve its generated `summary.json`.

Stop the demo API before switching modes.

### Degraded Environment

```powershell
$env:DEMO_MODE = "degraded"
py demo-api/app.py
```

Execute the same baseline profile using a separate results directory.

### Optimized Environment

```powershell
$env:DEMO_MODE = "optimized"
py demo-api/app.py
```

Execute the same profile again.

### Compare Performance Results

Assuming the results are stored in separate directories:

```powershell
py analytics.py reports/degraded/results.jtl --baseline reports/healthy/summary.json
```

The analytics engine calculates the difference in P95 response time between the baseline and candidate.

| Comparison Result | Interpretation |
|---|---|
| Positive P95 delta | Candidate response time increased |
| Zero P95 delta | No measured P95 difference |
| Negative P95 delta | Candidate response time decreased |

Results should be interpreted alongside workload consistency, sample size, execution conditions and normal measurement variability.

---

## 📋 Reporting

### Native Apache JMeter HTML Dashboard

The native JMeter dashboard provides:

- Request statistics.
- Response time distribution.
- Response time percentiles.
- Throughput visualization.
- Error analysis.
- Active thread information.
- Response time trends.
- APDEX statistics.

### Custom Python Analytics

The framework additionally generates:

| Report | Purpose |
|---|---|
| `results.jtl` | Raw JMeter execution results |
| `summary.json` | Machine-readable analytics |
| `summary.html` | Human-readable performance report |
| JMeter HTML Dashboard | Detailed performance visualization |

### Reporting Workflow

```mermaid
flowchart LR
    A[JMeter Test Execution] --> B[JTL Results]
    B --> C[JMeter HTML Dashboard]
    B --> D[Python Analytics]
    D --> E[JSON Summary]
    D --> F[HTML Summary]
    D --> G[SLA Evaluation]
    D --> H[Regression Comparison]
```

Generated reports are excluded from source control by default.

---

## ✅ Verified Results

### Framework Unit Testing

The Python analytics engine was successfully validated on Windows.

```text
test_empty       ... ok
test_error       ... ok
test_gate        ... ok
test_percentiles ... ok

Ran 4 tests in 0.001s

OK
```

| Validation | Result |
|---|---|
| Total unit tests | 4 |
| Passed | 4 |
| Failed | 0 |
| Success rate | 100% |

### Apache JMeter Smoke Test

**Execution date:** December 2, 2026

**Environment:** Local synthetic commerce API

**Runtime:** Java 21 LTS / Apache JMeter 5.6.3

| Performance Metric | Measured Result |
|---|---:|
| Total HTTP Samples | 31 |
| Successful Samples | 31 |
| Failed Samples | 0 |
| Success Rate | 100% |
| Error Rate | 0.00% |
| Average Response Time | 30 ms |
| Minimum Response Time | 28 ms |
| Maximum Response Time | 75 ms |
| Throughput | 6.4 requests/sec |
| Execution Duration | Approximately 5 seconds |

```text
summary = 31 in 00:00:05 = 6.4/s
Avg: 30
Min: 28
Max: 75
Err: 0 (0.00%)
```

### Response Time Overview

```mermaid
xychart-beta
    title "Verified Smoke Test Response Times"
    x-axis ["Minimum", "Average", "Maximum"]
    y-axis "Milliseconds" 0 --> 100
    bar [28, 30, 75]
```

### Validation Status

| Component | Status |
|---|---|
| Java Runtime | Verified |
| Apache JMeter Installation | Verified |
| JMeter Distribution SHA512 | Verified |
| Python Analytics Unit Tests | 4/4 Passed |
| Local API Connectivity | Verified |
| JMeter Smoke Test | 31/31 Successful |
| Remaining Performance Profiles | Included; detailed results not published |
| Hosted GitHub Actions | Configured; status not independently verified |
| Linux Execution | Supported by scripts; validation pending |

These measurements represent a local smoke test, not a production capacity benchmark or certification of scalability.

---

## 🔁 CI/CD Integration

The repository includes a GitHub Actions workflow configuration to support automated framework validation.

[View GitHub Actions](https://github.com/TihomirLazarevski/JMeter-Enterprise-Performance/actions)

### Target Continuous Performance Workflow

```mermaid
flowchart TD
    A[Code Commit] --> B[GitHub Actions]
    B --> C[Framework Validation]
    C --> D[Python Unit Tests]
    D --> E[Validate Test Plans]
    E --> F[Performance Execution]
    F --> G[Analytics and SLA Gates]
    G --> H{Quality Gates Passed?}
    H -->|Yes| I[Successful Build]
    H -->|No| J[Failed Build]
```

The diagram represents the intended continuous performance testing workflow. Full automated JMeter execution and performance gate enforcement should be verified in the hosted pipeline before being used as release criteria.

---

## 🏢 Enterprise Use Cases

This framework demonstrates approaches applicable to:

| Industry | Performance Testing Application |
|---|---|
| E-commerce | Customer journeys and checkout performance |
| Banking | Transaction and API responsiveness |
| FinTech | Service latency and reliability |
| SaaS | Concurrent user workload evaluation |
| Telecommunications | API throughput and scalability |
| Cloud Applications | Performance regression detection |
| Enterprise Platforms | Automated performance acceptance criteria |
| Software Development | Continuous performance validation |

The project is designed as a portfolio-quality reference implementation that can be adapted to authorized enterprise testing environments.

---

## 🛡️ Security and Limitations

### Responsible Testing

- Included test plans target the local loopback interface.
- Workloads are bounded to controlled concurrency.
- No external production systems are targeted.
- Authentication tokens are synthetic.
- No real payment information is processed.
- No production credentials are required.
- Generated execution artifacts are excluded from Git.
- Organizational security controls must be respected.

Always obtain explicit authorization before executing performance tests against external infrastructure.

### Current Limitations

- The demonstration API is synthetic and stateless.
- The included workloads are intended for local demonstrations.
- The soak test is not a production-scale endurance benchmark.
- Synthetic delays simulate degradation and improvement.
- Distributed load generation is not included.
- Infrastructure CPU, memory and database monitoring are not included.
- Grafana and InfluxDB integration are not included in v1.0.0.
- Docker and PostgreSQL integration are not included.
- Regression comparison currently focuses on P95 latency differences.

---

## 📚 Documentation

| Document | Description |
|---|---|
| [Test Strategy](docs/TEST-STRATEGY.md) | Performance testing approach |
| [Test Plans](test-plans/) | Native Apache JMeter configurations |
| [Analytics Engine](analytics.py) | Metrics and SLA validation |
| [Demo API](demo-api/app.py) | Controlled synthetic test environment |
| [Automated Tests](tests/) | Framework validation |
| [Execution Scripts](scripts/) | Windows and Linux automation |
| [CI/CD Configuration](.github/workflows/) | GitHub Actions workflows |

---

## 🗺️ Roadmap

### Version 1.0.0   Foundation

- [x] Apache JMeter framework
- [x] Eight performance testing profiles
- [x] Synthetic e-commerce API
- [x] Authentication token correlation
- [x] HTTP assertions
- [x] Python analytics engine
- [x] SLA quality gates
- [x] P95 regression comparison
- [x] HTML and JSON reporting
- [x] Windows execution validation
- [x] Successful smoke test
- [x] Automated unit tests
- [x] CI/CD configuration

### Future Development

- [ ] Grafana live performance dashboards
- [ ] InfluxDB time-series metrics
- [ ] Docker Compose environment
- [ ] PostgreSQL-backed commerce application
- [ ] Distributed JMeter execution
- [ ] Infrastructure resource monitoring
- [ ] Advanced regression detection
- [ ] Automated performance trend analysis
- [ ] Historical benchmark storage
- [ ] PDF executive reporting
- [ ] GitHub Pages performance dashboard
- [ ] Full continuous performance testing pipeline
- [ ] Extended performance engineering case studies

---

## 🤝 Contributing

Contributions, improvements and technical feedback are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement and validate your changes.
4. Run the automated tests.
5. Submit a pull request.

For bug reports and feature suggestions, use the repository's [Issues](https://github.com/TihomirLazarevski/JMeter-Enterprise-Performance/issues) section.

---

## 👨‍💻 Author

<div align="center">

### Tihomir Lazarevski

**QA Engineer | QA Automation Specialist | Performance Engineering | Cybersecurity Enthusiast**

Passionate about software quality engineering, automated testing, performance optimization, API security and building reliable software solutions.

![QA](https://img.shields.io/badge/Quality-Assurance-blue?style=flat-square)
![Automation](https://img.shields.io/badge/Test-Automation-success?style=flat-square)
![Performance](https://img.shields.io/badge/Performance-Engineering-orange?style=flat-square)
![Security](https://img.shields.io/badge/API-Security-red?style=flat-square)

[![GitHub](https://img.shields.io/badge/GitHub-TihomirLazarevski-181717?style=for-the-badge&logo=github)](https://github.com/TihomirLazarevski)

[![Email](https://img.shields.io/badge/Email-Contact_Me-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:tihecot@gmail.com)

</div>

---

<div align="center">

### Quality is not just a process. It is an engineering mindset.

**Built in Bitola, Macedonia  Designed for the world.**

⭐ If you find this project useful, consider giving it a star.

**JMeter Enterprise Performance © 2026 Tihomir Lazarevski**

</div>
