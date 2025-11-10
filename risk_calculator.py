"""Risk calculation engine implementing all multipliers."""

from typing import Dict, Any, List, Optional
from datetime import datetime, timezone
import math


class RiskCalculator:
    """Calculates deployment risk scores based on configuration."""

    def __init__(self, config):
        """Initialize with risk configuration."""
        self.config = config

    def normalize_score(
        self, score: float, saturation: float, max_value: float
    ) -> float:
        """
        Normalize a score to the range [1.0, max_value].

        Args:
            score: Raw score value
            saturation: Saturation point (score at which max_value is reached)
            max_value: Maximum normalized value

        Returns:
            Normalized score between 1.0 and max_value
        """
        if score > saturation:
            return max_value
        if saturation <= 0:
            return 1.0
        return 1.0 + (score / saturation) * (max_value - 1.0)

    def calculate_policy_violations(
        self, deployment: Dict[str, Any], risk_data: Optional[Dict[str, Any]] = None
    ) -> Optional[Dict[str, Any]]:
        """Calculate policy violations multiplier."""
        if not self.config.is_multiplier_enabled("policy_violations"):
            return None

        multiplier_config = self.config.get_multiplier_config("policy_violations")
        weight = self.config.get_multiplier_weight("policy_violations", 4.0)
        saturation = self.config.get_multiplier_saturation("policy_violations", 50.0)

        # Get severity weights from config
        severity_weights = multiplier_config.get("severity_weights", {
            "LOW": 1.0,
            "MEDIUM": 4.0,
            "HIGH": 9.0,
            "CRITICAL": 16.0,
        })

        # Extract policy violations from risk data
        severity_sum = 0.0
        factors = []

        if risk_data and "risk" in risk_data and risk_data["risk"]:
            risk = risk_data["risk"]
            results = risk.get("results", [])
            for result in results:
                if result.get("name") == "Policy Violations":
                    result_factors = result.get("factors", [])
                    for factor in result_factors:
                        message = factor.get("message", "")
                        # Parse severity from message like "Policy Name (severity: High)"
                        if "(severity:" in message:
                            severity_str = message.split("(severity:")[-1].split(")")[0].strip()
                            severity_key = severity_str.upper()
                            if severity_key in severity_weights:
                                severity_sum += severity_weights[severity_key]
                                factors.append(message)

        if severity_sum == 0:
            return None

        score = self.normalize_score(severity_sum, saturation, weight)

        return {
            "name": "Policy Violations",
            "score": score,
            "factors": factors,
            "weight": weight,  # Store max weight for breakdown
            "raw_score": severity_sum,  # Store raw score before normalization
        }

    def calculate_process_baselines(
        self, deployment: Dict[str, Any], risk_data: Optional[Dict[str, Any]] = None
    ) -> Optional[Dict[str, Any]]:
        """Calculate suspicious process executions multiplier."""
        if not self.config.is_multiplier_enabled("process_baselines"):
            return None

        multiplier_config = self.config.get_multiplier_config("process_baselines")
        weight = self.config.get_multiplier_weight("process_baselines", 4.0)
        saturation = self.config.get_multiplier_saturation("process_baselines", 10.0)
        discount_factor = multiplier_config.get("discount_factor", 0.9)
        initial_increment = multiplier_config.get("initial_increment", 2.0)

        # Extract process baseline violations from risk data
        factors = []
        current_score = 0.0
        next_increment = initial_increment

        if risk_data and "risk" in risk_data and risk_data["risk"]:
            risk = risk_data["risk"]
            results = risk.get("results", [])
            for result in results:
                if result.get("name") == "Suspicious Process Executions":
                    result_factors = result.get("factors", [])
                    for factor in result_factors:
                        current_score += next_increment
                        next_increment *= discount_factor
                        factors.append(factor.get("message", ""))

        if len(factors) == 0:
            return None

        score = self.normalize_score(current_score, saturation, weight)

        return {
            "name": "Suspicious Process Executions",
            "score": score,
            "factors": factors,
            "weight": weight,
        }

    def calculate_image_vulnerabilities(
        self, deployment: Dict[str, Any], risk_data: Optional[Dict[str, Any]] = None
    ) -> Optional[Dict[str, Any]]:
        """Calculate image vulnerabilities multiplier."""
        if not self.config.is_multiplier_enabled("image_vulnerabilities"):
            return None

        multiplier_config = self.config.get_multiplier_config("image_vulnerabilities")
        weight = self.config.get_multiplier_weight("image_vulnerabilities", 4.0)
        saturation = self.config.get_multiplier_saturation("image_vulnerabilities", 100.0)
        contribution_divisor = multiplier_config.get("contribution_divisor", 10.0)

        # Extract vulnerability information from risk data
        vuln_sum = 0.0
        factors = []
        num_cves = 0
        min_severity = None
        max_severity = None

        if risk_data and "risk" in risk_data and risk_data["risk"]:
            risk = risk_data["risk"]
            results = risk.get("results", [])
            for result in results:
                if result.get("name") == "Image Vulnerabilities":
                    result_factors = result.get("factors", [])
                    for factor in result_factors:
                        message = factor.get("message", "")
                        # Parse message like "Image 'nginx:latest' contains 15 CVEs with severities ranging between Low and Critical"
                        if "contains" in message and "CVEs" in message:
                            # Extract CVE count and severity range
                            try:
                                parts = message.split("contains")[1].split("CVEs")[0].strip()
                                num_cves = int(parts)
                                if "ranging between" in message:
                                    severity_parts = message.split("ranging between")[1].split("and")
                                    if len(severity_parts) == 2:
                                        min_severity = severity_parts[0].strip()
                                        max_severity = severity_parts[1].strip()
                            except (ValueError, IndexError):
                                pass
                            factors.append(message)

                    # If we have image scan data, calculate from actual vulnerabilities
                    deployment_data = deployment if isinstance(deployment, dict) else risk_data.get("deployment", {})
                    containers = deployment_data.get("containers", [])
                    for container in containers:
                        image = container.get("image", {})
                        scan = image.get("scan", {})
                        components = scan.get("components", [])
                        for component in components:
                            vulns = component.get("vulns", [])
                            for vuln in vulns:
                                if vuln.get("severity") == "UNKNOWN_VULNERABILITY_SEVERITY":
                                    continue
                                # Get CVSS score
                                cvss = vuln.get("cvss", 0.0)
                                if cvss > 0:
                                    # Contribution: (cvss²) / 10
                                    vuln_sum += (cvss * cvss) / contribution_divisor
                                    num_cves += 1

        if vuln_sum == 0 and num_cves == 0:
            return None

        score = self.normalize_score(vuln_sum, saturation, weight)

        return {
            "name": "Image Vulnerabilities",
            "score": score,
            "factors": factors if factors else [f"Found {num_cves} CVEs in images"],
            "weight": weight,
        }

    def calculate_service_config(
        self, deployment: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Calculate service configuration multiplier."""
        if not self.config.is_multiplier_enabled("service_config"):
            return None

        multiplier_config = self.config.get_multiplier_config("service_config")
        weight = self.config.get_multiplier_weight("service_config", 2.0)
        saturation = self.config.get_multiplier_saturation("service_config", 8.0)
        factors_config = multiplier_config.get("factors", {})

        overall_score = 0.0
        factors = []

        containers = deployment.get("containers", [])

        # Check for read-write volumes
        if factors_config.get("read_write_volumes", {}).get("enabled", True):
            volume_names = []
            for container in containers:
                volumes = container.get("volumes", [])
                for volume in volumes:
                    if not volume.get("readOnly", False):
                        volume_names.append(volume.get("name", ""))
            if volume_names:
                overall_score += factors_config.get("read_write_volumes", {}).get("weight", 1.0)
                factors.append(f"Volumes {', '.join(volume_names)} were mounted RW")

        # Check for secrets
        if factors_config.get("secrets", {}).get("enabled", True):
            secrets = []
            for container in containers:
                container_secrets = container.get("secrets", [])
                for secret in container_secrets:
                    secrets.append(secret.get("name", ""))
            if secrets:
                overall_score += factors_config.get("secrets", {}).get("weight", 1.0)
                factors.append(f"Secrets {', '.join(secrets)} are used inside the deployment")

        # Check for capabilities
        if factors_config.get("capabilities_added", {}).get("enabled", True):
            risky_caps = factors_config.get("capabilities_added", {}).get("risky_capabilities", [
                "ALL", "SYS_ADMIN", "NET_ADMIN", "SYS_MODULE"
            ])
            caps_added = set()
            for container in containers:
                security_context = container.get("securityContext", {})
                add_caps = security_context.get("addCapabilities", [])
                for cap in add_caps:
                    if cap.upper() in [c.upper() for c in risky_caps]:
                        caps_added.add(cap)
            if caps_added:
                overall_score += factors_config.get("capabilities_added", {}).get("weight", 1.0)
                factors.append(f"Capabilities {', '.join(caps_added)} were added")

        # Check for no capabilities dropped
        if factors_config.get("no_capabilities_dropped", {}).get("enabled", True):
            has_dropped = False
            for container in containers:
                security_context = container.get("securityContext", {})
                if security_context.get("dropCapabilities"):
                    has_dropped = True
                    break
            if not has_dropped:
                overall_score += factors_config.get("no_capabilities_dropped", {}).get("weight", 1.0)
                factors.append("No capabilities were dropped")

        # Check for privileged containers
        if factors_config.get("privileged_container", {}).get("enabled", True):
            privileged_multiplier = factors_config.get("privileged_container", {}).get("multiplier", 2.0)
            for container in containers:
                security_context = container.get("securityContext", {})
                if security_context.get("privileged", False):
                    overall_score *= privileged_multiplier
                    factors.append(f"Container {container.get('name', '')} in the deployment is privileged")
                    break

        if len(factors) == 0:
            return None

        score = self.normalize_score(overall_score, saturation, weight)

        return {
            "name": "Service Configuration",
            "score": score,
            "factors": factors,
            "weight": weight,
        }

    def calculate_service_reachability(
        self, deployment: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Calculate service reachability multiplier."""
        if not self.config.is_multiplier_enabled("service_reachability"):
            return None

        multiplier_config = self.config.get_multiplier_config("service_reachability")
        weight = self.config.get_multiplier_weight("service_reachability", 2.0)
        saturation = self.config.get_multiplier_saturation("service_reachability", 10.0)
        exposure_weights = multiplier_config.get("exposure_weights", {
            "INTERNAL": 1.0,
            "NODE": 2.0,
            "HOST": 2.0,
            "EXTERNAL": 3.0,
            "ROUTE": 3.0,
        })

        score = 0.0
        factors = []

        ports = deployment.get("ports", [])
        for port in ports:
            exposure = port.get("exposure", "UNSET")
            exposure_str = str(exposure).split("_")[-1] if "_" in str(exposure) else str(exposure)
            exposure_value = exposure_weights.get(exposure_str, 0.0)
            if exposure_value > 0:
                score += exposure_value
                container_port = port.get("containerPort", 0)
                exposure_desc = {
                    "INTERNAL": "in the cluster",
                    "HOST": "on every node running the deployment",
                    "NODE": "on node interfaces",
                    "EXTERNAL": "to external clients",
                    "ROUTE": "to external clients",
                }.get(exposure_str, "in an unknown manner")
                factors.append(f"Port {container_port} is exposed {exposure_desc}")

        if score == 0:
            return None

        normalized_score = self.normalize_score(score, saturation, weight)

        return {
            "name": "Service Reachability",
            "score": normalized_score,
            "factors": factors,
            "weight": weight,
        }

    def calculate_risky_components(
        self, deployment: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Calculate risky components multiplier."""
        if not self.config.is_multiplier_enabled("risky_components"):
            return None

        multiplier_config = self.config.get_multiplier_config("risky_components")
        weight = self.config.get_multiplier_weight("risky_components", 1.5)
        floor = multiplier_config.get("floor", 0)
        ceiling = multiplier_config.get("ceiling", 10)
        component_list = multiplier_config.get("component_list", [
            "apk", "apt", "bash", "curl", "dnf", "netcat", "nmap",
            "rpm", "sh", "tcsh", "telnet", "wget", "yum"
        ])
        custom_components = multiplier_config.get("custom_components", [])
        all_risky_components = set(component_list + custom_components)

        # Find risky components in images
        present_components = set()
        containers = deployment.get("containers", [])
        for container in containers:
            image = container.get("image", {})
            scan = image.get("scan", {})
            components = scan.get("components", [])
            for component in components:
                component_name = component.get("name", "").lower()
                present_components.add(component_name)

        risky_set = all_risky_components.intersection(present_components)

        if len(risky_set) == 0:
            return None

        count = len(risky_set)
        # Linear increase from floor to ceiling
        if count >= ceiling:
            score = weight
        else:
            score = 1.0 + (count - floor) / (ceiling - floor) * (weight - 1.0)

        factors = [f"Image contains components useful for attackers: {', '.join(sorted(risky_set))}"]

        return {
            "name": "Components Useful for Attackers",
            "score": score,
            "factors": factors,
            "weight": weight,
        }

    def calculate_component_count(
        self, deployment: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Calculate component count multiplier."""
        if not self.config.is_multiplier_enabled("component_count"):
            return None

        multiplier_config = self.config.get_multiplier_config("component_count")
        weight = self.config.get_multiplier_weight("component_count", 1.5)
        floor = multiplier_config.get("floor", 10)
        ceiling = multiplier_config.get("ceiling", 20)

        # Count unique components across all images
        components = set()
        containers = deployment.get("containers", [])
        for container in containers:
            image = container.get("image", {})
            scan = image.get("scan", {})
            image_components = scan.get("components", [])
            for component in image_components:
                component_key = f"{component.get('name', '')}:{component.get('version', '')}"
                components.add(component_key)

        count = len(components)

        if count < floor:
            return None

        # Linear increase from floor to ceiling
        if count >= ceiling:
            score = weight
        else:
            score = 1.0 + (count - floor) / (ceiling - floor) * (weight - 1.0)

        factors = [f"Image contains {count} components"]

        return {
            "name": "Number of Components in Image",
            "score": score,
            "factors": factors,
            "weight": weight,
        }

    def calculate_image_age(
        self, deployment: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Calculate image age multiplier."""
        if not self.config.is_multiplier_enabled("image_age"):
            return None

        multiplier_config = self.config.get_multiplier_config("image_age")
        weight = self.config.get_multiplier_weight("image_age", 1.5)
        floor_days = multiplier_config.get("floor_days", 90)
        ceiling_days = multiplier_config.get("ceiling_days", 270)

        # Get oldest image creation time
        oldest_date = None
        containers = deployment.get("containers", [])
        for container in containers:
            image = container.get("image", {})
            metadata = image.get("metadata", {})
            v1 = metadata.get("v1", {})
            created = v1.get("created")
            if created:
                # Parse timestamp (assuming ISO format or seconds since epoch)
                try:
                    if isinstance(created, str):
                        # Try ISO format
                        created_dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
                    else:
                        # Assume seconds since epoch
                        created_dt = datetime.fromtimestamp(created, tz=timezone.utc)
                    if oldest_date is None or created_dt < oldest_date:
                        oldest_date = created_dt
                except (ValueError, TypeError):
                    continue

        if oldest_date is None:
            return None

        # Calculate days since creation
        now = datetime.now(timezone.utc)
        days_old = (now - oldest_date).days

        if days_old < floor_days:
            return None

        # Linear increase from floor_days to ceiling_days
        if days_old >= ceiling_days:
            score = weight
        else:
            score = 1.0 + (days_old - floor_days) / (ceiling_days - floor_days) * (weight - 1.0)

        factors = [f"Image is {days_old} days old"]

        return {
            "name": "Image Freshness",
            "score": score,
            "factors": factors,
            "weight": weight,
        }

    def calculate_risk(
        self, deployment: Dict[str, Any], risk_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Calculate overall risk score for a deployment.

        Args:
            deployment: Deployment dictionary
            risk_data: Optional risk data from API (contains policy violations, etc.)

        Returns:
            Dictionary with risk score and breakdown
        """
        if risk_data is None:
            risk_data = {"deployment": deployment, "risk": None}

        deployment_data = deployment if isinstance(deployment, dict) else risk_data.get("deployment", {})

        # Calculate all multipliers
        multipliers = []

        # Policy violations
        result = self.calculate_policy_violations(deployment_data, risk_data)
        if result:
            multipliers.append(result)

        # Process baselines
        result = self.calculate_process_baselines(deployment_data, risk_data)
        if result:
            multipliers.append(result)

        # Image vulnerabilities
        result = self.calculate_image_vulnerabilities(deployment_data, risk_data)
        if result:
            multipliers.append(result)

        # Service configuration
        result = self.calculate_service_config(deployment_data)
        if result:
            multipliers.append(result)

        # Service reachability
        result = self.calculate_service_reachability(deployment_data)
        if result:
            multipliers.append(result)

        # Risky components
        result = self.calculate_risky_components(deployment_data)
        if result:
            multipliers.append(result)

        # Component count
        result = self.calculate_component_count(deployment_data)
        if result:
            multipliers.append(result)

        # Image age
        result = self.calculate_image_age(deployment_data)
        if result:
            multipliers.append(result)

        # Calculate overall score (multiplicative)
        overall_score = 1.0
        for mult in multipliers:
            overall_score *= mult["score"]

        # Apply global min/max if configured
        min_score = self.config.get_global("min_score", 1.0)
        max_score = self.config.get_global("max_score")
        if max_score:
            overall_score = min(overall_score, max_score)
        overall_score = max(overall_score, min_score)

        # Round to configured precision
        precision = self.config.get_global("score_precision", 2)
        overall_score = round(overall_score, precision)

        return {
            "score": overall_score,
            "multipliers": multipliers,
            "deployment_id": deployment_data.get("id"),
            "deployment_name": deployment_data.get("name"),
            "namespace": deployment_data.get("namespace"),
            "cluster_id": deployment_data.get("clusterId"),
            "cluster_name": deployment_data.get("clusterName", ""),
        }

