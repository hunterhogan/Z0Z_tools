from __future__ import annotations

from inspect import cleandoc
from itertools import accumulate, repeat
from operator import attrgetter
from sys import maxsize
from typing import TYPE_CHECKING
from Z0Z_tools.documentation import settingsDocstring
import textwrap

if TYPE_CHECKING:
	from Z0Z_tools.documentation import aDocument, Docstring, DocstringSettings
	import ast

def _indentLine(line: str, settings: DocstringSettings) -> str:
	lineText: str = line.lstrip(' ')
	return settings.docstringIndentation * ((len(line) - len(lineText)) // settings.docstringTabSize) + lineText

def _isFence(line: str) -> bool:
	return line.lstrip(' ').startswith('```')

def _wrapLine(line: str, width: int, settings: DocstringSettings) -> str:
	lineText: str = line.lstrip(' ')
	indentation: str = ' ' * ((len(line) - len(lineText)) // len(settings.docstringIndent) * settings.docstringTabSize)
	return textwrap.fill(lineText, width, initial_indent=indentation, subsequent_indent=indentation
		, break_long_words=False, break_on_hyphens=False)

def wrapDocstring(astConstant: ast.Constant, settings: DocstringSettings = settingsDocstring) -> ast.Constant:
	"""Wrap a docstring to the width that is left at its column, and change its indentation.

	A docstring from `make1docstring` has one line for each paragraph and entry, and `docstringIndent`
	for each level of indentation. After you unparse the module and parse the result, `astConstant`
	has the column of the docstring, so `wrapDocstring` can wrap each line after the summary to the
	width that is left: `docstringWidth` less the columns that indent the docstring. A wrapped line
	keeps the indentation of its first line. Code between fences of three backticks has no limit of
	width, so it keeps its lines. Then each `docstringIndent` becomes `docstringIndentation`. The
	lines do not have the indentation of the docstring itself, so format the module after you unparse
	it again. For example, `ruff format` indents the whole docstring to its column.

	Parameters
	----------
	astConstant : ast.Constant
		The value of an `ast.Expr` statement. This function changes only a `str` that has more than one line.
	settings : DocstringSettings = settingsDocstring
		The settings of the package that receives the docstring.

	Returns
	-------
	astConstant : ast.Constant
		The same `ast.Constant`.
	"""
	if isinstance(astConstant.value, str) and '\n' in (docstring := cleandoc(astConstant.value)):
		summary, _newline, body = docstring.partition('\n')
		width: int = settings.docstringWidth - (
			astConstant.col_offset // len(settings.docstringIndent) * settings.docstringTabSize)
		lines: list[str] = body.split('\n')
		isFence: list[bool] = list(map(_isFence, lines))
		astConstant.value = '\n'.join(map(_indentLine, [summary, *'\n'.join(map(_wrapLine, lines
			, map({False: width, True: maxsize}.__getitem__, map(max, accumulate(isFence, bool.__xor__), isFence, strict=True)), repeat(settings))).split('\n')], repeat(settings))) + '\n'
	return astConstant

def _makeSection(heading: str, text: str) -> str:
	return f"{heading}\n{'-' * len(heading)}\n{text}"

def _makeEntry(identifier: str, document: aDocument, settings: DocstringSettings) -> str:
	return f"{' : '.join(filter(None, (identifier, document.subtitle)))}\n{textwrap.indent(document.description, settings.docstringIndent)}"

def _makeSectionEntries(heading: str, lookupDocuments: dict[str, aDocument], settings: DocstringSettings) -> str:
	return _makeSection(heading, '\n'.join(map(_makeEntry, lookupDocuments.keys(), lookupDocuments.values(), repeat(settings))))

def make1docstring(data: Docstring, settings: DocstringSettings = settingsDocstring) -> str:
	"""Make the text of a docstring from `data`, with one line for each paragraph and entry.

	The text is not wrapped, because the width of a line depends on the column of the docstring. `wrapDocstring` wraps the text
	after the docstring has its column.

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
	boxOfParts.extend(map(_makeSection, data.sections.keys(), map(attrgetter('description'), data.sections.values()), strict=True))
	return '\n\n'.join(boxOfParts)
