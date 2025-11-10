# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**riskpy** is a Python implementation of the StackRox/ACS (Advanced Cluster Security) deployment risk calculation engine. It fetches deployment information from the ACS Central API and calculates risk scores based on a configurable risk model using 8 multipliers.

## Development Commands

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Install package in editable mode (recommended for development)
pip install -e .
```

### Running the Tool

```bash
# Basic usage
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --top 20

# Using environment variables
export ROX_API_TOKEN=your_token_here
export ROX_ENDPOINT=https://central.example.com
python -m riskpy.main --top 20

# With detailed breakdown
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --breakdown \
  --top 10

# Compare multiple risk profiles
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --compare-profiles \
    config/healthcare.yaml \
    config/finance.yaml \
  --top 20
```

## Architecture

### Core Components

1. **API Client** (`api_client.py`)
   - `ACSAPIClient`: Handles all communication with StackRox/ACS Central API
   - Supports both API token and username/password authentication
   - Key methods:
     - `list_deployments()`: Fetch deployments with optional query filters
     - `get_deployment_with_risk()`: Get deployment with risk data from API
     - `count_deployments()`: Count deployments matching query

2. **Risk Configuration** (`config.py`)
   - `RiskConfig`: Loads and validates YAML configuration files
   - Supports:
     - Per-multiplier enable/disable flags
     - Configurable weights (max scores) for each multiplier
     - Saturation points and thresholds
     - Per-cluster and per-namespace overrides
   - Default config location: `config/baseline.yaml` in current directory or riskpy package directory

3. **Risk Calculator** (`risk_calculator.py`)
   - `RiskCalculator`: Implements all 8 risk multipliers
   - Uses **multiplicative scoring model**: Overall risk = multiplier1 × multiplier2 × ... × multiplier8
   - Score normalization: `normalize_score(raw_score, saturation, max_weight)` converts raw values to range [1.0, max_weight]
   - Each multiplier returns `None` if not applicable, or a dict with:
     - `score`: normalized score
     - `factors`: list of contributing factors (for breakdown display)
     - `weight`: max weight for this multiplier

4. **Main Entry Point** (`main.py`)
   - Command-line argument parsing
   - Two modes:
     - **Single profile mode**: Calculate risk with one configuration
     - **Comparison mode**: Compare rankings across multiple risk profiles (enabled with `--compare-profiles`)
   - Output formats: text (default) or JSON

5. **Profile Comparison** (`profile_comparison.py`)
   - `calculate_risks_for_profiles()`: Calculate risk scores for all deployments across multiple profiles
   - `generate_comparison_table()`: Generate markdown table showing rank comparisons
   - `generate_detailed_comparison_table()`: Generate markdown table with scores and ranks

### The 8 Risk Multipliers

All multipliers are implemented in `risk_calculator.py`:

1. **Policy Violations** (`calculate_policy_violations`)
   - Weight: 4.0 (default)
   - Based on policy violation severity (LOW=1, MEDIUM=4, HIGH=9, CRITICAL=16)
   - Extracts violations from risk data API response

2. **Suspicious Process Executions** (`calculate_process_baselines`)
   - Weight: 4.0 (default)
   - Uses discount factor (0.9) to reduce contribution of each additional violation
   - Requires process baseline data from API

3. **Image Vulnerabilities** (`calculate_image_vulnerabilities`)
   - Weight: 4.0 (default)
   - Formula: Sum of (CVSS² / 10) for all CVEs
   - Parses vulnerability data from image scan results

4. **Service Configuration** (`calculate_service_config`)
   - Weight: 2.0 (default)
   - Checks for risky configurations:
     - Read-write volumes
     - Secrets usage
     - Added capabilities (ALL, SYS_ADMIN, NET_ADMIN, SYS_MODULE)
     - No capabilities dropped
     - Privileged containers (multiplies entire score by 2.0)

5. **Service Reachability** (`calculate_service_reachability`)
   - Weight: 2.0 (default)
   - Based on network exposure level:
     - INTERNAL: 1.0
     - NODE/HOST: 2.0
     - EXTERNAL/ROUTE: 3.0

6. **Components Useful for Attackers** (`calculate_risky_components`)
   - Weight: 1.5 (default)
   - Checks for presence of risky binaries: apk, apt, bash, curl, nmap, wget, etc.
   - Linear scaling from floor (0) to ceiling (10 components)

7. **Number of Components in Image** (`calculate_component_count`)
   - Weight: 1.5 (default)
   - Larger attack surface = higher risk
   - Linear scaling from floor (10) to ceiling (20 components)

8. **Image Freshness** (`calculate_image_age`)
   - Weight: 1.5 (default)
   - Penalizes old images
   - Linear scaling from floor_days (90) to ceiling_days (270)

### Risk Configuration System

Configuration files (`config/baseline.yaml` and industry-specific variants) control:

- **Global settings**: min/max scores, precision, scoring model
- **Per-multiplier settings**: enable/disable, weight, saturation, factor-specific configs
- **Overrides**: cluster-specific and namespace-specific multiplier adjustments
- **Industry profiles**: Pre-configured for Healthcare, Finance, Government, Energy, E-Commerce

When modifying risk calculation logic:
1. Update the corresponding `calculate_*` method in `risk_calculator.py`
2. Update the config schema in `config/baseline.yaml` if adding new parameters
3. Update `config.py` if adding new getter methods

### Data Flow

1. `main.py` initializes `ACSAPIClient` with credentials
2. Fetch deployments via `list_deployments(query=...)`
3. For each deployment, fetch detailed risk data via `get_deployment_with_risk(deployment_id)`
4. `RiskCalculator` processes deployment + risk_data through all 8 multipliers
5. Multiplier scores are multiplied together for overall score
6. Results are sorted by score and displayed (text or JSON)

### Industry-Specific Risk Profiles

Pre-configured profiles adjust multiplier weights for different compliance requirements:

- **Healthcare** (`config/healthcare.yaml`): Emphasizes PHI protection, HIPAA compliance
- **Finance** (`config/finance.yaml`): PCI-DSS, SOX compliance focused
- **Government** (`config/government.yaml`): FedRAMP, FISMA, supply chain security
- **Energy** (`config/energy.yaml`): NERC CIP, critical infrastructure
- **E-Commerce** (`config/ecommerce.yaml`): PCI-DSS, customer data protection

## Important Implementation Details

### API Authentication
- Supports two methods: API token (preferred) or username/password
- Token can be provided via `--api-token` flag or `ROX_API_TOKEN` environment variable
- Base URL can be provided via `--base-url` flag or `ROX_ENDPOINT` environment variable

### Risk Data Structure
The API returns risk data in this structure:
```
{
  "deployment": {...},  # Full deployment object
  "risk": {
    "results": [       # Results from built-in risk engine
      {
        "name": "Policy Violations",
        "factors": [{"message": "Policy Name (severity: High)"}]
      },
      ...
    ]
  }
}
```

The calculator uses this data for multipliers that rely on policy violations, process baselines, and vulnerability information.

### Score Normalization Formula
```python
def normalize_score(score, saturation, max_value):
    if score > saturation:
        return max_value
    if saturation <= 0:
        return 1.0
    return 1.0 + (score / saturation) * (max_value - 1.0)
```

This ensures all multiplier scores fall in the range [1.0, max_weight], with linear interpolation up to the saturation point.

### Package Structure
This package uses a non-standard structure where the package source files are in the root directory rather than a subdirectory. The `setup.py` uses `package_dir={"riskpy": "."}` to map the `riskpy` package to the current directory. When importing, always use `from riskpy.module import ...` format.
