# Implementation Plan Command

Build the feature referenced in the specific plan file following established engineering practices.

## Workflow

### Pre-Implementation
- Move the plan file to `.tasks/in-progress` to track active work
- Review the plan for completeness and dependencies
- Identify any missing requirements or clarifications needed
- Check for existing similar implementations to maintain consistency

### During Implementation
- Keep todo items in the plan file updated as changes are made
- Implement changes incrementally with logical checkpoints
- Run type checking (`make type-check`) after significant changes
- Test individual components as they're built
- Pause at logical boundaries to consider git commits and ask how to proceed

### Post-Implementation
- Verify all plan requirements are met
- Run full test suite to ensure no regressions
- Update documentation if needed
- Move completed plan to `.tasks/completed`

## Code Quality Standards

### Testing Strategy
- **Prefer fewer, focused tests** that cover critical paths and edge cases
- **Ensure fixtures are used** - leverage existing test fixtures and create new ones as needed
- **Test at appropriate levels** - unit tests for business logic, integration tests for data flows
- **Follow project patterns** - use `@pytest.mark.integration` for integration tests

### Code Style
- **Limit inline comments** - add single-line notes for complex sections only
- **Focus on self-documenting code** - use clear variable names and function signatures
- **Maintain consistency** - follow existing code patterns and conventions
- **Use type hints** - ensure all new code includes proper type annotations

### CLI & CSV Processing Considerations
- **Follow Typer best practices** - use appropriate command structure and help text
- **Test CLI commands thoroughly** - verify command output and exit codes
- **Use established CSV patterns** - leverage existing utility functions
- **Handle errors gracefully** - include proper error handling and logging

## Implementation Best Practices

### Incremental Development
- Build and test components individually before integration
- Make small, focused commits that can be easily reviewed
- Use feature flags or configuration to enable/disable new functionality
- Maintain backward compatibility where possible

### Error Handling
- Include proper validation for user inputs and file paths
- Implement appropriate error messages and logging
- Consider retry logic for transient failures
- Handle edge cases and boundary conditions

### Performance Considerations
- Profile critical paths and optimize bottlenecks
- Use appropriate data structures and algorithms
- Consider memory usage for large CSV files
- Monitor resource usage and processing time

### Security & Data Protection
- Validate all inputs and sanitize data
- Follow principle of least privilege for file access
- Consider data privacy and retention requirements
- Handle sensitive data appropriately

## Quality Gates

Before considering implementation complete:
- [ ] All plan requirements implemented and tested
- [ ] Type checking passes (`make type-check`)
- [ ] Unit tests pass (`make test-unit`)
- [ ] No linting errors or warnings
- [ ] Documentation updated if needed
- [ ] Code follows project conventions
- [ ] Performance impact assessed
- [ ] Security considerations addressed
