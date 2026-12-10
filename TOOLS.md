# Developer Tool Exploration

## Tool 1: Ruff

### What problem does this tool solve?

Ruff helps developers identify code quality issues and maintain consistent Python formatting. It makes code easier to read and maintain.

### How did I use it?

I installed Ruff using pip and used ruff check to identify issues. I also used ruff format to improve the formatting of my Python files.

### What did it find, change, or automate?

Ruff initially identified two errors and four files that needed formatting. One issue involved subprocess.run not having an explicit check argument.

### What did I change in response?

I applied the available automatic fixes, formatted the Python files, and manually added check=False to subprocess.run so unsuccessful ping commands could be handled without raising an exception.

### Before and After

- Ruff errors: 2 to 0
- Files requiring formatting: 4 to 0
- Final result: All checks passed!

Supporting evidence is available in the evidence folder:
- before_ruff.txt
- after_ruff.txt
- before_format.txt
- after_format.txt

### Would I use this tool again?

Yes. Ruff is fast and helps maintain consistent code quality without requiring developers to manually review every formatting issue.

## Tool 2: pytest-cov

### What problem does this tool solve?

pytest-cov measures how much of the project's code is executed by automated tests. It helps identify areas that are not being tested.

### How did I use it?

I installed pytest-cov using pip and ran pytest with the coverage and term-missing options to identify untested code.

### What did it find, change, or automate?

The initial coverage report showed 47% overall coverage. The network_tools.py file had 0% coverage.

### What did I change in response?

I created four additional tests covering invalid hostnames, empty hostnames, successful ping responses, and unsuccessful ping responses. I used mocking to test subprocess behavior without making actual network requests.

### Before and After

| Measurement | Before | After |
| --- | --- | --- |
| Overall coverage | 47% | 63% |
| Network tools coverage | 0% | 100% |
| Passing tests | 6 | 10 |

The overall coverage measurement includes test files.

Supporting evidence:
- evidence/coverage_before.txt
- evidence/coverage_after.txt
- tests/test_network_tools.py

### Would I use this tool again?

Yes. It helps identify missing tests and provides measurable evidence of improvements to the test suite.

## Overall Reflection

Both tools improved my project, but pytest-cov provided the most value because it identified functionality that had not been tested. Adding four meaningful tests increased coverage and helped verify that the network functionality behaved correctly. Ruff also improved code quality and formatting. I would use both tools in future Python projects.
