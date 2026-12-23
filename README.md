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
<<<<<<< 1be478396cdadf085d97fd6a027f11bc4c99ddea
UAT SMK-99 line
UAT SMK-99 line
=======
<<<<<<< 772e841dbb25c1cda3db4dd4592a58c798bc219f
UAT SMK-99 line
=======
>>>>>>> 21298fde31be2caa29f38e78e7ec8fa01e00dc53
>>>>>>> b4bc194bf7c4a3e9bb821e07859d7c72fdb2d154
# devhq-smoke-test

DevHQ smoke test hedefi (atılabilir). / DevHQ smoke-test target (disposable).

`smokecalc` küçük bir Python paketidir (`src/smokecalc`, testler `tests/`).
`smokecalc` is a tiny Python package (`src/smokecalc`, tests in `tests/`).
`maximum()` returns the largest value of any iterable and raises `ValueError` when it is empty.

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
