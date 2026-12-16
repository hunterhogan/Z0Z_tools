# Instructions for agents

Read [README.md](README.md) first. It covers the packages, the planned move to humpyToolz, the tests, CI, and
releases. This file holds the rules and contracts that the code does not show.

## Rules for any change

- Open work and known bugs are [GitHub issues](https://github.com/hunterhogan/Z0Z_tools/issues). Before you change
  a function, look for an open issue that names it. Record new open work as an issue, not in a file.
- Packaging configuration belongs in `pyproject.toml`. Hunter has ruled out `setup.py`.
- Derive the supported Python versions from `requires-python` in `pyproject.toml`.
- Until the move to humpyToolz, keep the `humpy_cytoolz` and `Z0Z_tools` import paths working.
- A sync tool owns the text between `DO_NOT_EDIT` and `OK_EDIT` fences in `README.md`, `pyproject.toml`, and
  other files. Edit outside the fences only, because the next sync overwrites the fenced text.

## Compiled modules

- The implementation is in `humpy_cytoolz/*.pyx`, with Cython declarations in `*.pxd` and type stubs in `*.pyi`.
  The generated `*.c` files are tracked.
- A change to a private Cython layout in a `.pxd` file can change other generated C files, such as `recipes.c`.
  Rebuild, and test every compiled module that uses the declaration.

## Runtime contracts

- `humpy_cytoolz/_signatures.py` supplies fallback signature metadata for builtins and compiled functions, which
  `curry` and `memoize` use.
- `humpy_cytoolz/__init__.py` wraps `flip` and `memoize` in `curry` and re-exports them, but keeps static imports
  under `TYPE_CHECKING`. Keep `comp is compose`.
- `curried/_curryFactory.py` owns the curried bindings. `curried/operator.py` curries every function of the
  standard `operator` module except the names in `boxOf_operatorNotCurried`.
- `curried/_curryHomemade.py` owns the wrappers for `merge` and `merge_with`. They delegate to the compiled
  functions and copy their docstrings. A `merge_with` reducer can return a different type from its input values.
  Check partial calls against the live runtime source and through the public import.
- `Compose` reports `humpy_cytoolz.functoolz` as its module. Its signature combines the parameter annotations of
  its first callable with the return annotation of its last.
- Keep these behaviors when you change a Cython container or fast path:
  - `assoc_in` accepts any iterable path, including a one-shot iterator.
  - `interleave` calls `iter` on its outer input when it is constructed, and pulls each inner iterable only when
    needed, so the outer input can be infinite.
  - `getter` delegates scalar and multi-key selection to `operator.itemgetter`, and keeps the result shapes for an
    empty list selector and a one-item list selector.

## Stub contracts

- When Hunter asks for an alias, its editor hover text is part of the contract. Check runtime identity, typing,
  and the hover and signature help for both names. A runtime docstring does not show what Pylance displays for a
  stubbed callable.
- `get_in`: for paths of two or more keys, the `Mapping` overloads come before the `CanGetitem` overloads. With
  nested `CanGetitem` alone, ty infers `Unknown` for `dict[str, dict[str, int]]`. The two-key
  `CanGetitem[Key0, CanGetSetitem[Key1, Value]]` overloads are the only ones that let ty resolve
  `list[list[int]]`. Longer nested-`Sequence` paths are
  [#164](https://github.com/hunterhogan/Z0Z_tools/issues/164).
- `update_in`: the overloads with `default: None` require `func` to accept `None`, because the compiled function
  calls `func(default)` when the path is missing. A callback that rejects `None` falls through to the
  `dict[Any, Any]` overload, so no checker reports an error.
- `assoc_in` and `update_in`: ty infers `Unknown` when the `factory` is a generic class such as `OrderedDict`.
  Pyrefly infers the class, and so does ty when the factory is a function with a declared return type. When a type
  assertion fails with this `Unknown`, check the factory before you change the stub.

### Check a stub change

1. Write a scratch `typeAssertions_*.py` at the repository root. pytest and CI do not run it.
2. Run `ty check` and `pyrefly check` on it.
3. Swap in the stub from `git show main:<stub>`, run both checkers again, and compare.
4. Delete the scratch file before you commit.

## Tests

- `pytest` runs `humpy_cytoolz/tests` and `tests`. Only `humpy_cytoolz/tests` ships in the wheel; the release
  workflow runs it against each built wheel, and the root `tests` folder runs only from a checkout.
- When you compare a compiled function with `toolz`, probe sliceable inputs and iterators separately: a compiled
  function can take a separate path for sliceable inputs, as `tail` does
  ([#160](https://github.com/hunterhogan/Z0Z_tools/issues/160)).
