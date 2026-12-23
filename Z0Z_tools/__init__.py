"""Make docstrings from data, and import the functions that are now in `humpyToolz`.

(AI generated docstring)

You can use the subpackage `Z0Z_tools.documentation` to make the docstrings of a module that a program
generates.

The functions that `Z0Z_tools` itself had in earlier versions, such as `DOTitems`, are now in
`humpyToolz`. `Z0Z_tools` imports them, so code that uses the old import still works. In new code,
import them from `humpyToolz`, which has their documentation.

Subpackages
-----------
documentation
	Make docstrings from data, and wrap them.
"""

from __future__ import annotations

from humpyToolz import between吗, consecutive吗, DOTitems, DOTkeys, DOTvalues, exclude, reverseLookup, thisHasThat吗, thisNotHaveThat吗
