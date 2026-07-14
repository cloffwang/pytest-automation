# py-playwright-appium

Test automation portfolio using `pytest` with Allure for reporting, covering three surfaces:

- **`api/`** — API tests using `requests` (NASA NEO API)
- **`ui/`** — browser UI tests using Playwright
- **`mobile/`** — mobile UI tests using Appium (see [mobile/README.md](mobile/README.md) for setup)

## Setup

```bash
uv sync
```

Set your NASA API key (falls back to `DEMO_KEY` if unset):

```bash
export NASA_API_KEY=your_key_here
```

## Running tests

```bash
uv run pytest
```

## Reports

Test runs write results to `allure-results/`. View the report with:

```bash
allure serve allure-results
```

## License

MIT — see [LICENSE](LICENSE).

