# RiskPy: Configurable Container Risk Scoring for Modern Security Teams

## The Problem

Container security platforms typically use a one-size-fits-all risk scoring model. But **different industries have different priorities**:

- **Healthcare** must prioritize HIPAA compliance and PHI protection
- **Finance** focuses on PCI-DSS and financial data security
- **Government** requires FedRAMP/FISMA compliance and supply chain security
- **Energy** needs NERC CIP compliance for critical infrastructure
- **E-Commerce** prioritizes customer data and payment security

A generic risk score doesn't help security teams prioritize what matters most to their organization.

## The Solution

**RiskPy** is a Python-based tool that brings **configurable, industry-specific risk scoring** to Red Hat Advanced Cluster Security (ACS). It allows security teams to:

1. **Customize risk weights** based on organizational priorities
2. **Compare multiple risk profiles** side-by-side
3. **Get detailed breakdowns** explaining why deployments are risky
4. **Align risk scoring with compliance requirements**

## Key Features

### 🎯 Industry-Specific Risk Profiles

Pre-configured profiles for 5 major industries:
- **Healthcare** - Emphasizes policy violations and configuration security
- **Finance** - Prioritizes vulnerabilities and process monitoring
- **Government** - Focuses on supply chain and image security
- **Energy** - Balances all factors for critical infrastructure
- **E-Commerce** - Optimizes for customer data protection

### 📊 Multi-Profile Comparison

Compare how the same deployments rank under different risk profiles:

```bash
python -m riskpy.main \
  --compare-profiles \
    config/healthcare.yaml \
    config/finance.yaml \
    config/government.yaml \
  --top 20
```

This generates a markdown table showing how a deployment might rank #1 under Healthcare's profile but #5 under Finance's profile, helping teams understand which deployments matter most for their specific compliance needs.

### 🔍 Detailed Risk Breakdown

Understand exactly why a deployment is risky:

```
Deployment: payment-api
Risk Score: 45.23

Risk Breakdown:
  * Policy Violations: 3.50 (Max Weight: 4.00)
    - Policy "Require Non-Root User" (severity: High)
    - Policy "Disallow Privileged Containers" (severity: Critical)
  
  * Image Vulnerabilities: 4.00 (Max Weight: 4.00)
    - Found 25 CVEs in images
  
  * Service Configuration: 1.50 (Max Weight: 2.00)
    - Container is privileged
    - Secrets are mounted
```

This actionable breakdown tells security teams exactly what to fix first.

### ⚙️ Fully Configurable

Every aspect of risk calculation is configurable via YAML:

- **Multiplier weights** (how important each factor is)
- **Saturation points** (when factors reach maximum impact)
- **Thresholds** (when factors start contributing)
- **Enable/disable multipliers** (focus on what matters)

## How It Works

RiskPy implements the same **multiplicative risk scoring model** used by ACS, but with full configurability:

```
Final Risk Score = 1.0 × Multiplier₁ × Multiplier₂ × ... × Multiplierₙ
```

The tool calculates 8 risk multipliers:
1. **Policy Violations** (max: 4.0) - Active security policy violations
2. **Suspicious Process Executions** (max: 4.0) - Process baseline violations
3. **Image Vulnerabilities** (max: 4.0) - CVEs in container images
4. **Service Configuration** (max: 2.0) - Security context settings
5. **Service Reachability** (max: 2.0) - Network exposure levels
6. **Components Useful for Attackers** (max: 1.5) - Attack tools in images
7. **Number of Components in Image** (max: 1.5) - Attack surface size
8. **Image Freshness** (max: 1.5) - Image age

Each multiplier's weight, saturation point, and thresholds can be customized per industry or organizational need.

## Real-World Benefits

### For Security Teams
- **Prioritize effectively**: Focus on deployments that matter most for your industry
- **Actionable insights**: Detailed breakdowns show exactly what to fix
- **Compliance alignment**: Risk scores reflect your compliance requirements

### For Compliance Officers
- **Audit-ready**: Risk profiles document how risk aligns with regulations
- **Multi-framework support**: Compare how deployments rank under different compliance frameworks
- **Evidence-based**: Detailed factors provide evidence for compliance reports

### For DevOps Teams
- **Clear guidance**: Risk breakdowns show specific configuration issues
- **Quick wins**: Identify low-effort, high-impact fixes
- **Cluster/namespace filtering**: Focus on specific environments

## Use Cases

1. **Compliance Audits**: Generate risk reports aligned with HIPAA, PCI-DSS, FedRAMP, etc.
2. **Security Prioritization**: Identify the riskiest deployments for your specific industry
3. **Multi-Cloud Security**: Compare risk across different clusters and namespaces
4. **Policy Tuning**: Test how different risk weights affect prioritization
5. **Executive Reporting**: Generate markdown tables for leadership presentations

## Technical Highlights

- **Python-based**: Easy to integrate into CI/CD pipelines and automation
- **ACS API Integration**: Fetches real-time deployment and risk data
- **YAML Configuration**: Human-readable, version-controllable risk profiles
- **Markdown Output**: Tables ready for documentation and reports
- **CLI Tool**: Simple command-line interface for automation

## Getting Started

```bash
# Install
pipenv install
pipenv install -e .

# Run with healthcare profile
python -m riskpy.main \
  --base-url https://central.example.com \
  --api-token YOUR_TOKEN \
  --config config/healthcare.yaml \
  --breakdown \
  --top 20
```

## The Innovation

RiskPy solves a critical gap in container security: **one-size-fits-all risk scoring doesn't work**. By making risk calculation configurable and providing industry-specific profiles, security teams can finally prioritize based on what matters most to their organization.

This isn't just a tool—it's a **framework for aligning security priorities with business needs**.

---

**Built for security teams who need more than generic risk scores.**

