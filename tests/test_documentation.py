from __future__ import annotations

from tests import assertEqualTo
from tests.dataSamples.docstrings import docstringRectangle, textRectangle
from Z0Z_tools.documentation import aDocument, Docstring, DocstringSettings, make1docstring, settingsDocstring, wrapDocstring
import ast
import pytest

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
