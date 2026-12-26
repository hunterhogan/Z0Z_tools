from __future__ import annotations

from hunterMakesPy import raiseIfNone
from itertools import repeat
from operator import attrgetter
from ruff import find_ruff_bin
from shutil import which
from sysconfig import get_path, get_preferred_scheme
from typing import TYPE_CHECKING
from Z0Z_tools import settingsDocstring
import os
#=SIN= `subprocess`: only the command line of pydocformatter is a supported interface.
# ruff: ignore[suspicious-subprocess-import]
import subprocess
import textwrap

if TYPE_CHECKING:
	from Z0Z_tools import aDocument, Docstring, DocstringSettings

def _runPydocfmt(pythonSource: str, settings: DocstringSettings, *arguments: str) -> str:
	#=SIN= `PYTHONUTF8`: pydocfmt reads standard input with the encoding of the platform, which is not UTF-8 on Windows before Python 3.15.
	# `PYTHONIOENCODING` precedes `PYTHONUTF8`, and with `--exit-zero`, pydocfmt returns no source if it cannot decode standard input.
	return subprocess.run([raiseIfNone(which('pydocfmt', path=os.pathsep.join((get_path('scripts'), get_path('scripts', get_preferred_scheme('user'))))))
			, 'check', '--exit-zero', '--fix', '--isolated', '--no-cache'
			, f"--line-length={settings.docstringWidth}", f"--indent-width={settings.docstringTabSize}"
			, f"--indent-style={'tab' if settings.docstringIndentation == '\t' else 'space'}", *arguments, '-']
		, capture_output=True, check=True, encoding='utf-8', env={**os.environ, 'PYTHONIOENCODING': 'utf-8', 'PYTHONUTF8': '1'}, input=pythonSource).stdout

def wrapDocstrings(pythonSource: str, settings: DocstringSettings = settingsDocstring) -> str:
	r"""Wrap and indent the docstrings in the source code of a module.

	(AI generated docstring)

	You can give the docstrings of a generated module their final layout, because the source code
	shows the column of each docstring. `wrapDocstrings` joins the lines of each paragraph, wraps the
	paragraph to the width that is left at the column, and indents the docstring to match the code
	around it. It also does this to a docstring after a variable or after an attribute of a class.
	Code between fences of three backticks keeps its lines. The result is source code, so you do not
	need to parse the module again.

	`hunterMakesPy.kitFilesystem.writePython` calls `wrapDocstrings` with the settings in
	`settings_docstring`. A program that uses `writePython` does not need to call `wrapDocstrings`.

	Parameters
	----------
	pythonSource : str
		The source code of the whole module. If a line ends with CRLF, every line of the result ends
		with CRLF.
	settings : DocstringSettings = settingsDocstring
		The settings of the package that receives the module. `wrapDocstrings` uses
		`docstringIndentation`, `docstringTabSize`, and `docstringWidth`. Give the same settings to
		`make1docstring`, so that the indentation is the same.

	Returns
	-------
	pythonSourceWrapped : str
		The source code with the changed docstrings. The code and all other strings are the same as in
		`pythonSource`.

	Raises
	------
	subprocess.CalledProcessError
		If Ruff cannot parse `pythonSource`. The attribute `stderr` of the exception is `None`,
		because Ruff writes the reason to the standard error stream of the program.

	See Also
	--------
	`make1docstring`
		Make the text of a docstring.
	`DocstringSettings`
		Choose the indentation and the width.

	Text That Can Stay the Same
	---------------------------
	The text of an entry is wrapped, and its indentation is changed to `docstringIndentation`, only
	below a heading that NumPy defines, such as `Parameters`. An entry without a heading, or below
	another heading, such as `Suppression Comments`, can stay too wide and can keep its indentation.
	The additional indentation at other places, such as in a list, can also stay the same.

	If `wrapDocstrings` cannot wrap a docstring, the docstring does not change, and there is no error.
	An example is a long docstring on one line, in `"` quotes with `\n` escapes.
	"""
	#=SIN= Line endings: the standard streams of pydocfmt translate them, which puts a blank line after each line that ends with CRLF.
	if '\r\n' in pythonSource:
		return wrapDocstrings(pythonSource.replace('\r\n', '\n'), settings).replace('\n', '\r\n')

	#=SIN= Ruff finds syntax errors: pydocfmt has the same exit status for source that it cannot parse and for a docstring that it cannot wrap.
	subprocess.run([find_ruff_bin(), 'format', '--isolated', '--quiet', '-'], check=True, input=pythonSource.encode(), stdout=subprocess.PIPE)

	#=SIN= Two runs: with the convention 'numpy', pydocfmt 1.2.1 moves code between fences to the column of the docstring, and with 'none',
	# it does not wrap the text of an entry.
	return _runPydocfmt(_runPydocfmt(pythonSource, settings
			, '--docstring-convention=none', '--select=docstring-indentation,docstring-reflow,multiline-closing-quotes-separate-line')
		, settings, '--docstring-convention=numpy', '--select=docstring-reflow')

def _makeSection(heading: str, text: str) -> str:
	return f"{heading}\n{'-' * len(heading)}\n{text}"

def _makeEntry(identifier: str, document: aDocument, settings: DocstringSettings) -> str:
	return f"{' : '.join(filter(None, (identifier, document.subtitle)))}\n{textwrap.indent(document.description, settings.docstringIndentation)}"

def _makeSectionEntries(heading: str, lookupDocuments: dict[str, aDocument], settings: DocstringSettings) -> str:
	return _makeSection(heading, '\n'.join(map(_makeEntry, lookupDocuments.keys(), lookupDocuments.values(), repeat(settings))))

def make1docstring(data: Docstring, settings: DocstringSettings = settingsDocstring) -> str:
	"""Make the text of a docstring from `data`, with one line for each paragraph and entry.

	The text is not wrapped, because the width of a line depends on the column of the docstring.
	`wrapDocstrings` wraps the text after the docstring is in the source code of a module.

	Parameters
	----------
	data : Docstring
		The parts of the docstring.
	settings : DocstringSettings = settingsDocstring
		The settings of the package that receives the docstring.

	Returns
	-------
	docstring : str
		The parts in order, separated by blank lines. The authorship marker follows the summary if AI wrote any part
		and the package has a marker.
	"""
	boxOfParts: list[str] = [data.summary.description]
	if data.AIgenerated and settings.docstringAIgenerated:
		boxOfParts.append(settings.docstringAIgenerated)
	if data.introduction:
		boxOfParts.append(data.introduction.description)
	if data.Parameters:
		boxOfParts.append(_makeSectionEntries('Parameters', data.Parameters, settings))
	if data.Returns:
		boxOfParts.append(_makeSectionEntries('Returns', data.Returns, settings))
	if data.Raises:
		boxOfParts.append(_makeSectionEntries('Raises', data.Raises, settings))
	boxOfParts.extend(map(_makeSection, data.sections.keys(), map(attrgetter('description'), data.sections.values())))
	return '\n\n'.join(boxOfParts)
