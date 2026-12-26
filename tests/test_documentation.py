from __future__ import annotations

from tests import assertEqualTo
from tests.dataSamples.docstrings import docstringRectangle, textRectangle
from Z0Z_tools import (
	aDocument, Docstring, DocstringSettings, make1docstring, settingsDocstring, wrapDocstring, wrapDocstrings)
import ast
import pytest
#=SIN= `subprocess`: `wrapDocstrings` raises `CalledProcessError`, and only this module defines it.
# ruff: ignore[suspicious-subprocess-import]
import subprocess

@pytest.mark.parametrize('data, expected', (
	pytest.param(Docstring('north', aDocument('Go north.', AIgenerated=False)), False, id='AIgeneratedNothing')
	, pytest.param(Docstring('north', aDocument('Go north.')), True, id='summary')
	, pytest.param(Docstring('north', aDocument('Go north.', AIgenerated=False), aDocument('Avoid the south.')), True, id='introduction')
	, pytest.param(Docstring('north', aDocument('Go north.', AIgenerated=False)
		, Parameters={'east': aDocument('Degrees.', AIgenerated=False), 'west': aDocument('Miles.')}), True, id='Parameters')
	, pytest.param(Docstring('north', aDocument('Go north.', AIgenerated=False), Returns={'west': aDocument('Miles.')}), True, id='Returns')
	, pytest.param(Docstring('north', aDocument('Go north.', AIgenerated=False), Raises={'ValueError': aDocument('If lost.')}), True, id='Raises')
	, pytest.param(Docstring('north', aDocument('Go north.', AIgenerated=False), sections={'See Also': aDocument('south')}), True, id='sections')
	, pytest.param(Docstring('north', aDocument('Go north.', AIgenerated=False), aDocument('Avoid the south.', AIgenerated=False)
		, {'east': aDocument('Degrees.', AIgenerated=False)}, {'west': aDocument('Miles.', AIgenerated=False)}
		, {'See Also': aDocument('south', AIgenerated=False)}, {'ValueError': aDocument('If lost.', AIgenerated=False)}), False, id='AIgeneratedNothingEveryPart')
))
def test_DocstringAIgenerated(data: Docstring, expected: bool) -> None:
	assert data.AIgenerated is expected, f'`{data!r}.AIgenerated` is not `{expected}`.'

@pytest.mark.parametrize('data, settings, expected', (
	pytest.param(docstringRectangle, settingsDocstring, textRectangle, id='docstringRectangle-settingsDocstring')
	, pytest.param(Docstring('north', aDocument('Go north.')), settingsDocstring, 'Go north.\n\n(AI generated docstring)', id='summary-settingsDocstring')
	, pytest.param(Docstring('north', aDocument('Go north.')), DocstringSettings(docstringAIgenerated='(AI wrote this docstring)')
		, 'Go north.\n\n(AI wrote this docstring)', id='summary-markerChanged')
	, pytest.param(Docstring('north', aDocument('Go north.')), DocstringSettings(docstringAIgenerated=''), 'Go north.', id='summary-markerAbsent')
	, pytest.param(Docstring('north', aDocument('Go north.', AIgenerated=False)), settingsDocstring, 'Go north.', id='AIgeneratedNothing-settingsDocstring')
	, pytest.param(Docstring('north', aDocument('Go north.', AIgenerated=False), aDocument('Avoid the south.', AIgenerated=False)
		, {'east': aDocument('Degrees.\nNot radians.', 'int', AIgenerated=False), 'speed': aDocument('Knots.', AIgenerated=False)}
		, {'west': aDocument('Miles.', 'float', AIgenerated=False)}
		, {'See Also': aDocument('south', AIgenerated=False), 'Examples': aDocument('```python\nnorth(\n    13)\n```', AIgenerated=False)}
		, {'ValueError': aDocument('If lost.', AIgenerated=False)}), DocstringSettings(docstringIndent='  ')
		, 'Go north.\n\nAvoid the south.\n\nParameters\n----------\neast : int\n  Degrees.\n  Not radians.\nspeed\n  Knots.\n\n'
		'Returns\n-------\nwest : float\n  Miles.\n\nRaises\n------\nValueError\n  If lost.\n\n'
		'See Also\n--------\nsouth\n\nExamples\n--------\n```python\nnorth(\n    13)\n```', id='everyPart-indent2Spaces')
))
def test_make1docstring(data: Docstring, settings: DocstringSettings, expected: str) -> None:
	assertEqualTo(make1docstring(data, settings), expected, make1docstring.__name__, data, settings)

@pytest.mark.parametrize('value, col_offset, settings, expected', (
	pytest.param(textRectangle, 4, settingsDocstring, 'Compute the area of a rectangle.\n\n(AI generated docstring)\n\n'
		'You can use the area to compare the amount of paint that each wall needs, or to find the price of\n'
		'a floor, because shops sell paint and floors by area.\n\n'
		'Parameters\n----------\nwidth : float\n\tThe length of the horizontal side.\nheight : float\n\tThe length of the vertical side.\n\n'
		'Returns\n-------\narea : float\n\tThe product of `width` and `height`.\n', id='textRectangle-column4-settingsDocstring')
	, pytest.param((textFibonacci := 'Go north.\n\n13 21 34 55 89'), 0, DocstringSettings(docstringWidth=14), 'Go north.\n\n13 21 34 55 89\n', id='textFibonacci-column0-width14')
	, pytest.param(textFibonacci, 4, DocstringSettings(docstringWidth=14), 'Go north.\n\n13 21 34\n55 89\n', id='textFibonacci-column4-width14')
	, pytest.param(textFibonacci, 8, DocstringSettings(docstringWidth=14), 'Go north.\n\n13 21\n34 55\n89\n', id='textFibonacci-column8-width14')
	, pytest.param(textFibonacci, 4, DocstringSettings(docstringTabSize=8, docstringWidth=14)
		, 'Go north.\n\n13 21\n34 55\n89\n', id='textFibonacci-column4-tabSize8')
	, pytest.param((textEntryFibonacci := 'Go north.\n\neast : int\n    13 21 34 55 89'), 0, DocstringSettings(docstringWidth=14)
		, 'Go north.\n\neast : int\n\t13 21 34\n\t55 89\n', id='entryFibonacci-column0-width14')
	, pytest.param(textEntryFibonacci, 0, DocstringSettings(docstringIndentation='    ', docstringWidth=14)
		, 'Go north.\n\neast : int\n    13 21 34\n    55 89\n', id='entryFibonacci-column0-indentationSpaces')
	, pytest.param(textEntryFibonacci, 0, DocstringSettings(docstringTabSize=8, docstringWidth=14)
		, 'Go north.\n\neast : int\n\t13 21\n\t34 55\n\t89\n', id='entryFibonacci-column0-tabSize8'
		, marks=pytest.mark.xfail(strict=True
			, reason='`wrapDocstring` counts the characters of `docstringIndent`, not `docstringTabSize`, for the indentation of a line.'))
	, pytest.param('Go north.\n\n```python\nnorth(13, 21,\n    34, 55, 89)\n```\n13 21 34 55 89', 4, DocstringSettings(docstringWidth=14)
		, 'Go north.\n\n```python\nnorth(13, 21,\n\t34, 55, 89)\n```\n13 21 34\n55 89\n', id='fence-column4-width14')
	, pytest.param('Go north, then go east, and then go north again.\n\n13 21', 4, DocstringSettings(docstringWidth=14)
		, 'Go north, then go east, and then go north again.\n\n13 21\n', id='summaryLong-column4-width14')
	, pytest.param('Go north, then go east, and then go north again.', 4, DocstringSettings(docstringWidth=14)
		, 'Go north, then go east, and then go north again.', id='line1-column4-width14')
	, pytest.param(144, 4, settingsDocstring, 144, id='integer144-column4-settingsDocstring')
	, pytest.param(b'13\n21', 4, settingsDocstring, b'13\n21', id='bytesLines2-column4-settingsDocstring')
))
def test_wrapDocstring(value: str | bytes | int, col_offset: int, settings: DocstringSettings, expected: str | bytes | int) -> None:
	astConstant: ast.Constant = ast.Constant(value, col_offset=col_offset)
	assert wrapDocstring(astConstant, settings) is astConstant, f'{wrapDocstring.__name__}(...) did not return `{astConstant = }`.'
	assertEqualTo(astConstant.value, expected, wrapDocstring.__name__, value, settings, col_offset=col_offset)

markParametrizeWrapDocstrings: pytest.MarkDecorator = pytest.mark.parametrize('pythonSource, settings, expected', (
	pytest.param('"""Go north.\n\n13 21 34 55 89 144 233 377\n"""\n', (settingsWidth26 := DocstringSettings(docstringWidth=26))
		, '"""Go north.\n\n13 21 34 55 89 144 233 377\n"""\n', id='moduleFibonacci-column0')
	, pytest.param((sourceFibonacciColumn4 := 'def north():\n\t"""Go north.\n\n\t13 21 34 55 89 144 233 377\n\t"""\n'), settingsWidth26
		, 'def north():\n\t"""Go north.\n\n\t13 21 34 55 89 144 233\n\t377\n\t"""\n', id='functionFibonacci-column4')
	, pytest.param('class compass:\n\tdef north(self):\n\t\t"""Go north.\n\n\t\t13 21 34 55 89 144 233 377\n\t\t"""\n', settingsWidth26
		, 'class compass:\n\tdef north(self):\n\t\t"""Go north.\n\n\t\t13 21 34 55 89 144\n\t\t233 377\n\t\t"""\n'
		, id='methodFibonacci-column8')
	, pytest.param(sourceFibonacciColumn4, DocstringSettings(docstringTabSize=8, docstringWidth=26)
		, 'def north():\n\t"""Go north.\n\n\t13 21 34 55 89 144\n\t233 377\n\t"""\n', id='functionFibonacci-column4-tabSize8')
	, pytest.param((sourceEntryFibonacci := 'def north(east):\n\t"""Go north.\n\n\tParameters\n\t----------\n\teast : int\n'
		'\t\t13 21 34 55 89 144 233 377\n\t"""\n'), settingsWidth26
		, 'def north(east):\n\t"""Go north.\n\n\tParameters\n\t----------\n\teast : int\n\t\t13 21 34 55 89 144\n\t\t233 377\n\t"""\n'
		, id='entryFibonacci-column4')
	, pytest.param(sourceEntryFibonacci, DocstringSettings(docstringTabSize=8, docstringWidth=26)
		, 'def north(east):\n\t"""Go north.\n\n\tParameters\n\t----------\n\teast : int\n\t\t13 21 34\n\t\t55 89 144\n\t\t233 377\n\t"""\n'
		, id='entryFibonacci-column4-tabSize8')
	, pytest.param((sourceEntryHeadingAbsent := 'def north(east):\n\t"""Go north.\n\n\teast : int\n\t\t13 21 34 55 89 144 233 377\n\t"""\n')
		, settingsWidth26, sourceEntryHeadingAbsent, id='entryHeadingAbsent-column4')
	, pytest.param(f'def getArea(width, height):\n    """{textRectangle}"""\n', DocstringSettings(docstringIndentation='    ')
		, 'def getArea(width, height):\n    """Compute the area of a rectangle.\n\n    (AI generated docstring)\n\n'
		'    You can use the area to compare the amount of paint that each wall needs, or to find the price of\n'
		'    a floor, because shops sell paint and floors by area.\n\n'
		'    Parameters\n    ----------\n    width : float\n        The length of the horizontal side.\n'
		'    height : float\n        The length of the vertical side.\n\n'
		'    Returns\n    -------\n    area : float\n        The product of `width` and `height`.\n    """\n'
		, id='textRectangle-column4-indentationSpaces')
	, pytest.param('def north():\n\t"""Go north.\n\n\t```python\n\tif x:\n\t  y\n\tnorth(13,  21, 34, 55, 89,\n\t      144)\n\t```\n'
		'\t13 21 34 55 89 144 233 377\n\t"""\n', settingsWidth26
		, 'def north():\n\t"""Go north.\n\n\t```python\n\tif x:\n\t  y\n\tnorth(13,  21, 34, 55, 89,\n\t      144)\n\t```\n'
		'\t13 21 34 55 89 144 233\n\t377\n\t"""\n', id='fence-column4')
	, pytest.param('def north(east):\n\t"""Go north.\n\n\tParameters\n\t----------\n\teast : int\n\t\t13 21 34 55 89 144 233 377\n\n'
		'\t\t```python\n\t\tif x:\n\t\t  y\n\t\t```\n\t"""\n', settingsWidth26
		, 'def north(east):\n\t"""Go north.\n\n\tParameters\n\t----------\n\teast : int\n\t\t13 21 34 55 89 144\n\t\t233 377\n\n'
		'\t\t```python\n\t\tif x:\n\t\t  y\n\t\t```\n\t"""\n', id='entryFence-column4')
	, pytest.param('class compass:\n\teast: int = 13\n\t"""Go east.\n\n13 21 34 55 89 144 233 377\n\n'
		'```python\nif x:\n  y\n```"""\n\tsouth: int = 21\n'
		, settingsWidth26
		, 'class compass:\n\teast: int = 13\n\t"""Go east.\n\n\t13 21 34 55 89 144 233\n\t377\n\n'
		'\t```python\n\tif x:\n\t  y\n\t```\n\t"""\n\tsouth: int = 21\n'
		, id='attributeUnindented-column4')
	, pytest.param('def north():\n\t"""Go north.\n\n\t13 21\n\t34 55 89\n\t144\n\t233 377\n\t"""\n', settingsWidth26
		, 'def north():\n\t"""Go north.\n\n\t13 21 34 55 89 144 233\n\t377\n\t"""\n', id='paragraphLines4-column4')
	, pytest.param('"""Go north.\n\n13 21\n34 55 89\n144\n233 377 610\n"""\n', settingsWidth26
		, '"""Go north.\n\n13 21 34 55 89 144 233 377\n610\n"""\n', id='moduleParagraphLines4-column0')
	, pytest.param('def north(east):\n\t"""Go north.\n\n\tParameters\n\t----------\n\teast : int\n\t\t13 21\n\t\t34 55\n\t"""\n', settingsWidth26
		, 'def north(east):\n\t"""Go north.\n\n\tParameters\n\t----------\n\teast : int\n\t\t13 21 34 55\n\t"""\n', id='entryLines2-column4')
	, pytest.param((sourceSummary := 'def north():\n\t"""Go north."""\n'), settingsWidth26, sourceSummary, id='summary-column4')
	, pytest.param('def north():\n\t"""Go north, then go up and then east."""\n', settingsWidth26
		, 'def north():\n\t"""Go north, then go\n\tup and then east.\n\t"""\n', id='summaryLong-column4')
	, pytest.param('def 北():\n\t"""Go 北.\n\n\tΔελφοί Θήβα Σπάρτη Κόρινθος\n\t"""\n\treturn \'Λάρισα\'\n', settingsWidth26
		, 'def 北():\n\t"""Go 北.\n\n\tΔελφοί Θήβα Σπάρτη\n\tΚόρινθος\n\t"""\n\treturn \'Λάρισα\'\n', id='textGreekCities-column4')
	, pytest.param((sourceStringsAndCode := 'compass = """Go north.\n\n13 21 34 55 89 144 233 377 610  \n  987"""\n'
		'south = ( 13,21,  34, 55, 89,\n      144 )  # 233 377 610 987\n'
		'east = compass.join("""Go east.\n\n13 21 34 55 89 144 233 377 610""")\n'
		'def west():\n\tb"""Go west.\n\n13 21 34 55 89 144 233 377 610"""\n'
		"def north(south='13 21 34 55 89 144 233 377'):\n")
		+ '\t"""Go north.\n\n\t13 21 34 55 89 144 233 377\n\t"""\n', settingsWidth26
		, sourceStringsAndCode + '\t"""Go north.\n\n\t13 21 34 55 89 144 233\n\t377\n\t"""\n', id='stringsAndCode-column4')
))

@pytest.mark.parametrize(markParametrizeWrapDocstrings.args[0], (
	*markParametrizeWrapDocstrings.args[1]
	, pytest.param('class compass:\n\teast: int = 13\n\t"""Go east.\n\n13 21\n"""\n', settingsDocstring
		, 'class compass:\n\teast: int = 13\n\t"""Go east.\n\n\t13 21\n\t"""\n', id='attributeQuotesUnindented-column4'
		, marks=pytest.mark.xfail(strict=True
			, reason='`pydocfmt` does not change the indentation of closing quotes that are already on their own line.'))
	, pytest.param('def north(east):\n\t"""Go north.\n\n\tParameters\n\t----------\n\teast : int\n'
		'\t\t13 21\n\n\t\t34 55 89 144 233 377 610\n\t"""\n'
		, DocstringSettings(docstringWidth=26)
		, 'def north(east):\n\t"""Go north.\n\n\tParameters\n\t----------\n\teast : int\n'
		'\t\t13 21\n\n\t\t34 55 89 144 233\n\t\t377 610\n\t"""\n'
		, id='entryParagraphs2-column4'
		, marks=pytest.mark.xfail(strict=True, reason='`pydocfmt` does not wrap the text of an entry after its first paragraph.'))
))
def test_wrapDocstrings(pythonSource: str, settings: DocstringSettings, expected: str) -> None:
	assertEqualTo(wrapDocstrings(pythonSource, settings), expected, wrapDocstrings.__name__, pythonSource, settings)

@markParametrizeWrapDocstrings
def test_wrapDocstringsSecondCall(pythonSource: str, settings: DocstringSettings, expected: str) -> None:
	assertEqualTo(wrapDocstrings(wrapDocstrings(pythonSource, settings), settings), expected
		, wrapDocstrings.__name__, pythonSource, settings)

@pytest.mark.parametrize('pythonSource, settings, expected', (
	pytest.param('def north():\n\t"""Go north.\n\n\tKraków Łódź Gdańsk Toruń Poznań\n\t"""\n', DocstringSettings(docstringWidth=26)
		, 'def north():\n\t"""Go north.\n\n\tKraków Łódź Gdańsk\n\tToruń Poznań\n\t"""\n', id='textPolishCities-column4'),
))
def test_wrapDocstringsEncoding(monkeypatch: pytest.MonkeyPatch, pythonSource: str, settings: DocstringSettings, expected: str) -> None:
	"""Wrap text that is not ASCII while the environment gives Python an encoding other than UTF-8 for the standard streams.

	(AI generated docstring)
	"""
	monkeypatch.setenv('LC_ALL', 'C')
	monkeypatch.setenv('PYTHONCOERCECLOCALE', '0')
	monkeypatch.setenv('PYTHONUTF8', '0')
	assertEqualTo(wrapDocstrings(pythonSource, settings), expected, wrapDocstrings.__name__, pythonSource, settings)

@pytest.mark.parametrize('pythonSource, expected', (
	pytest.param('def north(:\n\t"""Go north."""\n', subprocess.CalledProcessError, id='parenthesisOpen'),
))
def test_wrapDocstringsError(pythonSource: str, expected: type[Exception]) -> None:
	with pytest.raises(expected):
		wrapDocstrings(pythonSource)
