# Risk Configuration Specification

## Overview

This document specifies the configuration schema for customizing StackRox deployment risk calculation. The configuration allows customers to adjust weights, thresholds, saturation points, and enable/disable specific risk multipliers.

## Configuration File Format

The risk configuration is stored in YAML format and can be loaded from:
- File: `config/baseline.yaml` (default)
- Environment variable: `ROX_RISK_CONFIG_PATH` (overrides default path)
- API endpoint: `/v1/risk/config` (for runtime updates)

## Configuration Schema

```yaml
# Risk Calculation Configuration
# Version: 1.0
version: "1.0"

# Global settings
global:
  # Enable or disable risk calculation entirely
  enabled: true
  
  # Default scoring model (multiplicative or hybrid)
  scoring_model: "multiplicative"  # Options: "multiplicative", "hybrid", "additive"
  
  # Minimum risk score (baseline)
  min_score: 1.0
  
  # Maximum risk score (cap)
  max_score: null  # null = no cap, or specify a number like 1000.0
  
  # Score rounding precision
  score_precision: 2  # Number of decimal places

# Multiplier configuration
multipliers:
  # Policy Violations multiplier
  policy_violations:
    enabled: true
    weight: 4.0  # Maximum multiplier value
    saturation: 50.0  # Saturation point for normalization
    severity_weights:
      LOW: 1.0  # severity² = 1² = 1
      MEDIUM: 4.0  # severity² = 2² = 4
      HIGH: 9.0  # severity² = 3² = 9
      CRITICAL: 16.0  # severity² = 4² = 16
    custom_severity_weights: {}  # Override specific severity mappings

  # Suspicious Process Executions multiplier
  process_baselines:
    enabled: true
    weight: 4.0
    saturation: 10.0
    discount_factor: 0.9  # Increment reduction factor
    initial_increment: 2.0  # Initial increment (saturation / 5)

  # Image Vulnerabilities multiplier
  image_vulnerabilities:
    enabled: true
    weight: 4.0
    saturation: 100.0
    # CVSS version-specific scoring
    cvss_scoring:
      v2:
        LOW: 2.0
        MODERATE: 5.5
        IMPORTANT: 8.5
      v3:
        LOW: 2.0
        MODERATE: 5.5
        IMPORTANT: 8.0
        CRITICAL: 9.5
    # Vulnerability contribution formula: (severity_score²) / divisor
    contribution_divisor: 10.0
    # Consider only vulnerabilities with CVSS >= threshold
    min_cvss_threshold: 0.0
    # Enhance with exploitability data
    exploitability_enhancement:
      enabled: false
      public_exploit_multiplier: 1.5
      active_exploitation_multiplier: 2.0
      poc_available_multiplier: 1.2

  # Service Configuration multiplier
  service_config:
    enabled: true
    weight: 2.0
    saturation: 8.0
    factors:
      read_write_volumes:
        enabled: true
        weight: 1.0
      secrets:
        enabled: true
        weight: 1.0
      capabilities_added:
        enabled: true
        weight: 1.0
        # List of risky capabilities
        risky_capabilities:
          - "ALL"
          - "SYS_ADMIN"
          - "NET_ADMIN"
          - "SYS_MODULE"
      no_capabilities_dropped:
        enabled: true
        weight: 1.0
      privileged_container:
        enabled: true
        multiplier: 2.0  # Multiplies entire service_config score

  # Service Reachability multiplier
  service_reachability:
    enabled: true
    weight: 2.0
    saturation: 10.0
    exposure_weights:
      INTERNAL: 1.0
      NODE: 2.0
      HOST: 2.0
      EXTERNAL: 3.0
      ROUTE: 3.0

  # Components Useful for Attackers multiplier
  risky_components:
    enabled: true
    weight: 1.5
    saturation: null  # Not used (direct calculation)
    floor: 0  # Minimum count to start scoring
    ceiling: 10  # Maximum count for full weight
    # List of risky components
    component_list:
      - "apk"
      - "apt"
      - "bash"
      - "curl"
      - "dnf"
      - "netcat"
      - "nmap"
      - "rpm"
      - "sh"
      - "tcsh"
      - "telnet"
      - "wget"
      - "yum"
    # Custom risky components (additions to default list)
    custom_components: []

  # Number of Components in Image multiplier
  component_count:
    enabled: true
    weight: 1.5
    saturation: null  # Not used (direct calculation)
    floor: 10  # Minimum count to start scoring
    ceiling: 20  # Maximum count for full weight

  # Image Freshness multiplier
  image_age:
    enabled: true
    weight: 1.5
    saturation: null  # Not used (direct calculation)
    # Days before penalizing
    floor_days: 90
    # Days for maximum penalty
    ceiling_days: 270

# Image risk aggregation strategy
image_aggregation:
  # Strategy: "max", "average", "weighted_average", "sum"
  strategy: "max"
  # For weighted_average, weight by image usage count
  weight_by_usage: false

# Optional: Advanced multipliers (future enhancements)
advanced_multipliers:
  # RBAC and Access Control
  rbac:
    enabled: false
    weight: 2.0
    saturation: 10.0
    factors:
      cluster_admin_usage:
        enabled: true
        weight: 3.0
      excessive_permissions:
        enabled: true
        weight: 2.0
      unused_service_accounts:
        enabled: true
        weight: 1.0

  # Network Policies
  network_policies:
    enabled: false
    weight: 1.8
    saturation: 5.0
    factors:
      no_network_policies:
        enabled: true
        weight: 2.0
      partial_coverage:
        enabled: true
        weight: 1.5
      default_deny:
        enabled: true
        weight: 0.8  # Reduces risk (good practice)

  # Threat Intelligence
  threat_intelligence:
    enabled: false
    weight: 3.5
    saturation: 20.0
    # Threat intelligence feed configuration
    feeds:
      - name: "stackrox"
        enabled: true
        weight: 1.0
      - name: "custom"
        enabled: false
        weight: 1.0
        url: ""
        api_key: ""  # Encrypted in storage

  # Business Criticality
  business_criticality:
    enabled: false
    weight: 1.5
    # This adjusts final score rather than multiplies
    adjustment_mode: "multiplier"  # Options: "multiplier", "additive", "final_adjustment"
    levels:
      development: 0.8
      test: 0.8
      staging: 0.9
      internal: 1.0
      customer_facing: 1.3
      critical_revenue: 1.5

# Validation and constraints
validation:
  # Ensure weights are within valid range
  min_weight: 0.1
  max_weight: 10.0
  # Ensure saturation points are positive
  min_saturation: 0.1
  # Ensure thresholds are non-negative
  min_threshold: 0

# Per-cluster or per-namespace overrides
overrides:
  # Cluster-specific overrides
  clusters:
    - cluster_id: "cluster-123"
      multipliers:
        image_vulnerabilities:
          weight: 3.0  # Lower weight for this cluster
        business_criticality:
          levels:
            production: 1.8  # Higher for production
  
  # Namespace-specific overrides
  namespaces:
    - namespace: "kube-system"
      multipliers:
        service_config:
          enabled: false  # Disable for system namespaces
        image_age:
          enabled: false

# Migration and compatibility
compatibility:
  # Default configuration version (for migrations)
  default_version: "1.0"
  # Enable automatic migration from old configs
  auto_migrate: true
  # Preserve old behavior if config parsing fails
  fallback_to_defaults: true
```

## Example Configuration File

See `config/baseline.yaml` for a complete example configuration file.

## Configuration Validation

### Required Fields
- `version`: Configuration schema version
- `global.enabled`: Boolean to enable/disable risk calculation
- `multipliers`: At least one multiplier must be enabled

### Validation Rules
1. **Weight Ranges**: All weights must be between `validation.min_weight` and `validation.max_weight`
2. **Saturation Points**: Must be positive and >= `validation.min_saturation`
3. **Thresholds**: Must be non-negative
4. **Multiplier Dependency**: Image multipliers require `image_vulnerabilities` or related image data
5. **Circular References**: Overrides cannot create circular dependencies

### Type Constraints
- Weights: `float32` (0.1 to 10.0)
- Saturation: `float32` (> 0.1)
- Thresholds: `int` or `float32` (>= 0)
- Enabled flags: `bool`
- Lists: `[]string` or `[]int`

## Configuration API

### REST Endpoints

#### GET /v1/risk/config
Retrieve current risk configuration.

**Response:**
```json
{
  "config": { /* configuration object */ },
  "version": "1.0",
  "last_updated": "2024-01-15T10:30:00Z"
}
```

#### PUT /v1/risk/config
Update risk configuration.

**Request Body:**
```json
{
  "config": { /* configuration object */ },
  "validate": true
}
```

**Response:**
```json
{
  "success": true,
  "warnings": ["Some multiplier weights were adjusted"],
  "errors": []
}
```

#### POST /v1/risk/config/validate
Validate configuration without applying.

**Request Body:**
```json
{
  "config": { /* configuration object */ }
}
```

**Response:**
```json
{
  "valid": true,
  "errors": [],
  "warnings": []
}
```

#### GET /v1/risk/config/defaults
Get default configuration.

**Response:**
```json
{
  "config": { /* default configuration */ },
  "version": "1.0"
}
```

### Configuration Storage

- **Format**: YAML file stored in database or filesystem
- **Encryption**: Sensitive fields (API keys, tokens) encrypted at rest
- **Versioning**: Configuration changes tracked with version history
- **Backup**: Automatic backup before updates

## Configuration Application

### Load Order
1. Default configuration (built-in)
2. File-based configuration (if exists)
3. Database-stored configuration (if exists, overrides file)
4. Environment variable overrides (specific fields only)
5. Runtime API updates (temporary, until restart)

### Hot Reload
- Configuration changes can be applied without restart
- Risk recalculation triggered automatically on config update
- Deployments re-scored in background job

### Configuration Precedence
1. Runtime API updates (highest priority)
2. Database configuration
3. File configuration
4. Environment variables
5. Default configuration (lowest priority)

## Migration and Compatibility

### Version Migration
- Configuration files include version field
- Automatic migration from older versions
- Backward compatibility maintained for 2 major versions

### Default Behavior
- If configuration is invalid or missing, use defaults
- Log warnings for invalid configuration values
- Continue operation with partial configuration

## Security Considerations

### Access Control
- Configuration read: Requires `Risk:Read` permission
- Configuration write: Requires `Risk:Write` permission
- Admin-only: Sensitive fields (API keys, custom feeds)

### Encryption
- Sensitive fields encrypted at rest
- API keys stored with encryption
- Configuration in transit over TLS

### Audit Logging
- All configuration changes logged
- Includes: user, timestamp, changes, validation results
- Log retention: 90 days (configurable)

## Performance Considerations

### Configuration Caching
- Configuration cached in memory
- Cache invalidation on updates
- TTL: 5 minutes (configurable)

### Impact on Risk Calculation
- Configuration changes require full recalculation
- Background job processes updates
- Prioritized by deployment risk score (high-risk first)

## Testing Configuration

### Unit Tests
- Configuration parsing and validation
- Default value application
- Override resolution
- Migration logic

### Integration Tests
- Configuration API endpoints
- Hot reload functionality
- Risk recalculation on config change
- Multi-tenant configuration isolation

### Example Test Configurations
See `risk-config-examples/` directory for:
- Minimal configuration
- Maximum security configuration
- Development-friendly configuration
- Compliance-focused configuration

## Troubleshooting

### Common Issues

1. **Configuration not applying**
   - Check file permissions
   - Verify YAML syntax
   - Check validation errors in logs

2. **Risk scores not changing**
   - Verify multipliers are enabled
   - Check weight adjustments
   - Ensure hot reload is working

3. **Performance degradation**
   - Review saturation points
   - Check for excessive overrides
   - Verify configuration caching

### Debug Mode
Enable debug logging:
```yaml
global:
  debug: true
  log_level: "debug"
```

## Future Enhancements

### Planned Features
1. **Configuration Templates**: Pre-built configs for common use cases
2. **A/B Testing**: Compare scoring models
3. **Configuration Analytics**: Track config effectiveness
4. **Visual Configuration UI**: Web-based configuration editor
5. **Configuration Recommendations**: ML-based optimization suggestions

### Extension Points
- Custom multiplier plugins
- External scoring service integration
- Configuration import/export
- Configuration version control integration

