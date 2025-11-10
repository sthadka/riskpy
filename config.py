"""Configuration loader for risk calculation."""

import yaml
import os
from typing import Dict, Any, Optional
from pathlib import Path


class RiskConfig:
    """Risk calculation configuration."""

    def __init__(self, config_dict: Dict[str, Any]):
        """Initialize configuration from a dictionary."""
        self.config = config_dict
        self._validate()

    @classmethod
    def from_file(cls, config_path: Optional[str] = None) -> "RiskConfig":
        """
        Load configuration from a YAML file.

        Args:
            config_path: Path to config file. If None, looks for baseline.yaml
                       in config directory.

        Returns:
            RiskConfig instance
        """
        if config_path is None:
            # Try config directory in current directory first
            current_dir = Path.cwd() / "config" / "baseline.yaml"
            if current_dir.exists():
                config_path = str(current_dir)
            else:
                # Try config directory relative to this file
                riskpy_dir = Path(__file__).parent / "config" / "baseline.yaml"
                if riskpy_dir.exists():
                    config_path = str(riskpy_dir)
                else:
                    raise FileNotFoundError(
                        "config/baseline.yaml not found. Please specify config_path."
                    )

        with open(config_path, "r") as f:
            config_dict = yaml.safe_load(f)

        return cls(config_dict)

    def _validate(self):
        """Validate configuration structure."""
        if "multipliers" not in self.config:
            raise ValueError("Configuration must contain 'multipliers' section")

    def get_global(self, key: str, default: Any = None) -> Any:
        """Get a global configuration value."""
        return self.config.get("global", {}).get(key, default)

    def get_multiplier_config(self, multiplier_name: str) -> Dict[str, Any]:
        """Get configuration for a specific multiplier."""
        multipliers = self.config.get("multipliers", {})
        return multipliers.get(multiplier_name, {})

    def is_multiplier_enabled(self, multiplier_name: str) -> bool:
        """Check if a multiplier is enabled."""
        config = self.get_multiplier_config(multiplier_name)
        return config.get("enabled", True)

    def get_multiplier_weight(self, multiplier_name: str, default: float = 1.0) -> float:
        """Get the weight (max score) for a multiplier."""
        config = self.get_multiplier_config(multiplier_name)
        return config.get("weight", default)

    def get_multiplier_saturation(self, multiplier_name: str, default: float = 100.0) -> Optional[float]:
        """Get the saturation point for a multiplier."""
        config = self.get_multiplier_config(multiplier_name)
        saturation = config.get("saturation")
        return saturation if saturation is not None else default

    def get_image_aggregation_strategy(self) -> str:
        """Get image risk aggregation strategy."""
        aggregation = self.config.get("image_aggregation", {})
        return aggregation.get("strategy", "max")

    def get_override_for_cluster(self, cluster_id: str, multiplier_name: str) -> Optional[Dict[str, Any]]:
        """Get override configuration for a specific cluster and multiplier."""
        overrides = self.config.get("overrides", {})
        clusters = overrides.get("clusters", [])
        for cluster in clusters:
            if cluster.get("cluster_id") == cluster_id:
                multipliers = cluster.get("multipliers", {})
                return multipliers.get(multiplier_name)
        return None

    def get_override_for_namespace(self, namespace: str, multiplier_name: str) -> Optional[Dict[str, Any]]:
        """Get override configuration for a specific namespace and multiplier."""
        overrides = self.config.get("overrides", {})
        namespaces = overrides.get("namespaces", [])
        for ns in namespaces:
            if ns.get("namespace") == namespace:
                multipliers = ns.get("multipliers", {})
                return multipliers.get(multiplier_name)
        return None

