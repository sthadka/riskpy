# Risk Calculation Expansion Opportunities

## Overview

This document investigates additional factors and variables that could improve the accuracy and usefulness of StackRox deployment risk scoring. The current implementation focuses on 8 core multipliers, but there are many other security-relevant factors that could enhance risk assessment.

## Current Coverage Analysis

### Currently Assessed Factors

1. **Policy Violations** - Active security policy violations
2. **Process Baselines** - Suspicious process executions
3. **Image Vulnerabilities** - CVEs in container images
4. **Service Configuration** - Security context settings (privileged, volumes, secrets, capabilities)
5. **Service Reachability** - Network exposure levels
6. **Risky Components** - Attack tools in images
7. **Component Count** - Attack surface size
8. **Image Age** - Staleness of container images

### Gaps Identified

The current implementation focuses primarily on:
- Static configuration analysis
- Image-level vulnerabilities
- Basic network exposure

Missing areas include:
- Runtime behavior and threat intelligence
- Dependency relationships and blast radius
- Compliance and governance
- Business context and asset value
- Historical attack patterns
- Resource usage and anomalies

## Proposed New Risk Factors

### 1. Runtime Security Indicators

#### 1.1 Network Traffic Anomalies
**Description:** Analyze network traffic patterns for suspicious behavior
- Unusual outbound connections
- Communication with known malicious IPs
- DNS tunneling indicators
- High data transfer volumes

**Risk Rationale:** Network anomalies often indicate active compromise or data exfiltration attempts.

**Scoring Approach:**
- Base score: 1.0 (no anomalies)
- Low anomaly: 1.2
- Medium anomaly: 1.5
- High anomaly: 2.0
- Known malicious communication: 3.0

**Implementation Considerations:**
- Requires network flow data collection
- May need integration with threat intelligence feeds
- Should consider false positives from legitimate services

#### 1.2 Resource Usage Anomalies
**Description:** Detect unusual CPU, memory, or I/O patterns that might indicate cryptomining, DDoS participation, or other malicious activity

**Risk Rationale:** Resource abuse is a common indicator of compromise.

**Scoring Approach:**
- Baseline deviation scoring
- Threshold-based (e.g., >200% baseline = higher risk)
- Max multiplier: 2.0

**Implementation Considerations:**
- Requires metrics collection infrastructure
- Needs baseline establishment period
- Should account for legitimate scaling events

#### 1.3 File System Anomalies
**Description:** Monitor for unexpected file system changes
- Unusual file creation/modification patterns
- Writable system directories
- Suspicious file types (e.g., executables in data directories)

**Risk Rationale:** File system changes can indicate malware installation or data tampering.

**Scoring Approach:**
- Event-based scoring with decay over time
- Max multiplier: 1.8

**Implementation Considerations:**
- Requires file system monitoring (FIM)
- High volume of events may require aggregation
- Integration with runtime security sensors needed

### 2. Dependency and Supply Chain Risk

#### 2.1 Dependency Chain Depth
**Description:** Assess risk based on the depth and complexity of dependency chains
- Direct dependencies vs. transitive dependencies
- Number of dependency levels
- Known vulnerable dependencies in the chain

**Risk Rationale:** Deeper dependency chains increase attack surface and make vulnerability management more difficult.

**Scoring Approach:**
- Linear scaling based on depth
- Max multiplier: 1.5
- Formula: `1.0 + (depth / 10) × 0.5`

**Implementation Considerations:**
- Requires dependency graph analysis
- May need SBOM (Software Bill of Materials) data
- Integration with dependency scanners

#### 2.2 Supply Chain Risk Indicators
**Description:** Assess risk from supply chain factors
- Image registry reputation
- Publisher/developer reputation
- Signing status and verification
- Known supply chain attacks on dependencies

**Risk Rationale:** Supply chain attacks are increasingly common and difficult to detect.

**Scoring Approach:**
- Multi-factor scoring
- Unsigned images: +0.3
- Unknown/untrusted registry: +0.5
- Known compromised component: +1.5
- Max multiplier: 2.5

**Implementation Considerations:**
- Requires registry reputation data
- May need integration with supply chain security tools
- Signature verification infrastructure needed

#### 2.3 Dependency Age and Maintenance Status
**Description:** Assess risk based on dependency maintenance
- Last update date
- Active maintainer status
- Deprecated/unmaintained packages
- Known abandoned projects

**Risk Rationale:** Unmaintained dependencies are more likely to contain unpatched vulnerabilities.

**Scoring Approach:**
- Time-based decay scoring
- Max multiplier: 1.8

**Implementation Considerations:**
- Requires dependency metadata collection
- Integration with package registries
- May need manual curation for critical dependencies

### 3. Compliance and Governance

#### 3.1 Compliance Violations
**Description:** Assess risk from compliance and regulatory violations
- PCI-DSS violations
- HIPAA violations
- SOC 2 control failures
- Industry-specific compliance (e.g., NIST, CIS benchmarks)

**Risk Rationale:** Compliance violations can result in regulatory fines, legal liability, and reputational damage.

**Scoring Approach:**
- Severity-based scoring (similar to policy violations)
- Max multiplier: 3.0
- Can be weighted by compliance framework importance

**Implementation Considerations:**
- Requires compliance framework definitions
- May need integration with compliance tools
- Should be configurable per organization

#### 3.2 Data Classification and Sensitivity
**Description:** Assess risk based on the sensitivity of data processed
- PII handling
- Financial data
- Health information
- Intellectual property
- No sensitive data

**Risk Rationale:** Breaches involving sensitive data have higher impact and regulatory consequences.

**Scoring Approach:**
- Tiered scoring based on data classification
- No sensitive data: 1.0
- Public data: 1.0
- Internal data: 1.2
- Confidential data: 1.5
- Restricted data: 2.0
- Max multiplier: 2.5

**Implementation Considerations:**
- Requires data classification system
- May need manual labeling
- Integration with data loss prevention tools

#### 3.3 Audit and Logging Coverage
**Description:** Assess risk based on audit logging configuration
- Security event logging enabled
- Log retention period
- Log tampering protection
- Centralized logging

**Risk Rationale:** Inadequate logging makes incident detection and forensics difficult.

**Scoring Approach:**
- Multi-factor scoring
- No logging: 1.5
- Partial logging: 1.2
- Comprehensive logging: 1.0
- Max multiplier: 1.5

**Implementation Considerations:**
- Requires logging configuration analysis
- May need integration with log management systems

### 4. Business Context and Asset Value

#### 4.1 Business Criticality
**Description:** Assess risk based on business importance
- Revenue-generating services
- Customer-facing services
- Internal services
- Development/test environments

**Risk Rationale:** Business-critical services have higher impact when compromised.

**Scoring Approach:**
- Configurable per deployment
- Development/test: 0.8 (lower risk due to lower impact)
- Internal: 1.0
- Customer-facing: 1.3
- Critical revenue: 1.5
- Max multiplier: 1.5

**Implementation Considerations:**
- Requires business context labeling
- May need integration with CMDB or service catalog
- Should be user-configurable

#### 4.2 Deployment Scale and Impact
**Description:** Assess risk based on deployment characteristics
- Number of replicas
- Geographic distribution
- User count
- Data volume

**Risk Rationale:** Larger deployments have greater blast radius and impact.

**Scoring Approach:**
- Logarithmic scaling to avoid over-penalizing large legitimate deployments
- Max multiplier: 1.4

**Implementation Considerations:**
- Requires deployment metadata
- Should account for auto-scaling

#### 4.3 Data Residency and Sovereignty
**Description:** Assess risk from data residency requirements
- Cross-border data transfers
- Regulatory jurisdiction compliance
- Data localization requirements

**Risk Rationale:** Violations can result in legal and regulatory issues.

**Scoring Approach:**
- Violation-based scoring
- Max multiplier: 1.8

**Implementation Considerations:**
- Requires geographic data
- Needs regulatory rule definitions

### 5. Threat Intelligence and Historical Data

#### 5.1 Threat Intelligence Matching
**Description:** Assess risk based on threat intelligence indicators
- Known malicious IPs/domains
- File hashes in threat feeds
- Behavioral indicators (IOCs)
- TTPs (Tactics, Techniques, Procedures) matching

**Risk Rationale:** Active threat intelligence provides real-time risk assessment.

**Scoring Approach:**
- IoC match severity-based
- Max multiplier: 3.5
- Can be time-decayed for historical matches

**Implementation Considerations:**
- Requires threat intelligence feed integration
- May need subscription to commercial feeds
- Should handle feed updates and expiration

#### 5.2 Historical Attack Patterns
**Description:** Assess risk based on past security incidents
- Previous compromises
- Recurring policy violations
- Pattern of suspicious activity
- Incident frequency

**Risk Rationale:** Deployments with history of issues are more likely to have future problems.

**Scoring Approach:**
- Time-decayed scoring based on incident history
- Max multiplier: 2.0

**Implementation Considerations:**
- Requires incident tracking system
- Needs time-decay algorithm
- Should account for remediation efforts

#### 5.3 Vulnerability Exploitability
**Description:** Assess risk based on vulnerability exploitability beyond just CVSS
- Public exploits available
- Exploit complexity (CVSS)
- Active exploitation in the wild
- Proof-of-concept availability

**Risk Rationale:** Exploitability is a better indicator of real risk than severity alone.

**Scoring Approach:**
- Enhance existing vulnerability multiplier
- Add exploitability factor: 1.0-2.0
- Max combined multiplier: 5.0 (up from 4.0)

**Implementation Considerations:**
- Requires exploit database integration
- May need manual curation
- Integration with CVE databases

### 6. Configuration and Security Posture

#### 6.1 RBAC and Access Control
**Description:** Assess risk from role-based access control configuration
- Overly permissive service accounts
- Cluster-admin usage
- Excessive RBAC permissions
- Unused service accounts

**Risk Rationale:** Overly permissive access increases attack surface and privilege escalation risk.

**Scoring Approach:**
- Permission level-based scoring
- Max multiplier: 2.0

**Implementation Considerations:**
- Requires RBAC analysis
- Needs permission level calculation
- Integration with Kubernetes RBAC data

#### 6.2 Network Policies and Segmentation
**Description:** Assess risk from network segmentation
- Network policy coverage
- Ingress/egress restrictions
- Micro-segmentation implementation
- Default-deny policies

**Risk Rationale:** Poor network segmentation allows lateral movement after initial compromise.

**Scoring Approach:**
- Coverage-based scoring
- Max multiplier: 1.8

**Implementation Considerations:**
- Requires network policy analysis
- Needs policy coverage calculation

#### 6.3 Resource Limits and Quotas
**Description:** Assess risk from resource configuration
- Missing resource limits
- Excessive resource requests
- No resource quotas
- CPU/memory exhaustion risk

**Risk Rationale:** Resource exhaustion can lead to DoS and enable other attacks.

**Scoring Approach:**
- Multi-factor scoring
- Max multiplier: 1.5

**Implementation Considerations:**
- Requires resource configuration analysis
- Should account for cluster capacity

#### 6.4 Pod Security Standards
**Description:** Assess risk based on Kubernetes Pod Security Standards compliance
- Restricted profile compliance
- Baseline profile compliance
- Privileged profile usage

**Risk Rationale:** Pod Security Standards provide best-practice security configurations.

**Scoring Approach:**
- Profile-based scoring
- Max multiplier: 1.8

**Implementation Considerations:**
- Requires Pod Security Standards evaluation
- May need k8s version compatibility checks

### 7. Image and Container Security Enhancements

#### 7.1 Image Signature and Verification
**Description:** Assess risk based on image signing and verification
- Signed images
- Signature verification status
- Trusted registry usage
- Image signing policy compliance

**Risk Rationale:** Image signing prevents tampering and ensures authenticity.

**Scoring Approach:**
- Binary scoring with enhancement
- Unsigned: 1.3
- Signed and verified: 1.0
- Max multiplier: 1.3

**Implementation Considerations:**
- Requires signature verification infrastructure
- Integration with container registries

#### 7.2 Image Distro and Base Image Risk
**Description:** Assess risk based on base image characteristics
- Minimal base images (Alpine, Distroless)
- Full OS images (Ubuntu, CentOS)
- Custom/unknown base images
- Known vulnerable base images

**Risk Rationale:** Minimal base images have smaller attack surfaces.

**Scoring Approach:**
- Base image type-based scoring
- Max multiplier: 1.5

**Implementation Considerations:**
- Requires base image identification
- Needs base image vulnerability tracking

#### 7.3 Multi-Stage Build Analysis
**Description:** Assess risk based on build process security
- Multi-stage builds used
- Build-time secrets exposure
- Build tool vulnerabilities
- Build reproducibility

**Risk Rationale:** Build process security affects supply chain risk.

**Scoring Approach:**
- Build process evaluation
- Max multiplier: 1.4

**Implementation Considerations:**
- Requires build metadata
- May need CI/CD integration

### 8. Advanced Vulnerability Analysis

#### 8.1 Vulnerability Fix Availability
**Description:** Assess risk based on patch availability
- Patches available
- Patch age (how long since patch released)
- No patch available
- Workaround available

**Risk Rationale:** Unpatched vulnerabilities with available fixes are more critical.

**Scoring Approach:**
- Enhance existing vulnerability multiplier
- Add patch availability factor
- Max combined multiplier: 4.5

**Implementation Considerations:**
- Requires patch database integration
- Needs vulnerability-to-patch mapping

#### 8.2 Vulnerability Context
**Description:** Assess risk based on vulnerability context
- Vulnerability in running code vs. unused dependencies
- Vulnerability reachability
- Attack vector (network, local, adjacent)
- User interaction required

**Risk Rationale:** Context-aware vulnerability scoring is more accurate.

**Scoring Approach:**
- Context-based adjustment to CVSS
- Max multiplier adjustment: up to 4.5

**Implementation Considerations:**
- Requires code analysis
- Needs dependency usage analysis

#### 8.3 Vulnerability Age and Exploitation Window
**Description:** Assess risk based on vulnerability lifecycle
- Days since CVE publication
- Days since exploit discovery
- Active exploitation period
- Remediation timeline

**Risk Rationale:** Older vulnerabilities with exploits are more likely to be targeted.

**Scoring Approach:**
- Time-based enhancement
- Max multiplier: 4.5

**Implementation Considerations:**
- Requires CVE timeline data
- Needs exploit timeline tracking

### 9. Integration and Ecosystem Risk

#### 9.1 Third-Party Service Dependencies
**Description:** Assess risk from external service dependencies
- External API dependencies
- Third-party service reliability
- Service provider security posture
- API authentication/authorization

**Risk Rationale:** External dependencies introduce additional attack surfaces.

**Scoring Approach:**
- Dependency count and type-based
- Max multiplier: 1.6

**Implementation Considerations:**
- Requires service dependency mapping
- May need manual configuration

#### 9.2 Cloud Provider Security Posture
**Description:** Assess risk based on cloud provider security
- Provider security certifications
- Shared responsibility model compliance
- Provider security incidents
- Region-specific risks

**Risk Rationale:** Cloud provider security affects overall risk posture.

**Scoring Approach:**
- Provider and region-based scoring
- Max multiplier: 1.3

**Implementation Considerations:**
- Requires cloud provider data
- Needs region-specific information

#### 9.3 CI/CD Pipeline Security
**Description:** Assess risk from CI/CD pipeline configuration
- Pipeline security practices
- Secret management
- Build environment security
- Deployment automation security

**Risk Rationale:** CI/CD compromise can affect all deployments.

**Scoring Approach:**
- Pipeline security evaluation
- Max multiplier: 1.8

**Implementation Considerations:**
- Requires CI/CD integration
- Needs pipeline configuration analysis

## Implementation Priority Recommendations

### High Priority (Immediate Value)
1. **Vulnerability Exploitability** - Enhances existing vulnerability multiplier
2. **RBAC and Access Control** - Common misconfiguration
3. **Network Policies and Segmentation** - Critical for defense-in-depth
4. **Business Criticality** - Provides context for risk interpretation

### Medium Priority (Significant Value)
5. **Threat Intelligence Matching** - Real-time risk assessment
6. **Compliance Violations** - Regulatory requirements
7. **Image Signature and Verification** - Supply chain security
8. **Resource Limits and Quotas** - DoS prevention

### Low Priority (Nice to Have)
9. **Runtime Anomalies** - Requires significant infrastructure
10. **Historical Attack Patterns** - Needs incident tracking
11. **Dependency Chain Analysis** - Complex implementation

## Scoring Model Considerations

### Multiplicative vs. Additive Models
- **Current:** Multiplicative (compounds risk)
- **Consideration:** Some factors might be better as additive (e.g., business criticality as a multiplier adjustment)
- **Recommendation:** Hybrid model - most factors multiplicative, some as additive adjustments

### Weight Adjustment
- Current multipliers range from 1.5 to 4.0
- New factors should fit within or extend this range
- Business criticality might adjust final score rather than multiply

### Saturation Points
- Current saturation points prevent over-scoring
- New factors should maintain similar saturation behavior
- Consider dynamic saturation based on deployment characteristics

## Data Requirements

### New Data Sources Needed
1. **Threat Intelligence Feeds** - Commercial or open-source
2. **Vulnerability Databases** - CVE, EPSS (Exploit Prediction Scoring System)
3. **Compliance Frameworks** - Policy definitions
4. **Business Context** - CMDB, service catalogs
5. **Runtime Metrics** - Network flows, resource usage
6. **Incident Data** - Historical security events

### Integration Points
1. **Sensor/Collector** - Runtime data collection
2. **Threat Intelligence APIs** - External feeds
3. **Compliance Engines** - Policy evaluation
4. **Business Systems** - CMDB, ticketing systems
5. **Log Aggregation** - Security event correlation

## Testing and Validation

### Validation Approach
1. **Historical Incident Correlation** - Compare scores to past incidents
2. **Red Team Exercises** - Validate against simulated attacks
3. **Customer Feedback** - Real-world accuracy assessment
4. **A/B Testing** - Compare old vs. new scoring

### Metrics to Track
- False positive rate
- False negative rate
- Score distribution
- Correlation with actual incidents
- Customer satisfaction

## Conclusion

The expansion of risk factors should focus on:
1. **Context-aware scoring** - Business impact and asset value
2. **Runtime indicators** - Active threat detection
3. **Supply chain security** - Dependency and image trust
4. **Compliance alignment** - Regulatory requirements
5. **Threat intelligence** - Real-time risk assessment

Prioritization should balance:
- Implementation complexity
- Data availability
- Customer value
- Accuracy improvement

The goal is to create a more comprehensive, accurate, and actionable risk scoring system that helps customers prioritize security efforts effectively.

