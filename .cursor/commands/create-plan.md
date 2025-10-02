# Create Plan Command

This command creates comprehensive implementation plans for any type of development work, covering requirements clarification, technical planning, testing strategy, and quality gates. It ensures thorough preparation before implementation begins.

## Usage

```
@create-plan
```

## What This Command Does

1. **Requirements Clarification**: Guides you through clarifying feature requirements, scope, and success criteria
2. **Feature Classification**: Determines the type of change (fix, feature, refactor, chore, documentation)
3. **Impact Analysis**: Identifies core app changes and files/sections that will be modified
4. **Testing Strategy**: Defines comprehensive unit test approach and test files
5. **Implementation Planning**: Creates structured implementation steps with dependencies
6. **Risk Assessment**: Identifies potential risks and mitigation strategies
7. **Quality Gates**: Establishes checkpoints and validation criteria

## Planning Process

### Phase 1: Requirements Clarification
The command will ask you to clarify:
- **Feature Clarity**: What exactly is being requested?
- **Problem Statement**: What problem does this solve?
- **Success Criteria**: How do we know it's complete?
- **Scope Definition**: What's included/excluded?

### Phase 2: Feature Classification
Classifies your work into one of these types:
- **fix**: Bug fixes and corrections
- **feature**: New functionality and capabilities
- **refactor**: Code improvements without changing behavior
- **chore**: Maintenance tasks and tooling updates
- **documentation**: Documentation updates and improvements

### Phase 3: Impact Analysis
Creates a comprehensive analysis of:
- Core application changes required
- Specific files and sections to be modified
- Dependencies and integration points
- Configuration changes (if applicable)

### Phase 4: Testing Strategy
Defines testing approach including:
- Unit test files to create/modify
- Test scenarios and edge cases
- Integration test requirements
- Performance test considerations

### Phase 5: Implementation Planning
Creates structured implementation steps:
- Sequential development phases
- File modification order
- Testing checkpoints
- Quality gates and validation

## Plan Storage and Tracking

**Destination**: All plans are saved to `.tasks/planning/[feature-name]-plan.md`

**Plan Header Template**: Each plan includes tracking information in the header:
```markdown
# Implementation Plan: [Feature Name]

**Status**: [planning/in-progress/done/canceled]
**Type**: [fix/feature/refactor/chore/documentation]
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

The command generates a structured plan including:

```markdown
# Implementation Plan: [Feature Name]

## 1. Feature Summary
- **Feature Name**: [Clear, descriptive name]
- **Problem Statement**: [What problem this solves]
- **Success Criteria**: [How we know it's complete]
- **Type**: [fix/feature/refactor/chore/documentation]
- **Priority**: [High/Medium/Low]
- **Complexity**: [Simple/Medium/Complex]

## 2. Technical Approach
- **Architecture Changes**: [What needs to be modified]
- **Data Flow**: [How data moves through the system]
- **Dependencies**: [What other components are affected]
- **Configuration Changes**: [Config file updates, if any]

## 3. Files and Sections to Modify
### Source Files
- `src/calc/commands/[command].py` - [Specific changes]
- `src/calc/utils/[helper].py` - [Specific changes]

### Test Files
- `tests/commands/test_[command].py` - [Test scenarios]
- `tests/utils/test_[helper].py` - [Test scenarios]

### Configuration Files
- `pyproject.toml` - [Dependency updates, if any]

## 4. Test Strategy
### Test Files to Create/Modify
- [List of test files with specific test cases]

### Test Scenarios
- [Comprehensive list of test scenarios with expected results]

### Edge Cases
- [Boundary conditions and error scenarios]

### Integration Tests
- [End-to-end testing requirements]

## 5. Implementation Steps
1. **Step 1**: [Specific implementation step]
2. **Step 2**: [Next implementation step]
3. **Step 3**: [Final implementation step]

## 6. Quality Gates
- [ ] Code review requirements
- [ ] Test coverage thresholds
- [ ] Performance benchmarks
- [ ] Documentation updates
- [ ] Type checking passes
- [ ] Linting passes

## 7. Risk Assessment
- **Technical Risks**: [Potential challenges]
- **Mitigation Strategies**: [How to address risks]
- **Rollback Plan**: [How to undo changes if needed]
- **Performance Impact**: [Resource usage considerations]
- **Security Considerations**: [Data protection and validation]

## 8. Review Considerations
- [Performance implications]
- [Security considerations]
- [Compatibility requirements]
- [Team review requirements]
```

## Quality Gates

Before proceeding with implementation, the plan ensures:
- ✅ All clarification questions are answered
- ✅ Feature type is correctly classified
- ✅ All affected files are identified
- ✅ Comprehensive test strategy is defined
- ✅ Implementation plan is complete and actionable
- ✅ Quality gates and checkpoints are established
- ✅ Risks are identified with mitigation strategies
- ✅ Review considerations are documented

## Best Practices

- Be specific about functionality, not general goals
- Define clear acceptance criteria and success metrics
- Include comprehensive test cases with expected results
- Be specific about file paths and sections to modify
- Identify all dependencies and integration points
- Establish quality gates at each implementation phase
- Consider performance, security, and compatibility implications
- Plan for rollback scenarios
- Include team review requirements for complex changes

## Integration with Implementation Workflow

This command works seamlessly with the `@implement-plan` command:

1. **Create Plan**: Use `/create-plan` to generate comprehensive planning documentation
2. **Review & Approve**: Team reviews the plan in `.tasks/planning/`
3. **Move to Active**: Plan is moved to `.tasks/in-progress/` when implementation begins
4. **Implement**: Use `/implement-plan` to follow the structured implementation process
5. **Complete**: Move finished plan to `.tasks/completed/`

This command helps ensure that all development work is thoroughly planned with clear requirements, comprehensive testing approaches, and quality gates before implementation begins, enabling effective team review and approval processes.
