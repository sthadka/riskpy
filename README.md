# StackRox Risk Calculator (Python)

Python implementation of StackRox/ACS deployment risk calculation. This tool fetches deployment information from the ACS API and calculates risk scores based on a configurable risk calculation model.

## Features

- Fetches deployments from ACS Central API
- Calculates risk scores using all 8 risk multipliers
- Configurable via `config/baseline.yaml`
- Supports API token or username/password authentication
- Outputs top riskiest deployments in text or JSON format

## Installation

### Using pip

```bash
pip install -r requirements.txt
```

### Using pipenv

```bash
# Install dependencies
pipenv install

# Install package in editable mode
pipenv install -e .

# Or if already in pipenv shell
pip install -e .
```

### Development Installation

```bash
# From the riskpy directory
pip install -e .
```

This installs the package in editable mode, so changes to the code are immediately available.

## Configuration

### Industry-Specific Profiles

Pre-configured risk profiles are available for different industries:
- **Healthcare** (`config/healthcare.yaml`) - HIPAA compliance, PHI protection
- **Finance & Banking** (`config/finance.yaml`) - PCI-DSS, SOX compliance
- **Government & Defense** (`config/government.yaml`) - FedRAMP, FISMA, supply chain security
- **Energy & Utilities** (`config/energy.yaml`) - NERC CIP, critical infrastructure
- **E-Commerce & Retail** (`config/ecommerce.yaml`) - PCI-DSS, customer data protection

See [docs/risk-profile.md](docs/risk-profile.md) for detailed explanations of each profile.

To use an industry profile:
```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --config config/healthcare.yaml \
  --top 20
```

### Custom Configuration

Copy `config/baseline.yaml` and customize it according to your needs. The configuration file allows you to:

- Enable/disable specific multipliers
- Adjust weights (maximum scores) for each multiplier
- Configure saturation points and thresholds
- Set up per-cluster or per-namespace overrides

## Usage

### Basic Usage

```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_API_TOKEN \
  --top 20
```

### Using Environment Variable for Token

```bash
export ROX_API_TOKEN=your_token_here
python -m riskpy.main \
  --base-url https://central.example.com \
  --top 20
```

### Using Username/Password

```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --username admin \
  --password your_password \
  --top 20
```

### Filter Deployments

Filter by namespace:
```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --namespace production \
  --top 10
```

Filter by cluster:
```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --cluster my-cluster \
  --top 10
```

Filter by both cluster and namespace:
```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --cluster my-cluster \
  --namespace production \
  --top 10
```

Use custom search query:
```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --query "Namespace:production+Deployment Type:Deployment" \
  --top 10
```

### Verbose Output

```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --verbose \
  --top 10
```

### Detailed Risk Breakdown

Show detailed breakdown explaining how each risk score is calculated:

```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --breakdown \
  --top 10
```

This will show:
- Each risk multiplier that contributed to the score
- The score for each multiplier
- The maximum weight (importance) of each multiplier
- Specific factors that contributed (e.g., policy violations, vulnerabilities, configuration issues)

Example output:
```
1. Deployment: machine-config-daemon
  ID: ea7f2509-1353-4c43-ba31-ea72b04b24c5
  Namespace: openshift-machine-config-operator
  Cluster: my-cluster
  Risk Score: 11.25

  Risk Breakdown:

    * Policy Violations:
         Score: 3.50
         Max Weight: 4.00
         Contributing Factors:
           - Policy: Require Non-Root User
             Severity: High
           - Policy: Disallow Privileged Containers
             Severity: Critical

    * Image Vulnerabilities:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Found 25 CVEs in images

    * Service Configuration:
         Score: 1.50
         Max Weight: 2.00
         Contributing Factors:
           - Container "app" in the deployment is privileged
           - Secrets db-password are used inside the deployment
```

### Compare Multiple Risk Profiles

Compare how different risk profiles rank the same deployments:

```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --compare-profiles \
    config/healthcare.yaml \
    config/finance.yaml \
    config/government.yaml \
  --top 20
```

This generates a markdown table showing:
- Baseline risk score and rank (first column)
- Relative ranks for each profile (additional columns)
- How the same deployment is ranked differently by each profile

Use `--verbose` to see scores in addition to ranks:

```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --compare-profiles \
    config/healthcare.yaml \
    config/finance.yaml \
  --verbose \
  --top 20
```

Example output:
```
| Rank | Deployment | Namespace | Cluster | Baseline Score | Baseline Rank | Healthcare Rank | Finance Rank |
|------|------------|-----------|---------|----------------|---------------|-----------------|--------------|
| 1 | nginx-prod | production | prod-cluster | 45.23 | 1 | 2 | 1 |
| 2 | api-server | production | prod-cluster | 38.50 | 2 | 1 | 3 |
| 3 | payment-api | payment | prod-cluster | 35.20 | 3 | 4 | 2 |
```

### JSON Output

```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --output json \
  --top 10
```

### Custom Configuration File

```bash
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --config /path/to/custom-baseline.yaml \
  --top 10
```

## Command Line Options

- `--base-url`: Base URL of ACS Central (required)
- `--api-token`: API token for authentication
- `--username`: Username for basic auth
- `--password`: Password for basic auth
- `--config`: Path to baseline.yaml (optional)
- `--query`: Search query to filter deployments (advanced)
- `--cluster`: Filter deployments by cluster name or ID
- `--namespace`: Filter deployments by namespace name
- `--limit`: Maximum number of deployments to process
- `--top`: Number of top riskiest deployments to show (default: 10)
- `--output`: Output format: `text` or `json` (default: text)
- `--verbose`: Show detailed multiplier breakdown
- `--breakdown`: Show detailed risk breakdown explaining how each score is calculated (recommended for understanding risk)
- `--compare-profiles`: Compare risk scores across multiple risk profiles (provide multiple config file paths)
- `--no-verify-ssl`: Disable SSL certificate verification

## API Authentication

The tool supports two authentication methods:

1. **API Token** (recommended): Set `--api-token` or `ROX_API_TOKEN` environment variable
2. **Basic Auth**: Use `--username` and `--password`

## Risk Multipliers

The calculator implements all 8 risk multipliers:

1. **Policy Violations** (max: 4.0) - Active policy violations
2. **Suspicious Process Executions** (max: 4.0) - Process baseline violations
3. **Image Vulnerabilities** (max: 4.0) - CVEs in container images
4. **Service Configuration** (max: 2.0) - Security context settings
5. **Service Reachability** (max: 2.0) - Network exposure levels
6. **Components Useful for Attackers** (max: 1.5) - Attack tools in images
7. **Number of Components in Image** (max: 1.5) - Attack surface size
8. **Image Freshness** (max: 1.5) - Image age

## Example Output

```
Top 10 Riskiest Deployments:

1. Deployment: nginx-production
   ID: abc123-def456-ghi789
   Namespace: production
   Risk Score: 45.23
   Multipliers:
     - Policy Violations: 3.50
       • Policy "Require Non-Root User" (severity: High)
     - Image Vulnerabilities: 4.00
       • Found 25 CVEs in images
     - Service Configuration: 1.50
       • Container "nginx" in the deployment is privileged
     - Service Reachability: 1.30
       • Port 80 is exposed to external clients
```

## Limitations

- The Python implementation may not have access to all data available in the Go implementation
- Some multipliers (like process baselines) require data from the risk API response
- Image vulnerability calculation may be less accurate if scan data is incomplete

## Development

To extend the calculator:

1. Add new multipliers in `risk_calculator.py`
2. Update `baseline.yaml` schema
3. Update `config.py` to handle new configuration options

## See Also

- `docs/risk-calculation.md` - Detailed documentation of risk calculation
- `docs/risk-configuration-spec.md` - Configuration specification
- `docs/risk-profile.md` - Industry-specific risk profiles and explanations
- `config/baseline.yaml` - Default configuration file
- `config/*.yaml` - Industry-specific configuration files (healthcare, finance, government, energy, ecommerce)

