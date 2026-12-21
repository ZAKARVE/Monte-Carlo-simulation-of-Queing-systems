# 09 · Python, NumPy, and project tooling

This guide explains syntax used by the project, not every feature of Python. The purpose is to make the implementation readable and the computation auditable.

## Python building blocks

- **Functions** package a reusable computation: `def f(x): return x*x`. Arguments are inputs; `return` sends the result to the caller. `simulate_replication(...)` is a function because it takes rates, size, generator, and warm-up and returns a result.
- **Classes** group related data and behavior. `MM1Theory` groups rates and derived properties; `ReplicationResult` groups output arrays.
- **Dataclasses**: `@dataclass(frozen=True)` generates initialization and representation methods from annotated fields, and frozen prevents accidental reassignment. It is suitable for result records, not a mutable queue state.
- **Type hints** such as `customers: int` and `-> Estimate` describe intended input/output types for readers and editor tools. They do not automatically validate runtime values; explicit checks still matter.
- **Lists and dictionaries**: `[a,b]` is an ordered mutable list; `{"rho": 0.8}` maps keys to values. Lists collect study results, while dictionaries map metric names to comparisons.
- **Loops/comprehensions**: `for i in range(count)` visits integer indices; a comprehension such as `[f(x) for x in xs]` creates a list. A loop is used for the recursive departure equation because element i depends on i−1.
- **Modules/imports**: each `.py` file is a module. `from .theory import MM1Theory` uses a relative import within package `mm1`, keeping theory separate from simulation.
- **Exceptions**: `raise ValueError(...)` reports invalid input before calculations become misleading. Callers can catch exceptions with `try/except`, though this project lets invalid user inputs fail clearly.
- **Context managers**: `with target.open(...) as file:` closes the file even if an error occurs. This avoids leaking an open file handle.

## Reproducible random generation

`np.random.default_rng(seed)` constructs a modern NumPy `Generator`. The seed initializes a deterministic pseudo-random stream. `Generator.exponential(scale, size)` returns nonnegative exponential samples with mean `scale`; the model rate r therefore uses `scale=1/r`. `Generator.poisson(lam, size)` returns integer counts with mean `lam`; for a Poisson process over interval h, pass `lam=rate*h`. The queue code uses exponential gaps because it needs event times, not only counts.

Example: `rng.poisson(3, size=4)` produces four integer counts, each Poisson with mean 3. Exact values depend on seed. `SeedSequence(seed).spawn(R)` makes R child streams; each `default_rng(child)` has a distinct replication stream. Do not initialize every replication with the same integer seed.

## NumPy arrays and shapes

An array is a typed, usually dense block of values. `np.array([2,4,6])` has shape `(3,)`, one dimension and three entries. Shapes must align for elementwise operations. Broadcasting allows operations such as a vector plus a scalar: `[1,2,3]+10` becomes `[11,12,13]`. It is not magic parallel mathematics; it defines repeated elementwise work without an explicit Python loop.

Important functions in this code:

| Function | Inputs and output | Meaning and small example |
|---|---|---|
| `np.random.default_rng(seed)` | optional integer seed → `Generator` | Create repeatable random source; prefer over legacy global random state. |
| `rng.exponential(scale, size)` | mean/scale and output shape → float array | `scale=0.5` samples mean-0.5 durations. |
| `rng.poisson(lam, size)` | Poisson mean and shape → integer array | `lam=3` samples counts with expected count 3. |
| `np.cumsum(x)` | array → cumulative sums, same shape | `[1,2,3] → [1,3,6]`; turns gaps into times. |
| `np.mean(x)` | array → scalar mean | `[1,2,3] → 2`; estimator of expected value. |
| `np.var(x, ddof=1)` | array → scalar variance | Sample variance uses divisor n−1; `ddof=0` instead divides by n. |
| `np.std(x, ddof=1)` | array → scalar standard deviation | Square root of sample variance; same units as input. |
| `np.maximum(a,b)` | broadcast-compatible values → elementwise maximum | `[2,5]` and `[3,4]` → `[3,5]`; useful when arrays do not depend recursively. |
| `np.quantile(x,q)` | sample and q∈[0,1] → empirical quantile | `q=.5` returns median (interpolation convention applies). |
| `np.concatenate((a,b))` | sequence of shape-compatible arrays → joined array | `[1,2]` + `[3]` → `[1,2,3]`; combines event times. |
| `np.arange(start,stop,step)` | numeric bounds → regularly spaced array | `np.arange(0,5,2) → [0,2,4]`; stop is excluded. |

Vectorization moves elementwise work into compiled NumPy loops and avoids Python interpreter overhead. It is usually faster for large arrays, but not every recurrence vectorizes simply. `service_start[i]` depends on `departure[i-1]`, so a clear loop is better than an opaque trick. `np.maximum` appears in the queue-length calculation, while Python `max` appears in this recurrence.

## Matplotlib concepts

A **Figure** is the whole canvas; an **Axes** is one plotting region with coordinates. `fig, ax = plt.subplots()` creates both. `ax.plot(x,y)` draws lines; `ax.errorbar(...)` adds interval bars; `ax.hist(data,bins=60,density=True)` draws a histogram normalized to density (area approximately one). `ax.set(xlabel=..., ylabel=..., title=...)` labels axes and title; `ax.legend()` explains labeled series; `fig.savefig(path,dpi=160,bbox_inches="tight")` writes an image. `plt.close(fig)` frees figure resources. The project selects the noninteractive `Agg` backend so batch CLI runs save plots without a desktop.

## Pytest and packaging

Pytest discovers functions named `test_*`; Python `assert` checks a condition and reports the failing expression. A **fixture** (`@pytest.fixture`) can prepare reusable inputs. **Parametrization** (`@pytest.mark.parametrize`) runs one test across cases. Statistical tests should use a tolerance or confidence-based criterion, not demand exact random output.

`pyproject.toml` declares package metadata, Python/dependency requirements, package source location and pytest settings. A virtual environment is an isolated Python package location. `python -m venv .venv` creates one; activate it, then `python -m pip install -e '.[test]'` installs this project in editable mode plus optional test dependencies. `-e` makes source edits visible without reinstalling. The console entry point allows `mm1 ...`; `python -m mm1` runs the package module because `cli.py` has a `__main__` guard. Module execution also selects the active interpreter, unlike an ambiguous `python` executable on some systems.
