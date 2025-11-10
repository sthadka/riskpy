# Risk Calculation Documentation

## Overview

StackRox calculates deployment risk using a **multiplicative scoring model**. The risk score starts at `1.0` and is multiplied by each risk factor (called "multipliers") to produce the final risk score. This design ensures that multiple risk factors compound to create a higher overall risk score.

## Risk Score Calculation Formula

```
Final Risk Score = 1.0 × Multiplier₁ × Multiplier₂ × ... × Multiplierₙ
```

Each multiplier returns a score between `1.0` and its maximum value (ranging from `1.5` to `4.0` depending on the multiplier). If a multiplier doesn't apply to a deployment, it is excluded from the calculation (effectively multiplying by `1.0`).

## Risk Multipliers

The deployment risk calculation uses **8 multipliers**, ordered by their maximum impact (highest to lowest):

1. **Policy Violations** (max: 4.0)
2. **Suspicious Process Executions** (max: 4.0)
3. **Image Vulnerabilities** (max: 4.0)
4. **Service Configuration** (max: 2.0)
5. **Service Reachability** (max: 2.0)
6. **Components Useful for Attackers** (max: 1.5)
7. **Number of Components in Image** (max: 1.5)
8. **Image Freshness** (max: 1.5)

### 1. Policy Violations

**Maximum Score:** 4.0  
**Heading:** "Policy Violations"

**Description:**
Scores active policy violations for the deployment. Each violation's impact is calculated based on the policy's severity level, with higher severity violations contributing more to the risk score.

**Calculation:**
- For each active policy violation, calculate: `severity_impact = severity²`
  - `LOW_SEVERITY` (1) → impact = 1
  - `MEDIUM_SEVERITY` (2) → impact = 4
  - `HIGH_SEVERITY` (3) → impact = 9
  - `CRITICAL_SEVERITY` (4) → impact = 16
- Sum all severity impacts: `severitySum = Σ(severity_impact)`
- Normalize the score using saturation point `50` and max value `4.0`

**Normalization Formula:**
```
If severitySum > 50:
    score = 4.0
Else:
    score = 1.0 + (severitySum / 50) × (4.0 - 1.0)
```

**Factors:**
- Lists each violated policy with its severity level (e.g., "Policy Name (severity: High)")

**Rationale:**
Policy violations directly indicate security misconfigurations or threats. The squared severity ensures that critical violations have a much larger impact than low-severity ones, reflecting their real-world security significance.

---

### 2. Suspicious Process Executions

**Maximum Score:** 4.0  
**Heading:** "Suspicious Process Executions"

**Description:**
Scores deployments based on processes that violate process baselines (suspicious or unexpected process executions). This feature must be enabled via the `ROX_PROCESS_BASELINE_RISK` environment variable.

**Calculation:**
- Uses a discounted incremental scoring system:
  - Starts with an increment of `2.0` (processBaselineSaturation / 5)
  - Each violating process adds the current increment to the score
  - After each process, the increment is multiplied by `0.9` (discount factor)
  - This means: 1st process adds 2.0, 2nd adds 1.8, 3rd adds 1.62, etc.
- Normalize the score using saturation point `10` and max value `4.0`

**Normalization Formula:**
```
If score > 10:
    score = 4.0
Else:
    score = 1.0 + (score / 10) × (4.0 - 1.0)
```

**Factors:**
- Lists each suspicious process execution with container name and arguments (e.g., "Detected execution of suspicious process 'bash' with args '--help' in container my-container")

**Rationale:**
Process baseline violations indicate potential security incidents or misconfigurations. The discounted scoring ensures that the first few violations have the most impact, as multiple violations often indicate a pattern rather than independent events.

---

### 3. Image Vulnerabilities

**Maximum Score:** 4.0  
**Heading:** "Image Vulnerabilities"

**Description:**
Scores deployments based on vulnerabilities (CVEs) found in container images. The score considers both the number and severity of vulnerabilities.

**Calculation:**
For each vulnerability in image components:
- Map vulnerability severity to a CVSS-equivalent score:
  - **CVSSv2:**
    - `LOW` → 2.0
    - `MODERATE` → 5.5
    - `IMPORTANT` → 8.5
  - **CVSSv3.x:**
    - `LOW` → 2.0
    - `MODERATE` → 5.5
    - `IMPORTANT` → 8.0
    - `CRITICAL` → 9.5
- For each vulnerability, calculate: `vuln_contribution = (severity_score²) / 10`
- Sum all contributions: `vulnSum = Σ(vuln_contribution)`
- Normalize using saturation point `100` and max value `4.0`

**Normalization Formula:**
```
If vulnSum > 100:
    score = 4.0
Else:
    score = 1.0 + (vulnSum / 100) × (4.0 - 1.0)
```

**Factors:**
- Reports the total number of CVEs and the severity range (e.g., "Image 'nginx:latest' contains 15 CVEs with severities ranging between Low and Critical")

**Rationale:**
Vulnerabilities in container images are a primary attack vector. The squared scoring ensures that higher-severity vulnerabilities contribute disproportionately more, reflecting their exploitability and impact. The system uses severity ratings rather than raw CVSS scores because severity ratings are more meaningful for prioritization.

**Note:** For deployments with multiple images, the maximum score across all images is used.

---

### 4. Service Configuration

**Maximum Score:** 2.0  
**Heading:** "Service Configuration"

**Description:**
Scores deployments based on security configuration issues in the Kubernetes deployment specification.

**Calculation:**
- Start with `overallScore = 0.0`
- **Read-Write Volumes:** If any volume is mounted read-write (not read-only), add `+1.0`
- **Secrets Usage:** If any secrets are mounted in containers, add `+1.0`
- **Capabilities Added:** If any of these capabilities are added, add `+1.0`:
  - `ALL`
  - `SYS_ADMIN`
  - `NET_ADMIN`
  - `SYS_MODULE`
- **No Capabilities Dropped:** If no capabilities are dropped, add `+1.0`
- **Privileged Container:** If any container runs in privileged mode, multiply the entire score by `2.0`
- Normalize using saturation point `8` and max value `2.0`

**Normalization Formula:**
```
If overallScore > 8:
    score = 2.0
Else:
    score = 1.0 + (overallScore / 8) × (2.0 - 1.0)
```

**Factors:**
- Lists each configuration issue found (e.g., "Volumes data, logs were mounted RW", "Secrets db-password are used inside the deployment", "Capabilities SYS_ADMIN were added", "No capabilities were dropped", "Container 'app' in the deployment is privileged")

**Rationale:**
These configuration issues increase the attack surface and potential impact of a compromise. Privileged containers are particularly dangerous as they provide full access to the host system, hence the 2x multiplier.

---

### 5. Service Reachability

**Maximum Score:** 2.0  
**Heading:** "Service Reachability"

**Description:**
Scores deployments based on how exposed their ports are to potential attackers. More exposed services have higher risk.

**Calculation:**
- For each exposed port, calculate exposure value:
  - `INTERNAL` (cluster-internal only) → `1.0`
  - `NODE` or `HOST` (exposed on node interfaces) → `2.0`
  - `EXTERNAL` or `ROUTE` (exposed to external clients) → `3.0`
- Sum all port exposure values: `reachabilitySum = Σ(exposure_value)`
- Normalize using saturation point `10` and max value `2.0`

**Normalization Formula:**
```
If reachabilitySum > 10:
    score = 2.0
Else:
    score = 1.0 + (reachabilitySum / 10) × (2.0 - 1.0)
```

**Factors:**
- Lists each port and its exposure level (e.g., "Port 8080 is exposed to external clients", "Port 9090 is exposed on node interfaces")

**Rationale:**
Services exposed to external networks are more accessible to attackers and have a larger attack surface. External exposure represents the highest risk, as it can be accessed from the internet.

---

### 6. Components Useful for Attackers

**Maximum Score:** 1.5  
**Heading:** "Components Useful for Attackers"

**Description:**
Scores deployments based on the presence of components in images that are commonly used by attackers for post-exploitation activities.

**Risky Components List:**
- `apk`, `apt`, `bash`, `curl`, `dnf`, `netcat`, `nmap`, `rpm`, `sh`, `tcsh`, `telnet`, `wget`, `yum`

**Calculation:**
- Count how many risky components are present in the image
- If count is `0`, return `nil` (no contribution)
- Linear interpolation from count `0` to `10`:
  ```
  score = 1.0 + (count / 10) × 0.5
  ```
- Cap at maximum of `1.5`

**Formula:**
```
If count == 0:
    return nil (no risk)
If count >= 10:
    score = 1.5
Else:
    score = 1.0 + (count / 10) × 0.5
```

**Factors:**
- Lists the risky components found (e.g., "Image 'nginx:latest' contains components useful for attackers: bash, curl, wget")

**Rationale:**
These components are commonly used in attack chains after initial compromise. While their presence alone doesn't indicate compromise, they increase the potential impact and ease of exploitation if a vulnerability is found.

**Note:** For deployments with multiple images, the maximum score across all images is used.

---

### 7. Number of Components in Image

**Maximum Score:** 1.5  
**Heading:** "Number of Components in Image"

**Description:**
Scores deployments based on the total number of unique components (packages/libraries) in container images. Images with more components have a larger attack surface.

**Calculation:**
- Count unique components (by name:version) in the image
- If count < `10`, return `nil` (no contribution)
- Linear interpolation from count `10` to `20`:
  ```
  score = 1.0 + ((count - 10) / 10) × 0.5
  ```
- Cap at maximum of `1.5` for counts >= `20`

**Formula:**
```
If count < 10:
    return nil (no risk)
If count >= 20:
    score = 1.5
Else:
    score = 1.0 + ((count - 10) / 10) × 0.5
```

**Factors:**
- Reports the component count (e.g., "Image 'nginx:latest' contains 45 components")

**Rationale:**
More components mean a larger attack surface and more potential vulnerabilities. However, this is a lower-priority factor compared to actual vulnerabilities, hence the lower maximum multiplier.

**Note:** For deployments with multiple images, the maximum score across all images is used.

---

### 8. Image Freshness

**Maximum Score:** 1.5  
**Heading:** "Image Freshness"

**Description:**
Scores deployments based on the age of container images. Older images are more likely to contain outdated packages with known vulnerabilities.

**Calculation:**
- Calculate days since image creation: `daysOld = (current_time - image_created_time) / 24 hours`
- If `daysOld < 90`, return `nil` (no contribution)
- Linear interpolation from `90` days to `270` days:
  ```
  score = 1.0 + ((daysOld - 90) / 180) × 0.5
  ```
- Cap at maximum of `1.5` for ages >= `270` days

**Formula:**
```
If daysOld < 90:
    return nil (no risk)
If daysOld >= 270:
    score = 1.5
Else:
    score = 1.0 + ((daysOld - 90) / 180) × 0.5
```

**Factors:**
- Reports the image age (e.g., "Image 'nginx:latest' is 180 days old")

**Rationale:**
Older images are less likely to have the latest security patches and may contain vulnerabilities that have been discovered and fixed in newer versions. The 90-day threshold ensures that recently updated images aren't penalized.

**Note:** For deployments with multiple images, the maximum score across all images is used.

---

## Score Normalization

All multipliers use a normalization function to map raw scores to a range between `1.0` and their maximum value. The normalization function is:

```go
func NormalizeScore(score, saturation, maxAllowedValue float32) float32 {
    if score > saturation {
        return maxAllowedValue
    }
    return 1.0 + (score / saturation) × (maxAllowedValue - 1.0)
}
```

This creates a linear mapping from `[0, saturation]` to `[1.0, maxAllowedValue]`, with scores above the saturation point capped at the maximum.

## Image Risk Aggregation

For deployments with multiple container images, image-based multipliers (Vulnerabilities, Risky Components, Component Count, Image Age) use the **maximum score** across all images rather than averaging or summing. This ensures that a single high-risk image doesn't get diluted by lower-risk images.

## Example Calculation

Consider a deployment with:
- 2 HIGH severity policy violations
- 1 suspicious process execution
- Image with 20 CRITICAL vulnerabilities
- Privileged container with secrets mounted
- Port 8080 exposed externally
- Image contains 5 risky components and 15 total components
- Image is 200 days old

**Calculation:**
```
Starting score = 1.0

Policy Violations: severitySum = 9 + 9 = 18
  → score = 1.0 + (18/50) × 3.0 = 2.08
  → 1.0 × 2.08 = 2.08

Process Baselines: score = ~2.0 (after discount)
  → normalized = 1.0 + (2.0/10) × 3.0 = 1.6
  → 2.08 × 1.6 = 3.328

Image Vulnerabilities: Assume vulnSum = 150 (exceeds saturation)
  → score = 4.0
  → 3.328 × 4.0 = 13.312

Service Config: overallScore = 1 (secrets)
  → Then privileged multiplies: overallScore × 2 = 1 × 2 = 2
  → normalized = 1.0 + (2/8) × 1.0 = 1.25
  → 13.312 × 1.25 = 16.64

Reachability: reachabilitySum = 3 (EXTERNAL)
  → normalized = 1.0 + (3/10) × 1.0 = 1.3
  → 16.64 × 1.3 = 21.632

Risky Components: count = 5
  → score = 1.0 + (5/10) × 0.5 = 1.25
  → 21.632 × 1.25 = 27.04

Component Count: count = 15
  → score = 1.0 + ((15-10)/10) × 0.5 = 1.25
  → 27.04 × 1.25 = 33.8

Image Age: daysOld = 200
  → score = 1.0 + ((200-90)/180) × 0.5 = 1.306
  → 33.8 × 1.306 = 44.14

Final Risk Score = 44.14
```

## Configuration Considerations

The current implementation uses hardcoded values for:
- Saturation points (e.g., 50 for policy violations, 100 for vulnerabilities)
- Maximum scores (e.g., 4.0 for high-impact multipliers, 1.5 for lower-impact)
- Thresholds (e.g., 90 days for image age, 10 components for risky components)
- Severity mappings (e.g., CVSSv3 CRITICAL → 9.5)

To make this configurable for customers, consider exposing:
1. **Multiplier weights**: Allow customers to adjust the maximum score for each multiplier
2. **Saturation points**: Allow customers to adjust when multipliers reach their maximum
3. **Thresholds**: Allow customers to configure when factors start contributing (e.g., image age threshold)
4. **Multiplier enablement**: Allow customers to enable/disable specific multipliers
5. **Severity mappings**: Allow customers to customize how severity levels map to numeric scores

## Why Multiplicative Model?

The multiplicative model ensures that:
1. **Multiple risk factors compound**: A deployment with both vulnerabilities and configuration issues is more risky than one with just one factor
2. **No single factor dominates**: Even with high-impact multipliers capped at 4.0, other factors still contribute
3. **Risk scales appropriately**: As more issues are found, risk grows exponentially, reflecting real-world security concerns where multiple vulnerabilities often enable attack chains

## References

- Main deployment scorer: `central/risk/scorer/deployment/scorer.go`
- Multiplier implementations: `central/risk/multipliers/deployment/`
- Image multipliers: `central/risk/multipliers/image/`
- Vulnerability processing: `central/risk/scorer/vulns/component.go`
- Score normalization: `central/risk/multipliers/utils.go`

