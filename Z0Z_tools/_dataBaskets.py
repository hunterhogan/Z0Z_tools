from __future__ import annotations

from dataclasses import dataclass
from itertools import chain
from operator import attrgetter
from typing import TYPE_CHECKING
import dataclasses

if TYPE_CHECKING:
	from hunterMakesPy import identifierDotAttribute

@dataclass(slots=True)
class aDocument:
	"""Text of one part of a docstring, and whether AI wrote it."""

	description: str
	"""The text. New lines are kept, and `wrapDocstring` wraps each long line."""
	subtitle: str = ''
	"""In an entry of `Parameters` or `Returns`, the type and the default that follow the identifier and the colon. Without a subtitle,
	the entry has no colon."""
	AIgenerated: bool = True
	"""Whether AI wrote `description`."""

@dataclass(slots=True)
class Docstring:
	"""Data to make a docstring, one field for each part."""

	identifier: identifierDotAttribute
	"""The fully qualified identifier of the method, class, function, variable, or module."""
	summary: aDocument
	"""One sentence on one line that says what the reader can do with the object."""
	introduction: aDocument | None = None
	"""Prose that explains what the object does, the values involved, and the outcome, so that the reader understands the
	object before the entries. New lines permitted."""
	Parameters: dict[str, aDocument] = dataclasses.field(default_factory=dict[str, aDocument])
	"""Parameter identifiers mapped to their entries. New lines permitted, but discouraged."""
	Returns: dict[str, aDocument] = dataclasses.field(default_factory=dict[str, aDocument])
	"""Identifiers returned mapped to their entries. If a value is returned without an identifier, create a descriptive proxy
	identifier. New lines permitted, but discouraged."""
	sections: dict[str, aDocument] = dataclasses.field(default_factory=dict[str, aDocument])
	"""Headings of the sections after `Raises` mapped to their text, in the order of the docstring, such as 'See Also', a topic
	such as 'Async Context', 'Examples', and 'References'. The text is kept as written."""
	Raises: dict[str, aDocument] = dataclasses.field(default_factory=dict[str, aDocument])
	"""Exception classes mapped to their entries. An entry needs only the `description`: the condition that raises the exception.
	The section is before `sections` in the docstring."""

	@property
	def AIgenerated(self) -> bool:
		"""Whether AI wrote any part of the docstring, so that the docstring has the authorship marker."""
		return any(map(attrgetter('AIgenerated'), chain(
			[self.summary]
			, filter(None, [self.introduction])
			, self.Parameters.values()
			, self.Returns.values()
			, self.Raises.values()
			, self.sections.values()
		)))

@dataclass(slots=True)
class DocstringSettings:
	"""Choose the authorship marker, the indentation, and the width of the docstrings of one package.

	(AI generated docstring)

	You can give the same `DocstringSettings` to `make1docstring` and `wrapDocstring`, so that both
	functions make docstrings for the same package. If a package has more settings, it can use a
	subclass of `DocstringSettings`.
	"""

	docstringAIgenerated: str = '(AI generated docstring)'
	"""The authorship marker of a docstring if AI wrote any part of it.

	(AI generated docstring)

	An empty `str` omits the marker.
	"""
	docstringIndent: str = '    '
	"""One level of indentation in the text from `make1docstring` and in the module that receives it.

	(AI generated docstring)

	`wrapDocstring` uses it to count the levels of indentation. `ast.unparse` indents a module with
	four spaces.
	"""
	docstringIndentation: str = '\t'
	"""One level of indentation inside a docstring after `wrapDocstring` changes the docstring.

	(AI generated docstring)
	"""
	docstringTabSize: int = 4
	"""The columns of one level of indentation, which count against `docstringWidth`.

	(AI generated docstring)
	"""
	docstringWidth: int = 102
	"""The maximum width of a line that `wrapDocstring` wraps, including its indentation.

	(AI generated docstring)
	"""
