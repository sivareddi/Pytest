# Pytest
Pytest automation framework practice

## Project structure

```
.
├── Pytest_topics/
│   ├── test_module01.py          # Basic arithmetic assertions
│   └── py_assertions/
│       ├── test_module01.py      # Assertions on values, strings and lists
│       ├── test_markers.py       # String tests grouped with markers
│       └── test_parameterize.py  # Parametrized tests
├── pytest.ini                    # Pytest config and marker registration
├── requirements.txt
├── LICENSE
└── README.md
```

## Requirements

- Python 3 (developed with 3.14)
- Packages listed in `requirements.txt`, including pytest 9.2.0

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

`@pytest.mark.parametrize` runs one test function once for each value in a list. `test_parameterize.py` has two examples:

| Test           | Check                          | Values                                   | Fails on |
|----------------|--------------------------------|------------------------------------------|----------|
| `test_param01` | number is greater than 50      | `82`, `75`, `45`, `68`                   | `45`     |
| `test_param02` | string is longer than 5 characters | `python`, `program`, `language`, `easy` | `easy`   |

```bash
pytest Pytest_topics/py_assertions/test_parameterize.py -v       # each value listed separately
pytest Pytest_topics/py_assertions/test_parameterize.py -s       # show print output
pytest "Pytest_topics/py_assertions/test_parameterize.py::test_param01[45]"  # one value
```

## Expected results

Some tests fail on purpose to show how pytest reports failed assertions. A full run currently gives **23 passed, 11 failed**.

## Topics covered

- Arithmetic operators, including `/` and `//`
- Custom assertion messages
- Truthy and falsy values
- String equality and substring checks with `in`
- Membership checks in lists and `divmod` results
- List comparison order
- String concatenation, indexing, slicing and splitting
- Registering and selecting tests with markers
- Data-driven tests with `parametrize`
- A test fails if any one of its assertions fails

## License

See [LICENSE](LICENSE).
