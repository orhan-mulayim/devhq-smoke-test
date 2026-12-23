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
<<<<<<< 44e34ef4b6ab414a02d160a420a03308a3774332
UAT SMK-99 line
=======
UAT SMK-99 line
UAT SMK-99 line
<<<<<<< 647300ddb292a802142624058a43d7f990994d0e
=======
<<<<<<< 772e841dbb25c1cda3db4dd4592a58c798bc219f
UAT SMK-99 line
=======
>>>>>>> 21298fde31be2caa29f38e78e7ec8fa01e00dc53
>>>>>>> b4bc194bf7c4a3e9bb821e07859d7c72fdb2d154
>>>>>>> 9d9ab0692bf1272fe7b7f1f9c73d4f81fe4b6c94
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
