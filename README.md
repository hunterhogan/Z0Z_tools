<!-- path-sync copy -n hunterhogan -->
# Z0Z_tools

[![PyPI version](https://img.shields.io/pypi/v/Z0Z_tools)](https://pypi.org/project/Z0Z_tools/)

Make NumPy-style docstrings from data, and wrap each docstring to the width that is left at its column.

A program that generates Python modules must also generate their docstrings. The width of a line in a docstring depends on
the indentation of the function or class, but a program often makes the text before the docstring has a place in a module.
Z0Z_tools does the work in two steps:

- `make1docstring` makes the text from a `Docstring`, which has a field for each part: the summary, the introduction,
  `Parameters`, `Returns`, `Raises`, and other sections.
- `wrapDocstring` wraps the text after the docstring is in the module. It doesn't wrap code between fences of three
  backticks.

## Add a docstring to a generated function

This example adds a docstring to a function and writes the module to `rectangle.py`:

```python
import ast
from pathlib import Path

from hunterMakesPy.kitFilesystem import writePython
from Z0Z_tools.documentation import aDocument, Docstring, make1docstring, wrapDocstring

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

# Parse the module again, so that the docstring has its column.
astModule = ast.parse(ast.unparse(astModule))
for node in ast.walk(astModule):
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
        wrapDocstring(node.value)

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

`wrapDocstring` doesn't indent the docstring to its column. In the example, `writePython` does that, because it formats the
module with `ruff format`.

## Choose the authorship marker, the indentation, and the width

Each `aDocument` records whether AI wrote its text. The default is `AIgenerated=True`. If AI wrote any part, the docstring has
the marker `(AI generated docstring)` after the summary.

To change the marker, the indentation, or the width, make a `DocstringSettings`. Give it to `make1docstring` and to
`wrapDocstring`:

```python
from Z0Z_tools.documentation import aDocument, Docstring, DocstringSettings, make1docstring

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
[humpyToolz](https://github.com/hunterhogan/humpyToolz). Version 5 of Z0Z_tools installs humpyToolz and imports the same names
from it, so the public functions of `humpy_cytoolz` and `Z0Z_tools` still work. The private modules of `humpy_cytoolz` and its
Cython declarations (`.pxd` files) are not in version 5.

Change the old imports:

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

Version 5 requires Python 3.14 or later. It installs [humpyToolz](https://pypi.org/project/humpyToolz/) and
[hunterMakesPy](https://pypi.org/project/hunterMakesPy/).

```shell
pip install "Z0Z_tools>=5"
```

<!-- === DO_NOT_EDIT: path-sync hunterhogan === -->
## My recovery

[![2011 August: Homeless since](https://img.shields.io/badge/2011_August-Homeless_since-blue?style=flat)](https://HunterThinks.com/support)
![License: CC BY-NC 4.0](https://img.shields.io/badge/license-CC%20BY--NC%204.0-blue.svg)

By law, authors retain their copyrights unless they grant exceptions. The Creative Commons Attribution-NonCommercial 4.0 International Deed outlines how you may use this work.

The restriction on commercial use (without a license) limits advantage-taking, unjust enrichment, and exploitation. You would be morally wrong if you were to enrich yourself by using this work while I am denied healthcare, housing, security of property, and the safety of my person.

To obtain and retain the right to use this work, you incur the cost of attributing the work to me. Your nominal cost might accrue as a benefit that mitigates my suffering or saves my life.
<!-- === OK_EDIT: path-sync hunterhogan === -->
