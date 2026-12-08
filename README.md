# Price Tag Template Check

A shop operator can check a price tag before printing. Tea, 4.50 and box render as “Tea · 4.50 / box”. A template missing price and unit reports both names and emits no price tag.

[Run and verify the demo](#run-and-verify-the-demo)

## Run and verify the demo

Verified on Linux with CPython 3.12.3, pip 24.0, and setuptools 80.9.0. The build interpreter needs setuptools 68 or newer.

Start in the checkout root in Bash. Install a wheel into a temporary environment and run the demo from outside the checkout.

```bash
PROJECT="$(pwd)"
RUN_DIR="$(mktemp -d)"
python3.12 -m pip wheel --no-build-isolation --no-deps --wheel-dir "$RUN_DIR" .
python3.12 -m venv "$RUN_DIR/venv"
. "$RUN_DIR/venv/bin/activate"
python -m pip install --no-index --no-deps "$RUN_DIR"/*.whl
cd "$RUN_DIR"
```

```bash
price-tag-template-check "$PROJECT/examples/input.json" > actual.json
diff -u "$PROJECT/examples/expected.json" actual.json
```

## Engineering decision

One failed substitution can hide the rest of the missing fields. The renderer parses the template first, collects every absent identifier, and substitutes only after validation succeeds.

See the [implementation](src/price_tag_template_check.py) and the [regression tests](tests/test_cli.py).

## Run the tests

Run the full suite from the same temporary directory with its environment active.

```bash
python -m unittest discover -s "$PROJECT/tests" -v
```
