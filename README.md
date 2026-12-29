UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT ci fix
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT ci fix
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
UAT SMK-99 line
# devhq-smoke-test

DevHQ smoke test hedefi (atılabilir). / DevHQ smoke-test target (disposable).

`smokecalc` küçük bir Python paketidir (`src/smokecalc`, testler `tests/`).
`smokecalc` is a tiny Python package (`src/smokecalc`, tests in `tests/`).
`maximum()` returns the largest value of any iterable and raises `ValueError` when it is empty.

## count_positive()

`count_positive(values)`, 0'dan büyük kaç değer olduğunu döndürür; 0 ve negatif değerler sayılmaz, boş girdi 0 döner.
`count_positive(values)` returns how many values are greater than zero; zero and negative values are not counted, and empty input returns 0.

```python
from smokecalc import count_positive

count_positive([1, 0, -2, 3])  # 2
```

## CI sözleşmesi / CI contract

DevHQ bu reponun CI sonuçlarını okur. Agent işleri aşağıdakileri **değiştirmemelidir**:
DevHQ reads this repository's CI results. Agent work **must not change**:

- `.github/workflows/ci.yml` iş adları / job names: `build`, `tests`, `lint`, `coverage`, `security`
- Coverage artifact: `devhq-coverage-attempt-<run_attempt>`, kökte tek dosya `coverage.json`
  = `{"coverage_pct": <coverage.py totals.percent_covered>}`; eşik / threshold `--fail-under=90`

## Yerel komutlar / Local commands

```sh
python -m pip install -r requirements-dev.txt
python -m pytest --cov --cov-report=term-missing   # tests + coverage
ruff check . && ruff format --check .              # lint
bandit -r src                                      # security
python -m build                                    # build
```

DevHQ ortam imajı / DevHQ environment image: `devhq/environment.Dockerfile`.
