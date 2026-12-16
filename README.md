<!-- path-sync copy -n hunterhogan -->
# Z0Z_tools

Typed Cython utilities for iterators, mappings, and function composition. The distribution
contains `humpy_cytoolz` and `Z0Z_tools`.
The audio processing modules previously in this repository now live in
[`hunterHearsPy`](https://github.com/hunterhogan/hunterHearsPy).

## Status

This package is in development. Its code will move into one new published package with a new
namespace, tentatively named humpyToolz. Until then, the `humpy_cytoolz` and `Z0Z_tools` import
paths keep working.

## humpy_cytoolz

`humpy_cytoolz` is a typed fork of [`cytoolz`](https://github.com/pytoolz/cytoolz). The core modules
`dicttoolz`, `functoolz`, `itertoolz`, `recipes`, and `utils` are built as extension
modules.

The Cython implementations and their type stubs are maintained directly. Functions with
matching maintained implementations use aliases from the standard library or `more-itertools`.

```python
from humpy_cytoolz import curry, groupby, merge
```

### Standard library `operator` module is "curried"

```python
from humpy_cytoolz.curried import operator
```

### Differences from toolz

- `topk` takes its count as a C `Py_ssize_t`, so a count above `sys.maxsize` raises
  `OverflowError` for every input. `toolz.topk` passes the count to `heapq.nlargest`, which
  returns every item. Upstream `cytoolz` has the same difference
  ([pytoolz/cytoolz#252](https://github.com/pytoolz/cytoolz/issues/252)), and Hunter decided not
  to change it here.
- Open bugs that make a function differ from `toolz` have the
  [`bug` label](https://github.com/hunterhogan/Z0Z_tools/issues?q=is%3Aissue%20state%3Aopen%20label%3Abug).

## Z0Z_tools utilities

`Z0Z_tools` provides membership predicates, ordering checks, sequence filtering, and mapping
utilities.

```python
from Z0Z_tools import between吗, exclude, reverseLookup
```

## Installation

```bash
pip install Z0Z_tools
```

## Development

Agents: read [AGENTS.md](AGENTS.md) too.

Dependency groups need pip 25.1 or later. Installing the project builds its Cython extensions.

```bash
pip install -e . --group testing
```

```bash
pip install -e . --group development
```

`testing` supplies what `pytest` needs. `development` includes `testing` and adds the tools that
generate and build the package.

### Layout

| Path | Contents |
| --- | --- |
| `humpy_cytoolz/*.pyx`, `*.pxd` | Cython implementation and declarations |
| `humpy_cytoolz/*.c` | C generated from the Cython sources, tracked |
| `humpy_cytoolz/*.pyi` | Type stubs for the compiled modules |
| `humpy_cytoolz/curried/` | Curried bindings and the curried `operator` module |
| `humpy_cytoolz/tests/` | Tests that ship in the wheel |
| `Z0Z_tools/` | Utilities that need a home |
| `tests/` | Tests of `Z0Z_tools`, run only from a checkout |

### Tests and CI

- `pytest` runs both test folders.
- Each pull request runs `pytest` on Ubuntu with the `testing` group, once for each supported
  Python version. The versions come from `requires-python`.
- The Dependency Tests workflow runs weekly and when `pyproject.toml` changes. It tests the
  minimum supported versions of the dependencies.

### Releases

A push to `main` publishes to PyPI when the `version` in `pyproject.toml` is not on PyPI yet.
cibuildwheel builds the wheels and runs `pytest --pyargs humpy_cytoolz.tests` against each one.
The release needs every wheel and the source distribution.

### Open work

Open work and known bugs are [GitHub issues](https://github.com/hunterhogan/Z0Z_tools/issues).

## Sources

1. [toolz](https://github.com/pytoolz/toolz)
2. [cytoolz](https://github.com/pytoolz/cytoolz)
3. [toolz-stubs](https://github.com/mgrinshpon/toolz-stubs)
4. [cytoolz-stubs](https://github.com/OutSquareCapital/cytoolz-stubs)

<!-- === DO_NOT_EDIT: path-sync hunterhogan === -->
## My recovery

[![2011 August: Homeless since](https://img.shields.io/badge/2011_August-Homeless_since-blue?style=flat)](https://HunterThinks.com/support)
![License: CC BY-NC 4.0](https://img.shields.io/badge/license-CC%20BY--NC%204.0-blue.svg)

By law, authors retain their copyrights unless they grant exceptions. The Creative Commons Attribution-NonCommercial 4.0 International Deed outlines how you may use this work.

The restriction on commercial use (without a license) limits advantage-taking, unjust enrichment, and exploitation. You would be morally wrong if you were to enrich yourself by using this work while I am denied healthcare, housing, security of property, and the safety of my person.

To obtain and retain the right to use this work, you incur the cost of attributing the work to me. Your nominal cost might accrue as a benefit that mitigates my suffering or saves my life.
<!-- === OK_EDIT: path-sync hunterhogan === -->
