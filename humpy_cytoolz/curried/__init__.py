# ruff: file-ignore[builtin-import-shadowing]
"""Import the curried functions of `humpyToolz.curried` from the old location.

(AI generated docstring)

Code that imports from `humpy_cytoolz.curried` still works. In new code, import from
`humpyToolz.curried`, which has the documentation.

Modules
-------
operator
	Import the functions of the standard module `operator`, curried where that is useful.
"""

from __future__ import annotations

from humpyToolz.curried import (
	accumulate, apply, assoc, assoc_in, comp, complement, compose, compose_left, concat, concatv, cons, count, countby, curry, diff, dissoc,
	do, drop, excepts, filter, first, flip, frequencies, get, get_in, groupby, identity, interleave, interpose, isdistinct, isiterable,
	itemfilter, itemmap, iterate, join, juxt, keyfilter, keymap, last, map, mapcat, memoize, merge, merge_sorted, merge_with, nth, operator,
	partial, partition, partition_all, partitionby, peek, peekn, pipe, pluck, random_sample, reduce, reduceby, remove, second, sliding_window,
	sorted, tail, take, take_nth, thread_first, thread_last, topk, unique, update_in, valfilter, valmap)
