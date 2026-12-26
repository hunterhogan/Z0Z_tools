<!-- path-sync copy -n hunterhogan -->
# Z0Z_tools

<!-- === DO_NOT_EDIT: path-sync badges === -->
[![PyPI version](https://img.shields.io/pypi/v/Z0Z_tools)](https://pypi.org/project/Z0Z_tools/)
[![Python requirement](https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2Fhunterhogan%2FZ0Z_tools%2Fmain%2Fpyproject.toml&logo=python)](https://github.com/hunterhogan/Z0Z_tools/blob/main/pyproject.toml)
[![PyPI development status](https://img.shields.io/pypi/status/Z0Z_tools)](https://pypi.org/project/Z0Z_tools/)
[![PyPI typing classification](https://img.shields.io/pypi/types/Z0Z_tools)](https://pypi.org/project/Z0Z_tools/)
<!-- === OK_EDIT: path-sync badges === -->

Make NumPy-style docstrings from data, and wrap each docstring to the width that is left at its column.

A program that generates Python modules must also generate their docstrings. The width of a line in a docstring depends on
the indentation of the function or class, but a program often makes the text before the docstring has a place in a module.
Z0Z_tools does the work in two steps:

- `make1docstring` makes the text from a `Docstring`, which has a field for each part: the summary, the introduction,
  `Parameters`, `Returns`, `Raises`, and other sections.
- `wrapDocstrings` takes the source code of the whole module, and wraps and indents its docstrings. It doesn't wrap code
  between fences of three backticks.

## Add a docstring to a generated function

This example adds a docstring to a function and writes the module to `rectangle.py`. `writePython` is a function of
[hunterMakesPy](https://pypi.org/project/hunterMakesPy/) that formats and writes source code. Since version 0.14.0 of
hunterMakesPy, it calls `wrapDocstrings`, so the example doesn't call it.

```python
import ast
from pathlib import Path

from hunterMakesPy.kitFilesystem import writePython
from Z0Z_tools import aDocument, Docstring, make1docstring

docstring = Docstring(
    'getArea',
    summary=aDocument('Compute the area of a rectangle.'),
    introduction=aDocument(
        'You can use the area to compare the amount of paint that each wall needs, '
        'or to find the price of a floor, because shops sell paint and floors by area.'
    ),
    Parameters={
        'width': aDocument('The length of the horizontal side.', 'float'),
        'height': aDocument('The length of the vertical side.', 'float'),
    },
    Returns={'area': aDocument('The product of `width` and `height`.', 'float')},
)

astModule = ast.parse('def getArea(width: float, height: float) -> float:\n    return width * height')
for node in ast.walk(astModule):
    if isinstance(node, ast.FunctionDef):
        node.body.insert(0, ast.Expr(ast.Constant(make1docstring(docstring))))

writePython(ast.unparse(astModule), Path('rectangle.py'))
```

`rectangle.py` then has this text, with one tab for each level of indentation:

```python
def getArea(width: float, height: float) -> float:
    """Compute the area of a rectangle.

    (AI generated docstring)

    You can use the area to compare the amount of paint that each wall needs, or to find the price of
    a floor, because shops sell paint and floors by area.

    Parameters
    ----------
    width : float
        The length of the horizontal side.
    height : float
        The length of the vertical side.

    Returns
    -------
    area : float
        The product of `width` and `height`.
    """
    return width * height
```

## Wrap the docstrings of a module

If your program doesn't use `writePython`, give the source code to `wrapDocstrings`. The result is source code too:

```python
from Z0Z_tools import DocstringSettings, wrapDocstrings

pythonSource = '''def getArea(width: float, height: float) -> float:
    """Compute the area of a rectangle.

    You can use the area to find the price of a floor, because shops sell floors by area.
    """
    return width * height
'''

print(wrapDocstrings(pythonSource, DocstringSettings(docstringIndentation='    ', docstringWidth=60)), end='')
```

```text
def getArea(width: float, height: float) -> float:
    """Compute the area of a rectangle.

    You can use the area to find the price of a floor,
    because shops sell floors by area.
    """
    return width * height
```

`wrapDocstrings` wraps the text of an entry only below a heading that NumPy defines, such as `Parameters`. An entry without a
heading, or below another heading, can stay too wide.

## Choose the authorship marker, the indentation, and the width

Each `aDocument` records whether AI wrote its text. The default is `AIgenerated=True`. If AI wrote any part, the docstring has
the marker `(AI generated docstring)` after the summary.

To change the marker, the indentation, or the width, make a `DocstringSettings`. Give it to `make1docstring`, and also to
`wrapDocstrings`, or to `writePython` as `settings_docstring`:

```python
from Z0Z_tools import aDocument, Docstring, DocstringSettings, make1docstring

settings = DocstringSettings(docstringAIgenerated='(AI wrote this docstring)', docstringWidth=80)
docstring = Docstring('getArea', summary=aDocument('Compute the area of a rectangle.'))

print(make1docstring(docstring, settings))
```

```text
Compute the area of a rectangle.

(AI wrote this docstring)
```

An empty `docstringAIgenerated` omits the marker.

## Change old imports to humpyToolz

The typed Cython utilities and the Python utilities from this repository have moved to
[humpyToolz](https://github.com/hunterhogan/humpyToolz). Version 5 of Z0Z_tools imported the same names from humpyToolz, but
version 6 doesn't have `humpy_cytoolz` or the old functions of `Z0Z_tools`.

Install humpyToolz, and change the old imports:

```diff
-from humpy_cytoolz import merge
-from Z0Z_tools import DOTitems
+from humpyToolz import DOTitems, merge
```

Earlier versions remain available on [PyPI](https://pypi.org/project/Z0Z_tools/#history) and in
[GitHub releases](https://github.com/hunterhogan/Z0Z_tools/releases).

The audio processing modules previously in this repository now live in
[hunterHearsPy](https://github.com/hunterhogan/hunterHearsPy).

## Installation

Z0Z_tools requires Python 3.12 or later. It installs [humpyToolz](https://pypi.org/project/humpyToolz/),
[hunterMakesPy](https://pypi.org/project/hunterMakesPy/),
[pydocformatter](https://pypi.org/project/pydocformatter/), and [Ruff](https://pypi.org/project/ruff/).

```shell
pip install "Z0Z_tools>=6"
```

<!-- === DO_NOT_EDIT: path-sync hunterhogan === -->
## My recovery

[![2011 August: Homeless since](https://img.shields.io/badge/2011_August-Homeless_since-blue?style=flat)](https://HunterThinks.com/support)
![License: CC BY-NC 4.0](https://img.shields.io/badge/license-CC%20BY--NC%204.0-blue.svg)

By law, authors retain their copyrights unless they grant exceptions. The Creative Commons Attribution-NonCommercial 4.0 International Deed outlines how you may use this work.

The restriction on commercial use (without a license) limits advantage-taking, unjust enrichment, and exploitation. You would be morally wrong if you were to enrich yourself by using this work while I am denied healthcare, housing, security of property, and the safety of my person.

To obtain and retain the right to use this work, you incur the cost of attributing the work to me. Your nominal cost might accrue as a benefit that mitigates my suffering or saves my life.
<!-- === OK_EDIT: path-sync hunterhogan === -->
