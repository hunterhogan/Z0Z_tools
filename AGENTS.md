# Instructions for agents

This repository has the `Z0Z_tools` package. Its own code is `Z0Z_tools.documentation`, which makes docstrings from data
and wraps them. The typed Cython and Python utilities of earlier versions are in the
[humpyToolz repository](https://github.com/hunterhogan/humpyToolz); do work on them there. The releases and issues of
those versions stay here.

## The old namespaces

`humpy_cytoolz` and the functions of `Z0Z_tools` itself, such as `DOTitems`, import the same names from humpyToolz, so
that old code works until it changes its imports. Write each one as `from humpyToolz import merge`, not
`merge as merge` (Hunter): it is then an import and not a re-export, so some linters and type checkers complain about
code that uses the old name. That tells the user to change to humpyToolz. Don't add new names to these modules.

## `Z0Z_tools.documentation`

- It has only logic. The text of the docstrings, and the lookups that help to make it, stay in the package that uses
  the logic, such as [astToolFactory](https://github.com/hunterhogan/astToolFactory).
- `make1docstring` makes the text of a docstring from a `Docstring`, without wrapping it. `wrapDocstrings` takes the source
  of the whole module, and pydocformatter wraps and indents its docstrings. Don't write code that counts the columns of a
  docstring. `wrapDocstring` did, and each fix showed the next bug (#171, #175, #176). It stays only for published
  packages that import it (#178).
- pydocformatter wraps the text of an entry only below a heading that NumPy defines, such as `Parameters`.
- A package gives its settings to these functions as a `DocstringSettings`, or as an instance of a subclass.
  `ManufacturedPackageSettings` in astToolFactory is a subclass of both `DocstringSettings` and `PackageSettings`, so
  don't add a field here that has the name of a field of `PackageSettings`.
- Don't add astToolkit to the dependencies: a `str` and an `ast.Constant` are enough for this logic.
- `map` has the parameter `strict` since Python 3.14, so `requires-python` can't be lower.

## Tests and releases

- A push to `main` publishes the version in `pyproject.toml` to PyPI and makes its GitHub release, if that version does not
  exist yet and `Python Tests` passes. Change the version only when you want a release.
- `tests/dataSamples/identifiers.py` records the public names of version 4.1.4. Don't make it again from the current modules:
  then the test of the old namespaces can't find a missing name.
