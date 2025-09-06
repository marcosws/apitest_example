# API Testing Example Project

This is a sample project that demonstrates how to perform API testing using Python, pytest, and the requests library.

## Project Structure

```
apitest_example/
├── tests/
│   └── test_api.py
└── README.md
```

## Requirements

- Python 3.x
- pytest
- requests
- pytest-cov

## Installation

1. Clone this repository
2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Linux/Mac
   # or
   .venv\Scripts\activate  # On Windows
   ```
3. Install dependencies:
   ```bash
   pip install pytest requests pytest-cov
   ```

## Running the Tests

To run all tests:
```bash
pytest
```

To run tests with coverage report:
```bash
pytest --cov=tests
```

## Test Cases

The project includes test cases for:
- GET requests (fetching all posts and single post)
- POST request (creating a new post)
- PUT request (updating an existing post)
- DELETE request (removing a post)

The tests use the JSONPlaceholder API (https://jsonplaceholder.typicode.com) as an example REST API endpoint.

## Notes

- The tests use the JSONPlaceholder API which is a free online REST API for testing and prototyping
- All responses are simulated (it's a fake API) but follow REST principles
- The API doesn't actually modify its data, but it responds as if it did
