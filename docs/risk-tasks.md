# Risk Configuration Implementation Plan

## Overview

This document provides a granular, step-by-step implementation plan for making StackRox risk calculation configurable. The plan is organized into phases, with each task broken down into actionable items that can be assigned and tracked.

## Implementation Phases

### Phase 1: Foundation and Infrastructure (Weeks 1-2)
### Phase 2: Configuration Schema and Storage (Weeks 3-4)
### Phase 3: Configuration Application and Runtime (Weeks 5-6)
### Phase 4: API and UI Integration (Weeks 7-8)
### Phase 5: Testing and Validation (Weeks 9-10)
### Phase 6: Documentation and Migration (Week 11)

---

## Phase 1: Foundation and Infrastructure

### Task 1.1: Create Configuration Package Structure
**Owner:** Backend Engineer  
**Estimated Time:** 2 days  
**Dependencies:** None

**Subtasks:**
1. Create package `central/risk/config`
2. Create subpackages:
   - `central/risk/config/storage` - Configuration persistence
   - `central/risk/config/validator` - Configuration validation
   - `central/risk/config/loader` - Configuration loading
   - `central/risk/config/migrator` - Configuration migration
3. Add package-level documentation
4. Set up basic test structure

**Acceptance Criteria:**
- [ ] Package structure created
- [ ] All subpackages have placeholder files
- [ ] Package documentation added
- [ ] Test files created with basic structure

**Files to Create:**
- `central/risk/config/config.go`
- `central/risk/config/storage/storage.go`
- `central/risk/config/validator/validator.go`
- `central/risk/config/loader/loader.go`
- `central/risk/config/migrator/migrator.go`

---

### Task 1.2: Define Configuration Data Structures
**Owner:** Backend Engineer  
**Estimated Time:** 3 days  
**Dependencies:** Task 1.1

**Subtasks:**
1. Create Go structs for configuration schema
2. Add JSON/YAML tags for serialization
3. Add validation tags (e.g., `validate:"required,min=0.1"`)
4. Create nested structs for multipliers
5. Add default value constants
6. Add helper methods for accessing configuration

**Acceptance Criteria:**
- [ ] All configuration structs defined
- [ ] Proper serialization tags added
- [ ] Validation tags added
- [ ] Default values defined as constants
- [ ] Helper methods for common access patterns

**Files to Create/Modify:**
- `central/risk/config/config.go` - Main config structs
- `central/risk/config/defaults.go` - Default values

**Code Structure:**
```go
type Config struct {
    Version     string
    Global      GlobalConfig
    Multipliers MultipliersConfig
    // ... other fields
}

type GlobalConfig struct {
    Enabled      bool
    ScoringModel string
    MinScore     float32
    MaxScore     *float32
    // ...
}
```

---

### Task 1.3: Create Configuration Defaults
**Owner:** Backend Engineer  
**Estimated Time:** 2 days  
**Dependencies:** Task 1.2

**Subtasks:**
1. Extract current hardcoded values to constants
2. Create `GetDefaultConfig()` function
3. Ensure defaults match current behavior
4. Add unit tests for default values
5. Document default behavior

**Acceptance Criteria:**
- [ ] Default config matches current behavior
- [ ] All multipliers have default values
- [ ] Unit tests verify defaults
- [ ] Documentation updated

**Files to Create/Modify:**
- `central/risk/config/defaults.go`
- `central/risk/config/defaults_test.go`

---

## Phase 2: Configuration Schema and Storage

### Task 2.1: Implement Configuration Validation
**Owner:** Backend Engineer  
**Estimated Time:** 4 days  
**Dependencies:** Task 1.2

**Subtasks:**
1. Implement validation logic for all config fields
2. Add weight range validation (min_weight to max_weight)
3. Add saturation point validation (must be positive)
4. Add threshold validation (non-negative)
5. Add multiplier dependency validation
6. Add circular reference detection
7. Create validation error messages
8. Add unit tests for all validation rules

**Acceptance Criteria:**
- [ ] All validation rules implemented
- [ ] Comprehensive validation error messages
- [ ] Unit tests cover all validation cases
- [ ] Edge cases handled (null, zero, negative values)

**Files to Create/Modify:**
- `central/risk/config/validator/validator.go`
- `central/risk/config/validator/validator_test.go`
- `central/risk/config/validator/errors.go`

**Validation Rules:**
- Weights: 0.1 ≤ weight ≤ 10.0
- Saturation: > 0.1
- Thresholds: ≥ 0
- Enabled flags: boolean
- Required fields: must be present

---

### Task 2.2: Implement Configuration Storage
**Owner:** Backend Engineer  
**Estimated Time:** 5 days  
**Dependencies:** Task 1.2, Task 2.1

**Subtasks:**
1. Design database schema for configuration storage
2. Create protobuf definition for configuration
3. Implement CRUD operations for configuration
4. Add encryption for sensitive fields (API keys)
5. Implement configuration versioning
6. Add audit logging for configuration changes
7. Create migration for existing deployments
8. Add unit tests

**Acceptance Criteria:**
- [ ] Database schema created
- [ ] Protobuf definitions generated
- [ ] CRUD operations implemented
- [ ] Sensitive fields encrypted
- [ ] Version history tracked
- [ ] Audit logs created
- [ ] Unit tests pass

**Files to Create/Modify:**
- `proto/storage/risk_config.proto`
- `central/risk/config/storage/store.go`
- `central/risk/config/storage/store_impl.go`
- `central/risk/config/storage/store_test.go`
- `central/risk/config/storage/postgres/store.go`
- Database migration files

**Database Schema:**
```sql
CREATE TABLE risk_config (
    id UUID PRIMARY KEY,
    version VARCHAR NOT NULL,
    config JSONB NOT NULL,
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP NOT NULL,
    created_by VARCHAR,
    encrypted_fields JSONB  -- For sensitive data
);

CREATE TABLE risk_config_history (
    id UUID PRIMARY KEY,
    config_id UUID REFERENCES risk_config(id),
    version VARCHAR NOT NULL,
    config JSONB NOT NULL,
    changed_at TIMESTAMP NOT NULL,
    changed_by VARCHAR,
    change_reason TEXT
);
```

---

### Task 2.3: Implement Configuration Loader
**Owner:** Backend Engineer  
**Estimated Time:** 3 days  
**Dependencies:** Task 2.1, Task 2.2

**Subtasks:**
1. Implement file-based configuration loading
2. Implement database-based configuration loading
3. Implement environment variable overrides
4. Implement configuration precedence logic
5. Add configuration caching
6. Implement cache invalidation
7. Add error handling and fallback
8. Add unit tests

**Acceptance Criteria:**
- [ ] File loading works
- [ ] Database loading works
- [ ] Environment variable overrides work
- [ ] Precedence order correct
- [ ] Caching implemented
- [ ] Cache invalidation works
- [ ] Fallback to defaults on error

**Files to Create/Modify:**
- `central/risk/config/loader/loader.go`
- `central/risk/config/loader/file.go`
- `central/risk/config/loader/database.go`
- `central/risk/config/loader/env.go`
- `central/risk/config/loader/cache.go`
- `central/risk/config/loader/loader_test.go`

**Load Order:**
1. Defaults
2. File config
3. Database config
4. Environment variables
5. Runtime API updates

---

### Task 2.4: Implement Configuration Migration
**Owner:** Backend Engineer  
**Estimated Time:** 3 days  
**Dependencies:** Task 2.1

**Subtasks:**
1. Design migration framework
2. Implement version detection
3. Create migration from v0 (current hardcoded) to v1.0
4. Implement automatic migration
5. Add migration rollback capability
6. Add migration tests
7. Document migration process

**Acceptance Criteria:**
- [ ] Migration framework implemented
- [ ] Version detection works
- [ ] Migration from v0 to v1.0 works
- [ ] Automatic migration enabled
- [ ] Rollback capability exists
- [ ] Tests cover migration scenarios

**Files to Create/Modify:**
- `central/risk/config/migrator/migrator.go`
- `central/risk/config/migrator/v0_to_v1.go`
- `central/risk/config/migrator/migrator_test.go`

---

## Phase 3: Configuration Application and Runtime

### Task 3.1: Refactor Multipliers to Use Configuration
**Owner:** Backend Engineer (2 engineers)  
**Estimated Time:** 8 days  
**Dependencies:** Task 1.3, Task 2.1

**Subtasks:**
1. Refactor `deployment.NewViolations` to accept config
2. Refactor `deployment.NewProcessBaselines` to accept config
3. Refactor `image.NewVulnerabilities` to accept config
4. Refactor `deployment.NewServiceConfig` to accept config
5. Refactor `deployment.NewReachability` to accept config
6. Refactor `image.NewRiskyComponents` to accept config
7. Refactor `image.NewComponentCount` to accept config
8. Refactor `image.NewImageAge` to accept config
9. Update all multiplier constructors
10. Update scorer to pass config to multipliers
11. Add backward compatibility checks
12. Update all tests

**Acceptance Criteria:**
- [ ] All multipliers accept configuration
- [ ] Default behavior unchanged when using defaults
- [ ] Configuration values properly applied
- [ ] All tests updated and passing
- [ ] Backward compatibility maintained

**Files to Modify:**
- `central/risk/multipliers/deployment/violations.go`
- `central/risk/multipliers/deployment/process_baseline_violations.go`
- `central/risk/multipliers/image/vulnerabilities.go`
- `central/risk/multipliers/deployment/config.go`
- `central/risk/multipliers/deployment/port_exposure.go`
- `central/risk/multipliers/image/risky_component.go`
- `central/risk/multipliers/image/component_count.go`
- `central/risk/multipliers/image/image_age.go`
- `central/risk/scorer/deployment/scorer.go`
- All corresponding test files

**Refactoring Pattern:**
```go
// Before
func NewViolations(searcher getters.AlertSearcher) *ViolationsMultiplier {
    return &ViolationsMultiplier{
        searcher: searcher,
        weight: 4.0,  // hardcoded
        saturation: 50.0,  // hardcoded
    }
}

// After
func NewViolations(searcher getters.AlertSearcher, cfg *config.PolicyViolationsConfig) *ViolationsMultiplier {
    if cfg == nil {
        cfg = config.GetDefaultPolicyViolationsConfig()
    }
    return &ViolationsMultiplier{
        searcher: searcher,
        weight: cfg.Weight,
        saturation: cfg.Saturation,
    }
}
```

---

### Task 3.2: Implement Configuration Manager/Singleton
**Owner:** Backend Engineer  
**Estimated Time:** 3 days  
**Dependencies:** Task 2.2, Task 2.3

**Subtasks:**
1. Create configuration manager interface
2. Implement singleton pattern
3. Implement configuration loading on startup
4. Implement hot reload capability
5. Add configuration change notifications
6. Implement thread-safe access
7. Add unit tests

**Acceptance Criteria:**
- [ ] Configuration manager implemented
- [ ] Singleton pattern works
- [ ] Startup loading works
- [ ] Hot reload works
- [ ] Change notifications work
- [ ] Thread-safe access verified
- [ ] Tests pass

**Files to Create/Modify:**
- `central/risk/config/manager.go`
- `central/risk/config/manager_impl.go`
- `central/risk/config/singleton.go`
- `central/risk/config/manager_test.go`

---

### Task 3.3: Implement Hot Reload and Risk Recalculation
**Owner:** Backend Engineer  
**Estimated Time:** 5 days  
**Dependencies:** Task 3.1, Task 3.2

**Subtasks:**
1. Implement configuration change detection
2. Create background job for risk recalculation
3. Implement prioritized recalculation (high-risk first)
4. Add progress tracking for recalculation
5. Implement graceful handling of recalculation in progress
6. Add metrics for recalculation performance
7. Add unit tests
8. Add integration tests

**Acceptance Criteria:**
- [ ] Configuration changes trigger recalculation
- [ ] Background job processes recalculation
- [ ] Prioritization works
- [ ] Progress tracking works
- [ ] Concurrent updates handled gracefully
- [ ] Metrics collected
- [ ] Tests pass

**Files to Create/Modify:**
- `central/risk/manager/recalculator.go`
- `central/risk/manager/recalculator_impl.go`
- `central/risk/manager/recalculator_test.go`

---

### Task 3.4: Implement Per-Cluster/Namespace Overrides
**Owner:** Backend Engineer  
**Estimated Time:** 4 days  
**Dependencies:** Task 3.1, Task 3.2

**Subtasks:**
1. Implement override resolution logic
2. Add cluster-specific override lookup
3. Add namespace-specific override lookup
4. Implement override precedence (namespace > cluster > global)
5. Add override validation
6. Update scorer to use overrides
7. Add unit tests

**Acceptance Criteria:**
- [ ] Override resolution works
- [ ] Cluster overrides applied
- [ ] Namespace overrides applied
- [ ] Precedence correct
- [ ] Validation works
- [ ] Tests pass

**Files to Create/Modify:**
- `central/risk/config/overrides.go`
- `central/risk/config/overrides_test.go`
- Update scorer to use overrides

---

## Phase 4: API and UI Integration

### Task 4.1: Create Risk Configuration API
**Owner:** Backend Engineer  
**Estimated Time:** 5 days  
**Dependencies:** Task 2.2, Task 2.1

**Subtasks:**
1. Design REST API endpoints
2. Implement GET /v1/risk/config
3. Implement PUT /v1/risk/config
4. Implement POST /v1/risk/config/validate
5. Implement GET /v1/risk/config/defaults
6. Add API documentation (OpenAPI/Swagger)
7. Add request/response validation
8. Add authentication/authorization
9. Add rate limiting
10. Add unit tests
11. Add integration tests

**Acceptance Criteria:**
- [ ] All API endpoints implemented
- [ ] API documented
- [ ] Validation works
- [ ] Auth/Z works
- [ ] Rate limiting works
- [ ] Tests pass

**Files to Create/Modify:**
- `central/risk/service/service.go`
- `central/risk/service/config_service.go`
- `central/risk/service/config_service_test.go`
- `api/v1/risk_service.proto`
- `api/v1/risk_service_grpc.go` (if using gRPC)

**API Endpoints:**
- `GET /v1/risk/config` - Get current config
- `PUT /v1/risk/config` - Update config
- `POST /v1/risk/config/validate` - Validate config
- `GET /v1/risk/config/defaults` - Get defaults

---

### Task 4.2: Create Risk Configuration UI Components
**Owner:** Frontend Engineer  
**Estimated Time:** 10 days  
**Dependencies:** Task 4.1

**Subtasks:**
1. Design UI mockups for configuration page
2. Create configuration form component
3. Create multiplier configuration sections
4. Create validation error display
5. Create configuration preview
6. Create save/cancel functionality
7. Add configuration history view
8. Add configuration export/import
9. Add configuration templates
10. Add unit tests
11. Add E2E tests

**Acceptance Criteria:**
- [ ] UI components created
- [ ] Form validation works
- [ ] Save/cancel works
- [ ] History view works
- [ ] Export/import works
- [ ] Templates work
- [ ] Tests pass

**Files to Create/Modify:**
- `ui/src/Containers/Configuration/RiskConfiguration/index.tsx`
- `ui/src/Containers/Configuration/RiskConfiguration/RiskConfigurationForm.tsx`
- `ui/src/Containers/Configuration/RiskConfiguration/MultiplierSection.tsx`
- `ui/src/Containers/Configuration/RiskConfiguration/ValidationErrors.tsx`
- `ui/src/Containers/Configuration/RiskConfiguration/ConfigPreview.tsx`
- `ui/src/services/RiskConfigurationService.ts`
- Component test files

---

### Task 4.3: Integrate Configuration into Risk Display
**Owner:** Frontend Engineer  
**Estimated Time:** 3 days  
**Dependencies:** Task 4.1

**Subtasks:**
1. Update risk score display to show configuration impact
2. Add tooltip explaining configuration influence
3. Add link to configuration page from risk details
4. Show which multipliers are enabled/disabled
5. Show multiplier weights in risk breakdown
6. Add unit tests

**Acceptance Criteria:**
- [ ] Risk display shows config impact
- [ ] Tooltips added
- [ ] Links work
- [ ] Multiplier status shown
- [ ] Weights displayed
- [ ] Tests pass

**Files to Modify:**
- `ui/src/Containers/Deployments/DeploymentDetail/RiskDetails.tsx`
- `ui/src/Containers/Deployments/DeploymentDetail/RiskBreakdown.tsx`

---

## Phase 5: Testing and Validation

### Task 5.1: Create Comprehensive Unit Tests
**Owner:** Backend Engineer (2 engineers)  
**Estimated Time:** 5 days  
**Dependencies:** All Phase 3 tasks

**Subtasks:**
1. Test configuration loading (file, database, env)
2. Test configuration validation (all rules)
3. Test configuration migration
4. Test multiplier configuration application
5. Test override resolution
6. Test hot reload
7. Test risk recalculation
8. Test API endpoints
9. Achieve >80% code coverage

**Acceptance Criteria:**
- [ ] All components have unit tests
- [ ] >80% code coverage
- [ ] Edge cases covered
- [ ] Error cases covered
- [ ] All tests pass

---

### Task 5.2: Create Integration Tests
**Owner:** QA Engineer  
**Estimated Time:** 5 days  
**Dependencies:** All Phase 4 tasks

**Subtasks:**
1. Test end-to-end configuration flow
2. Test configuration API with real deployments
3. Test risk recalculation on config change
4. Test per-cluster/namespace overrides
5. Test configuration migration in real environment
6. Test UI configuration workflow
7. Test configuration persistence
8. Test concurrent configuration updates

**Acceptance Criteria:**
- [ ] Integration tests cover main flows
- [ ] Tests run in CI/CD
- [ ] All tests pass
- [ ] Performance acceptable

---

### Task 5.3: Performance Testing
**Owner:** Backend Engineer  
**Estimated Time:** 3 days  
**Dependencies:** Task 5.1, Task 5.2

**Subtasks:**
1. Benchmark risk calculation with configuration
2. Test configuration loading performance
3. Test risk recalculation performance
4. Test configuration caching effectiveness
5. Identify performance bottlenecks
6. Optimize if needed
7. Document performance characteristics

**Acceptance Criteria:**
- [ ] Performance benchmarks created
- [ ] No significant performance regression
- [ ] Caching effective
- [ ] Performance documented

---

### Task 5.4: Backward Compatibility Testing
**Owner:** QA Engineer  
**Estimated Time:** 3 days  
**Dependencies:** All Phase 3 tasks

**Subtasks:**
1. Test with default configuration (should match current behavior)
2. Test migration from no config to default config
3. Test risk scores match previous behavior with defaults
4. Test API backward compatibility
5. Test UI backward compatibility
6. Document breaking changes (if any)

**Acceptance Criteria:**
- [ ] Default config matches current behavior
- [ ] Migration works
- [ ] Risk scores unchanged with defaults
- [ ] No breaking changes (or documented)
- [ ] Tests pass

---

## Phase 6: Documentation and Migration

### Task 6.1: Update User Documentation
**Owner:** Technical Writer  
**Estimated Time:** 3 days  
**Dependencies:** All Phase 4 tasks

**Subtasks:**
1. Create user guide for risk configuration
2. Document configuration file format
3. Document API endpoints
4. Create configuration examples
5. Document troubleshooting
6. Update main documentation

**Acceptance Criteria:**
- [ ] User guide created
- [ ] Configuration format documented
- [ ] API documented
- [ ] Examples provided
- [ ] Troubleshooting guide added

---

### Task 6.2: Create Migration Guide
**Owner:** Technical Writer  
**Estimated Time:** 2 days  
**Dependencies:** Task 6.1

**Subtasks:**
1. Document migration process
2. Create migration checklist
3. Document common migration scenarios
4. Create rollback procedures
5. Document migration best practices

**Acceptance Criteria:**
- [ ] Migration guide created
- [ ] Checklist provided
- [ ] Scenarios documented
- [ ] Rollback procedures documented

---

### Task 6.3: Create Developer Documentation
**Owner:** Backend Engineer  
**Estimated Time:** 2 days  
**Dependencies:** All tasks

**Subtasks:**
1. Document configuration architecture
2. Document extension points
3. Create developer guide for adding new multipliers
4. Document configuration API
5. Update code comments

**Acceptance Criteria:**
- [ ] Architecture documented
- [ ] Extension points documented
- [ ] Developer guide created
- [ ] Code comments updated

---

## Additional Considerations

### Security Tasks
- [ ] Add encryption for sensitive configuration fields
- [ ] Implement access control for configuration API
- [ ] Add audit logging for configuration changes
- [ ] Security review of configuration storage

### Monitoring and Observability
- [ ] Add metrics for configuration usage
- [ ] Add metrics for risk recalculation
- [ ] Add logging for configuration changes
- [ ] Create dashboards for configuration metrics

### Deployment Tasks
- [ ] Create deployment playbook
- [ ] Create rollback plan
- [ ] Test deployment in staging
- [ ] Create release notes

## Risk Mitigation

### Potential Risks
1. **Performance Impact**: Configuration adds overhead
   - **Mitigation**: Implement caching, optimize lookups
2. **Breaking Changes**: Configuration might change behavior
   - **Mitigation**: Defaults match current behavior, thorough testing
3. **Complexity**: Configuration adds complexity
   - **Mitigation**: Good documentation, validation, UI
4. **Migration Issues**: Existing deployments might have issues
   - **Mitigation**: Automatic migration, fallback to defaults

## Success Metrics

### Technical Metrics
- [ ] Configuration loading time < 100ms
- [ ] Risk recalculation completes within 5 minutes for 1000 deployments
- [ ] >80% code coverage
- [ ] Zero critical bugs

### User Metrics
- [ ] Configuration API response time < 200ms
- [ ] UI configuration page load time < 2s
- [ ] User satisfaction with configuration feature

## Timeline Summary

- **Phase 1**: Weeks 1-2 (Foundation)
- **Phase 2**: Weeks 3-4 (Storage)
- **Phase 3**: Weeks 5-6 (Runtime)
- **Phase 4**: Weeks 7-8 (API/UI)
- **Phase 5**: Weeks 9-10 (Testing)
- **Phase 6**: Week 11 (Documentation)

**Total Estimated Time**: 11 weeks

## Resource Requirements

### Team Composition
- 2 Backend Engineers (full-time)
- 1 Frontend Engineer (full-time)
- 1 QA Engineer (part-time)
- 1 Technical Writer (part-time)

### Dependencies
- Access to database for schema changes
- Access to API infrastructure
- Access to UI development environment
- Access to test clusters

## Next Steps

1. Review and approve this plan
2. Assign team members to tasks
3. Set up project tracking (JIRA/GitHub issues)
4. Create feature branch
5. Begin Phase 1 implementation

