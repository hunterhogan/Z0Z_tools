# Instructions for agents

This repository has the `Z0Z_tools` package. Version 5 has only `Z0Z_tools.documentation`, which makes docstrings
from data and wraps them. The typed Cython and Python utilities of earlier versions are in the
[humpyToolz repository](https://github.com/hunterhogan/humpyToolz); do work on them there. The releases and issues of
those versions stay here.

## `Z0Z_tools.documentation`

- It has only logic. The text of the docstrings, and the lookups that help to make it, stay in the package that uses
  the logic, such as [astToolFactory](https://github.com/hunterhogan/astToolFactory).
- `make1docstring` makes the text of a docstring from a `Docstring`, without wrapping it. `wrapDocstring` wraps the text
  after the module is parsed, because only then does the docstring have its column.
- A package gives its settings to both functions as a `DocstringSettings`, or as an instance of a subclass.
  `ManufacturedPackageSettings` in astToolFactory is a subclass of both `DocstringSettings` and `PackageSettings`, so
  don't add a field here that has the name of a field of `PackageSettings`.
- Don't add astToolkit to the dependencies: a `str` and an `ast.Constant` are enough for this logic.
- `map` has the parameter `strict` since Python 3.14, so `requires-python` can't be lower.
