from __future__ import annotations

from importlib import import_module
from itertools import chain, product as CartesianProduct
from tests.dataSamples.identifiers import lookupIdentifiersNamespace
import pytest

@pytest.mark.parametrize('logicalPathModule, identifier', tuple(chain.from_iterable(map(CartesianProduct
	, zip(lookupIdentifiersNamespace), lookupIdentifiersNamespace.values(), strict=True))))
def test_namespaces(logicalPathModule: str, identifier: str) -> None:
	logicalPathHumpyToolz: str = logicalPathModule.replace('humpy_cytoolz', 'humpyToolz').replace('Z0Z_tools', 'humpyToolz')
	assert getattr(import_module(logicalPathModule), identifier) is getattr(import_module(logicalPathHumpyToolz), identifier), (
		f'`{logicalPathModule}.{identifier}` is not the object `{logicalPathHumpyToolz}.{identifier}`.')
