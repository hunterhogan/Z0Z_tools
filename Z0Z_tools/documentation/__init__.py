"""Make docstrings from data, and wrap them to the width that is left at their columns.

(AI generated docstring)

You can use this package in a program that generates Python modules. Put the parts of a docstring in a
`Docstring`, and `make1docstring` makes the text. The width of a line depends on the column of the
docstring, so `wrapDocstring` wraps the text after the docstring is in the module.

Contents
--------
Classes
	aDocument
		Store the text of one part of a docstring, and whether AI wrote it.
	Docstring
		Store the parts of a docstring.
	DocstringSettings
		Choose the authorship marker, the indentation, and the width of the docstrings of one package.

Functions
	make1docstring
		Make the text of a docstring.
	wrapDocstring
		Wrap a docstring, and change its indentation.

Variables
	settingsDocstring
		Provide the default settings.
"""

# isort: split
from __future__ import annotations

from Z0Z_tools.documentation._dataBaskets import aDocument as aDocument, Docstring as Docstring, DocstringSettings as DocstringSettings

# isort: split
from Z0Z_tools.documentation._theSSOT import settingsDocstring as settingsDocstring

# isort: split
from Z0Z_tools.documentation._beDRY import make1docstring as make1docstring, wrapDocstring as wrapDocstring, wrapDocstrings as wrapDocstrings
