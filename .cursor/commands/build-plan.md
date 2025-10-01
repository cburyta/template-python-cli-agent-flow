# Build Plan Command

This command creates comprehensive build plans for code features, covering implementation strategy, file changes, testing approach, and quality gates. It ensures thorough planning before development begins.

## Usage

```
@build-plan
```

## What This Command Does

1. **Feature Classification**: Determines the type of change (fix, feature, refactor, chore, documentation)
2. **Impact Analysis**: Identifies core app changes and files/sections that will be modified
3. **Testing Strategy**: Defines comprehensive unit test approach and test files
4. **Implementation Planning**: Creates structured implementation steps with dependencies
5. **Quality Gates**: Establishes checkpoints and validation criteria
6. **Risk Assessment**: Identifies potential issues and mitigation strategies

## Build Plan Process

### Phase 1: Feature Classification
The command will classify your feature into one of these types:
- **fix**: Bug fixes and corrections
- **feature**: New functionality and capabilities
- **refactor**: Code improvements without changing behavior
- **chore**: Maintenance tasks and tooling updates
- **documentation**: Documentation updates and improvements

### Phase 2: Impact Analysis
Creates a comprehensive analysis of:
- Core application changes required
- Specific files and sections to be modified
- Dependencies and integration points
- Configuration changes (if applicable)

### Phase 3: Testing Strategy
Defines testing approach including:
- Unit test files to create/modify
- Test scenarios and edge cases
- Integration test requirements
- Performance test considerations

### Phase 4: Implementation Planning
Creates structured implementation steps:
- Sequential development phases
- File modification order
- Testing checkpoints
- Quality gates and validation

## Plan Storage and Tracking

**Destination**: All build plans are saved to `.tasks/planning/[feature-name]-build-plan.md`

**Plan Header Template**: Each plan includes tracking information in the header:
```markdown
# Build Plan: [Feature Name]

**Status**: [planning/in-progress/done/canceled]
**Created**: [Date]
**Last Updated**: [Date]
**Assigned**: [Developer]
**Review Date**: [Date]

## Tracking Instructions
- Update status when moving between phases
- Update last updated date when making changes
- Add review date when plan is ready for team review
- Keep this document current throughout implementation
```

## Example Output

The command generates a structured build plan including:

```markdown
# Build Plan: [Feature Name]

## 1. Feature Classification
- **Type**: [fix/feature/refactor/chore/documentation]
- **Priority**: [High/Medium/Low]
- **Complexity**: [Simple/Medium/Complex]

## 2. Core Application Changes
- **Primary Components**: [List of main components affected]
- **Configuration Changes**: [Config file updates, if any]
- **Dependencies**: [New dependencies or updates needed]

## 3. Files and Sections to Modify
### Source Files
- `src/calc/commands/[command].py` - [Specific changes]
- `src/calc/utils/[helper].py` - [Specific changes]

### Test Files
- `tests/commands/test_[command].py` - [Test scenarios]
- `tests/utils/test_[helper].py` - [Test scenarios]

### Configuration Files
- `pyproject.toml` - [Dependency updates, if any]

## 4. Unit Test Strategy
### Test Files to Create/Modify
- [List of test files with specific test cases]

### Test Scenarios
- [Comprehensive list of test scenarios]

### Edge Cases
- [Boundary conditions and error scenarios]

## 5. Implementation Steps
1. **Step 1**: [Specific implementation step]
2. **Step 2**: [Next implementation step]
3. **Step 3**: [Final implementation step]

## 6. Quality Gates
- [ ] Code review requirements
- [ ] Test coverage thresholds
- [ ] Performance benchmarks
- [ ] Documentation updates

## 7. Risk Assessment
- **Technical Risks**: [Potential challenges]
- **Mitigation Strategies**: [How to address risks]
- **Rollback Plan**: [How to undo changes if needed]
```

## Quality Gates

Before proceeding with implementation, the plan ensures:
- ✅ Feature type is correctly classified
- ✅ All affected files are identified
- ✅ Comprehensive test strategy is defined
- ✅ Implementation steps are clear and actionable
- ✅ Quality gates and checkpoints are established
- ✅ Risks are identified with mitigation strategies

## Best Practices

- Be specific about file paths and sections to modify
- Define clear test scenarios with expected outcomes
- Identify all dependencies and integration points
- Establish quality gates at each implementation phase
- Consider performance and security implications
- Plan for rollback scenarios

This command helps ensure that all code features are thoroughly planned with clear implementation strategies, comprehensive testing approaches, and quality gates before development begins.
