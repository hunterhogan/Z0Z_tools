"""Store `Docstring` samples and their text.

(AI generated docstring)

Consumers do not mutate these samples.
"""
from __future__ import annotations

from Z0Z_tools.documentation import aDocument, Docstring

docstringRectangle: Docstring = Docstring(
	'getArea'
	, summary=aDocument('Compute the area of a rectangle.')
	, introduction=aDocument('You can use the area to compare the amount of paint that each wall needs, '
		'or to find the price of a floor, because shops sell paint and floors by area.')
	, Parameters={
		'width': aDocument('The length of the horizontal side.', 'float')
		, 'height': aDocument('The length of the vertical side.', 'float')
	}
	, Returns={'area': aDocument('The product of `width` and `height`.', 'float')}
)

textRectangle: str = """Compute the area of a rectangle.

(AI generated docstring)

You can use the area to compare the amount of paint that each wall needs, or to find the price of a floor, because shops sell paint and floors by area.

Parameters
----------
width : float
    The length of the horizontal side.
height : float
    The length of the vertical side.

Returns
-------
area : float
    The product of `width` and `height`."""
"""`docstringRectangle` with one line for each paragraph and entry."""
