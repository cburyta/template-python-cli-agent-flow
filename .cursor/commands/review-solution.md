# Review plan solution

## Core solution

Ensure the solution is concise and focused
- Review the changes made to resolve the task
- Consider if any updates are still required
- Revert changes that don't look to contribute to the goals

## Tests

Ensure any tests created are as concise and focused as possible
- prefer less code to maintain to reduce test bloat
- prefer re-using fixtures when possible
- prefer keeping fixtures to a parent `conftest.py` if sibling modules reference the same fixture

