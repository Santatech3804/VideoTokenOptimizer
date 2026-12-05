# Contributing

Thanks for your interest in VideoTokenOptimizer!

## Before opening a pull request
1. Open or comment on an issue to discuss substantial changes.
2. Keep provider-specific rules out of provider-neutral core utilities.
3. Add or update tests for behavior changes.
4. Document assumptions, especially when estimating tokens or cost.
5. Never include API keys, private videos, or personal data in commits.

## Development

```bash
pip install -e ".[dev]"
pytest
ruff check .
```

## Pull requests

Please include:
- The problem being solved
- A concise description of the implementation
- Tests and sample inputs/outputs
- Any performance, accuracy, or cost assumptions

All contributions are subject to the MIT license in this repository.
