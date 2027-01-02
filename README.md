# Pytest
Pytest automation framework practice

## Project structure

```
.
├── Pytest_topics/
│   ├── test_module01.py                  # Basic arithmetic assertions
│   ├── Pytest_Playwright/
│   │   └── test_page_title_playwright.py # Browser test with Playwright
│   └── py_assertions/
│       ├── test_module01.py              # Assertions on values, strings and lists
│       ├── test_markers.py               # String tests grouped with markers
│       ├── test_fixtures/
│       │   ├── test_fixtures.py             # Fixture returning a dictionary
│       │   └── test_fixture_list_example.py # Fixture returning a list
│       └── test_parametrize/
│           ├── test_parameterize.py                          # Basic parametrized tests
│           ├── test_parametrize_custom_ids.py                # Readable test IDs
│           ├── test_parametrize_ecommerce_order_validation.py
│           ├── test_parametrize_ecommerce_payment_method_api_validation.py
│           ├── test_parametrize_login_api_validation.py
│           └── test_parametrize_user_registration_api.py
├── Py_modules/                           # Standalone Python scripts
├── pytest.ini                            # Pytest config and marker registration
├── requirements.txt
├── LICENSE
└── README.md
```

## Requirements

- Python 3 (developed with 3.14)
- Packages listed in `requirements.txt`, including pytest 9.2.0
- `pytest-playwright` for the browser test and `requests` for the request examples (not yet in `requirements.txt`)

## Setup

```bash
git clone https://github.com/sivareddi/Pytest
cd Pytest
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux / macOS
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
pip install pytest-playwright requests
playwright install chromium
```

## Running tests

```bash
pytest                                          # all tests
pytest -v                                       # verbose output
pytest Pytest_topics/test_module01.py           # one file
pytest Pytest_topics/test_module01.py::test_a1  # one test
```

## Markers

Custom markers are registered in `pytest.ini`.

| Marker        | Purpose        | Tests |
|---------------|----------------|-------|
| `smoke`       | Smoke tests    | 0     |
| `sanity`      | Sanity tests   | 3     |
| `stringcases` | String tests   | 9     |
| `edgecases`   | Edge cases     | 3     |

```bash
pytest --markers                        # list available markers
pytest -m sanity                        # run one group
pytest -m "stringcases and not sanity"  # combine conditions
pytest -m "sanity or edgecases"
```

## Parametrized tests

`@pytest.mark.parametrize` runs one test function once for each value in a list. `test_parameterize.py` has two basic examples:

| Test           | Check                          | Values                                   | Fails on |
|----------------|--------------------------------|------------------------------------------|----------|
| `test_param01` | number is greater than 50      | `82`, `75`, `45`, `68`                   | `45`     |
| `test_param02` | string is longer than 5 characters | `python`, `program`, `language`, `easy` | `easy`   |

```bash
pytest Pytest_topics/py_assertions/test_parametrize/test_parameterize.py -v       # each value listed separately
pytest Pytest_topics/py_assertions/test_parametrize/test_parameterize.py -s       # show print output
pytest "Pytest_topics/py_assertions/test_parametrize/test_parameterize.py::test_param01[45]"  # one value
```

### E-commerce order validation

`test_parametrize_ecommerce_order_validation.py` checks `validate_order`, which accepts any amount above zero and rejects zero or negative amounts.

| Order amount | Accepted |
|--------------|----------|
| `15000`      | yes      |
| `10000`      | yes      |
| `5000`       | yes      |
| `0`          | no       |
| `-1000`      | no       |

### Login status codes

`test_parametrize_login_api_validation.py` checks a simulated `login` function. No real API is called.

| Username | Password   | Expected status |
|----------|------------|-----------------|
| `admin`  | `admin123` | 200             |
| `wrong`  | `admin123` | 401             |
| `admin`  | `wrong123` | 401             |
| empty    | empty      | 400             |

### Payment method validation

`test_parametrize_ecommerce_payment_method_api_validation.py` checks a simulated `process_payment` function.

| Test ID                      | Amount | Method  | Expected status |
|------------------------------|--------|---------|-----------------|
| `Valid_Card_Payment`         | 5000   | Card    | 200             |
| `Valid_UPI_Payment`          | 2500   | UPI     | 200             |
| `Zero_Amount_Rejected`       | 0      | Card    | 400             |
| `Negative_UPI_Payment`       | -500   | UPI     | 400             |
| `Unsupported_Payment_Method` | 1000   | Bitcoin | 400             |

### User registration

`test_parametrize_user_registration_api.py` checks a simulated `register_user` function. Age 18 or above returns 201, and 17 or below returns 400.

### Custom test IDs

The `ids` argument of `parametrize` gives each case a readable name. You can select cases by name:

```bash
pytest Pytest_topics/py_assertions/test_parametrize/test_parametrize_custom_ids.py -v
pytest -k Invalid_Password
```

## Fixtures

A fixture supplies setup data to tests. A test receives it by naming the fixture as a parameter. In `test_fixtures.py`, the `user_data` fixture returns a dummy username and password used by `test_username` and `test_password`.

```bash
pytest Pytest_topics/py_assertions/test_fixtures/test_fixtures.py -v
pytest --fixtures Pytest_topics/py_assertions/test_fixtures/test_fixtures.py   # list available fixtures
```

`test_fixture_list_example.py` uses a `setup_list` fixture that returns a list of cities, to practise slicing and reversing. Each test gets a fresh list.

## Browser tests with Playwright

`test_page_title_playwright.py` opens two websites and is meant to check their page titles. It needs network access.

```bash
pytest Pytest_topics/Pytest_Playwright            # headless
pytest Pytest_topics/Pytest_Playwright --headed   # show the browser
```

**Known issue:** both cases currently fail, because `to_have_title()` is called without the expected title. The fix is `expect(page).to_have_title(expected_title)`.

## Python module examples

Standalone scripts in `Py_modules/`. Run them from inside that folder, since they open files by relative path.

```bash
cd Py_modules
python file_ops.py
```

| Script                                      | Shows |
|---------------------------------------------|-------|
| `file_ops.py`                               | Reading a file line by line with `try` / `finally` |
| `file_ops_contextmanager.py`                | Reading a file with `with` |
| `json_ops_load.py`                          | Loading `example.json` with `json.load` |
| `json_ops_serialization.py`                 | Converting a dictionary to JSON with `json.dumps` |
| `json_ops_serialization_deserialization.py` | `json.dumps` and `json.loads` |
| `json_validation.py`                        | Checking whether a string is valid JSON |
| `requests_ops.py`                           | HTTP GET requests, headers and query parameters (needs network access) |

## Expected results

A full run currently gives **51 passed, 13 failed**. Of the failures, 11 are on purpose to show how pytest reports failed assertions, and 2 are the Playwright known issue above.

## Topics covered

- Arithmetic operators, including `/` and `//`
- Custom assertion messages
- Truthy and falsy values
- String equality and substring checks with `in`
- Membership checks in lists and `divmod` results
- List comparison order
- String concatenation, indexing, slicing and splitting
- Registering and selecting tests with markers
- Data-driven tests with `parametrize`, including multiple arguments per case
- Sharing setup data with fixtures
- Custom test IDs
- Browser testing with Playwright
- File handling, JSON and HTTP requests in Python
- A test fails if any one of its assertions fails

## License

See [LICENSE](LICENSE).
