# Industry-Specific Risk Profiles

## Overview

Different industries have unique security requirements, compliance obligations, and risk tolerances. This document defines five industry-specific risk profiles for container security, each with tailored risk calculation weights that reflect the priorities and threat models of that industry.

## Understanding Risk Profiles

A risk profile adjusts the weights and importance of different risk multipliers based on:
- **Regulatory requirements** (HIPAA, PCI-DSS, SOX, etc.)
- **Threat models** (external attacks, insider threats, supply chain)
- **Business impact** (data breach costs, operational disruption)
- **Compliance priorities** (audit requirements, certification needs)

## Risk Multipliers Overview

Before diving into industry profiles, here's a quick reference to the 8 core risk multipliers:

1. **Policy Violations** (max: 4.0) - Security policy compliance
2. **Suspicious Process Executions** (max: 4.0) - Runtime behavior anomalies
3. **Image Vulnerabilities** (max: 4.0) - CVEs in container images
4. **Service Configuration** (max: 2.0) - Security context settings
5. **Service Reachability** (max: 2.0) - Network exposure levels
6. **Components Useful for Attackers** (max: 1.5) - Attack tools in images
7. **Number of Components in Image** (max: 1.5) - Attack surface size
8. **Image Freshness** (max: 1.5) - Image age and staleness

## Industry Risk Profiles

### 1. Healthcare

**Profile File:** `config/healthcare.yaml`

**Industry Characteristics:**
- HIPAA compliance requirements
- Protected Health Information (PHI) handling
- High regulatory scrutiny
- Patient safety criticality
- Medical device integration

**Risk Priorities:**
1. **Data Protection** - PHI breaches have severe legal and financial consequences
2. **Compliance** - HIPAA violations result in massive fines
3. **Availability** - Patient care depends on system availability
4. **Configuration Security** - Misconfigurations can expose sensitive data

**Weight Adjustments:**
- **Policy Violations: 4.5** (increased) - Compliance is critical
- **Service Configuration: 2.5** (increased) - Data protection depends on proper config
- **Image Vulnerabilities: 4.0** (standard) - Important but not highest priority
- **Service Reachability: 2.5** (increased) - Network exposure increases breach risk
- **Process Baselines: 4.0** (standard) - Important for detecting unauthorized access
- **Image Age: 1.8** (increased) - Older images may have unpatched vulnerabilities

**Rationale:**
Healthcare organizations face severe penalties for HIPAA violations (up to $1.5M per year). Policy violations directly indicate compliance failures. Service configuration is critical because misconfigured containers can expose PHI. Network reachability matters because exposed services increase attack surface for PHI exfiltration.

---

### 2. Finance & Banking

**Profile File:** `config/finance.yaml`

**Industry Characteristics:**
- PCI-DSS compliance for payment processing
- SOX compliance for financial reporting
- High-value financial transactions
- Regulatory oversight (FDIC, SEC, etc.)
- Zero-tolerance for data breaches

**Risk Priorities:**
1. **Vulnerability Management** - Financial systems are prime targets
2. **Compliance** - PCI-DSS and SOX violations have severe consequences
3. **Supply Chain Security** - Third-party components must be trusted
4. **Configuration Hardening** - Financial systems require strict security

**Weight Adjustments:**
- **Image Vulnerabilities: 5.0** (significantly increased) - Financial systems are high-value targets
- **Policy Violations: 4.5** (increased) - Compliance violations are costly
- **Service Configuration: 3.0** (significantly increased) - Hardening is critical
- **Risky Components: 2.0** (increased) - Attack tools increase breach risk
- **Component Count: 2.0** (increased) - Larger attack surface
- **Service Reachability: 2.5** (increased) - External exposure is dangerous

**Rationale:**
Financial institutions are prime targets for cybercriminals. A single vulnerability can lead to massive financial losses. PCI-DSS requires strict vulnerability management. Component security matters because financial systems often use third-party libraries that must be trusted. Configuration hardening is essential for meeting PCI-DSS requirements.

---

### 3. Government & Defense

**Profile File:** `config/government.yaml`

**Industry Characteristics:**
- Classified information handling
- Airgapped systems
- Supply chain security (especially for defense)
- National security implications
- Strict access controls

**Risk Priorities:**
1. **Supply Chain Security** - Compromised components are a national security risk
2. **Configuration Security** - Misconfigurations can create security gaps
3. **Process Monitoring** - Unauthorized processes indicate compromise
4. **Image Integrity** - Trusted sources only

**Weight Adjustments:**
- **Risky Components: 2.5** (significantly increased) - Attack tools are dangerous
- **Component Count: 2.0** (increased) - More components = more attack surface
- **Service Configuration: 3.0** (significantly increased) - Hardening is critical
- **Process Baselines: 4.5** (increased) - Unauthorized processes are red flags
- **Image Age: 2.0** (increased) - Older images may have backdoors
- **Image Vulnerabilities: 4.0** (standard) - Important but supply chain is higher priority

**Rationale:**
Government systems handle classified information. Supply chain attacks (like SolarWinds) are a major concern. Components from untrusted sources or containing attack tools are unacceptable. Process monitoring is critical because unauthorized processes can indicate nation-state attacks. Configuration hardening is essential for defense-in-depth.

---

### 4. Energy & Utilities

**Profile File:** `config/energy.yaml`

**Industry Characteristics:**
- Critical infrastructure
- Operational Technology (OT) integration
- 24/7 availability requirements
- Physical safety implications
- Regulatory compliance (NERC CIP)

**Risk Priorities:**
1. **Availability** - System downtime affects power generation/distribution
2. **Operational Security** - OT systems control physical infrastructure
3. **Vulnerability Management** - Critical infrastructure is a target
4. **Configuration Stability** - Changes can disrupt operations

**Weight Adjustments:**
- **Service Reachability: 3.0** (significantly increased) - Network exposure is dangerous for OT
- **Service Configuration: 2.5** (increased) - Proper config prevents operational issues
- **Image Vulnerabilities: 4.5** (increased) - Critical infrastructure is targeted
- **Process Baselines: 4.5** (increased) - Unauthorized processes can disrupt operations
- **Policy Violations: 4.0** (standard) - Compliance matters but availability is critical
- **Image Age: 1.3** (decreased) - Stability may be preferred over freshness

**Rationale:**
Energy systems are critical infrastructure. A cyberattack on power grids can have catastrophic consequences (see Ukraine 2015, Colonial Pipeline 2021). Network exposure is particularly dangerous because OT systems were historically airgapped. Process monitoring is critical because unauthorized processes can disrupt operations. However, image freshness is less critical if systems are stable and secure.

---

### 5. E-Commerce & Retail

**Profile File:** `config/ecommerce.yaml`

**Industry Characteristics:**
- PCI-DSS compliance for payment processing
- High transaction volumes
- Customer data protection (PII)
- Seasonal traffic spikes
- Third-party integrations

**Risk Priorities:**
1. **Payment Security** - PCI-DSS compliance is mandatory
2. **Customer Data Protection** - PII breaches damage brand and incur fines
3. **Availability** - Downtime during peak seasons is costly
4. **Vulnerability Management** - E-commerce sites are frequent targets

**Weight Adjustments:**
- **Image Vulnerabilities: 4.5** (increased) - E-commerce sites are frequent targets
- **Policy Violations: 4.0** (standard) - PCI-DSS compliance matters
- **Service Reachability: 2.5** (increased) - Public-facing services need protection
- **Service Configuration: 2.5** (increased) - Proper config protects customer data
- **Risky Components: 1.8** (increased) - Attack tools increase breach risk
- **Image Age: 1.3** (decreased) - Stability during peak seasons may be preferred

**Rationale:**
E-commerce companies process millions of payment transactions. PCI-DSS requires strict security controls. Customer data breaches (like Target 2013) result in massive financial losses and brand damage. Public-facing services are constantly under attack, making vulnerability management critical. However, during peak seasons (Black Friday, holidays), stability may be preferred over frequent image updates.

---

## Using Risk Profiles

### Selecting a Profile

1. **Identify your industry** from the five profiles above
2. **Copy the corresponding config file** to `baseline.yaml`
3. **Customize as needed** for your specific requirements
4. **Use with riskpy tool:**

```bash
pipenv run python -m riskpy.main \
  --base-url $ROX_ENDPOINT \
  --config config/healthcare.yaml \
  --breakdown \
  --top 20
```

### Customizing Profiles

Each profile is a starting point. You can:
- **Adjust weights** based on your organization's risk tolerance
- **Enable/disable multipliers** based on your capabilities
- **Add overrides** for specific clusters or namespaces
- **Combine elements** from multiple profiles

### Profile Comparison

| Multiplier | Healthcare | Finance | Government | Energy | E-Commerce |
|------------|-----------|---------|------------|--------|------------|
| Policy Violations | 4.5 | 4.5 | 4.0 | 4.0 | 4.0 |
| Process Baselines | 4.0 | 4.0 | 4.5 | 4.5 | 4.0 |
| Image Vulnerabilities | 4.0 | 5.0 | 4.0 | 4.5 | 4.5 |
| Service Config | 2.5 | 3.0 | 3.0 | 2.5 | 2.5 |
| Service Reachability | 2.5 | 2.5 | 2.0 | 3.0 | 2.5 |
| Risky Components | 1.5 | 2.0 | 2.5 | 1.5 | 1.8 |
| Component Count | 1.5 | 2.0 | 2.0 | 1.5 | 1.5 |
| Image Age | 1.8 | 1.5 | 2.0 | 1.3 | 1.3 |

## Best Practices

### 1. Start with Industry Profile
Begin with the profile that matches your industry, then customize.

### 2. Validate Against Compliance
Ensure your profile aligns with regulatory requirements:
- **Healthcare:** HIPAA, HITECH
- **Finance:** PCI-DSS, SOX, GLBA
- **Government:** FedRAMP, FISMA, NIST
- **Energy:** NERC CIP
- **E-Commerce:** PCI-DSS, GDPR, CCPA

### 3. Regular Review
Review and update your risk profile:
- Quarterly or when regulations change
- After security incidents
- When threat landscape evolves
- When business priorities shift

### 4. Test and Validate
- Compare scores across different profiles
- Validate that high-risk deployments align with your expectations
- Adjust weights based on actual risk incidents

### 5. Document Decisions
Document why you chose specific weights:
- Regulatory requirements
- Threat intelligence
- Business impact analysis
- Risk tolerance

## Implementation Notes

### Weight Ranges

The profiles use weights within these ranges:
- **Critical multipliers:** 4.0 - 5.0 (highest impact)
- **Important multipliers:** 2.5 - 3.0 (significant impact)
- **Standard multipliers:** 1.5 - 2.0 (moderate impact)
- **Lower priority:** 1.3 - 1.5 (baseline impact)

### Saturation Points

Saturation points are generally kept at default values unless there's a specific reason to change them. They control when multipliers reach their maximum value.

### Thresholds

Thresholds (like image age floor/ceiling) may be adjusted based on:
- Update frequency capabilities
- Change management processes
- Operational requirements

## Future Enhancements

Planned additions to risk profiles:
1. **Compliance-specific multipliers** (HIPAA violations, PCI-DSS failures)
2. **Industry-specific threat intelligence** integration
3. **Business criticality** adjustments
4. **Geographic/regulatory** variations
5. **Custom multiplier** definitions

## References

- [Risk Calculation Documentation](./risk-calculation.md)
- [Risk Configuration Specification](./risk-configuration-spec.md)
- [Risk Expansion Opportunities](./risk-expansion.md)

