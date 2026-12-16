from collections.abc import Callable, Hashable, Iterable, Mapping, MutableMapping
from humpy_cytoolz.theTypes import CanGetSetitem
from optype import CanBool, CanGetitem
from optype.typing import AnyIterable, EmptyIterable
from typing import Any, Literal, overload, TypeGuard
from typing_extensions import TypeIs

__all__ = ('assoc', 'assoc_in', 'dissoc', 'get_in', 'itemfilter', 'itemmap', 'keyfilter', 'keymap', 'merge', 'merge_with', 'update_in', 'valfilter', 'valmap')

@overload
def assoc[K: Hashable, V](d: Mapping[K, V], key: K, value: V, factory: Callable[[], dict[K, V]] = dict) -> dict[K, V]:
    ...

@overload
def assoc[K: Hashable, V](d: Mapping[K, V], key: K, value: V, factory: Callable[[], MutableMapping[K, V]]) -> MutableMapping[K, V]:
    ...

@overload
def assoc_in[K1: Hashable, KeyPath: Hashable, V1, Value](
	d: Mapping[K1, V1], keys: tuple[KeyPath], value: Value
) -> dict[K1 | KeyPath, V1 | Value]: ...

@overload
def assoc_in[K1: Hashable, K2: Hashable, V2, Value](
	d: Mapping[K1, Mapping[K2, V2]], keys: tuple[K1, K2], value: Value
) -> dict[K1, Mapping[K2, V2 | Value]]: ...

@overload
def assoc_in[K1: Hashable, K2: Hashable, K3: Hashable, V3, Value](
	d: Mapping[K1, Mapping[K2, Mapping[K3, V3]]], keys: tuple[K1, K2, K3], value: Value
) -> dict[K1, Mapping[K2, Mapping[K3, V3 | Value]]]: ...

@overload
def assoc_in(d: Mapping[Any, object], keys: AnyIterable[Hashable], value: object) -> dict[Any, Any]: ...

@overload
def assoc_in[MappingResult: MutableMapping[Any, Any]](
	d: Mapping[Any, object], keys: AnyIterable[Hashable], value: object, factory: Callable[[], MappingResult]
) -> MappingResult: ...

@overload
def dissoc[K: Hashable, V](d: Mapping[K, V], *keys: K, factory: Callable[[], dict[K, V]] = dict) -> dict[K, V]:
    ...

@overload
def dissoc[K: Hashable, V](d: Mapping[K, V], *keys: K, factory: Callable[[], MutableMapping[K, V]]) -> MutableMapping[K, V]:
    ...

@overload
def get_in[Collection](keys: EmptyIterable, coll: Collection, default: object = None, no_default: CanBool = False) -> Collection:
    ...

@overload
def get_in[Key0, Value](keys: tuple[Key0], coll: CanGetitem[Key0, Value], default: object, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Value](keys: tuple[Key0], coll: CanGetitem[Key0, Value], default: object = None, *, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Value](keys: tuple[Key0, Key1], coll: Mapping[Key0, Mapping[Key1, Value]], default: object, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Value](keys: tuple[Key0, Key1], coll: Mapping[Key0, Mapping[Key1, Value]], default: object = None, *, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Value](keys: tuple[Key0, Key1], coll: CanGetitem[Key0, CanGetSetitem[Key1, Value]], default: object, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Value](keys: tuple[Key0, Key1], coll: CanGetitem[Key0, CanGetitem[Key1, Value]], default: object, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Value](keys: tuple[Key0, Key1], coll: CanGetitem[Key0, CanGetSetitem[Key1, Value]], default: object = None, *, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Value](keys: tuple[Key0, Key1], coll: CanGetitem[Key0, CanGetitem[Key1, Value]], default: object = None, *, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Key2, Value](keys: tuple[Key0, Key1, Key2], coll: Mapping[Key0, Mapping[Key1, Mapping[Key2, Value]]], default: object, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Key2, Value](keys: tuple[Key0, Key1, Key2], coll: Mapping[Key0, Mapping[Key1, Mapping[Key2, Value]]], default: object = None, *, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Key2, Value](keys: tuple[Key0, Key1, Key2], coll: CanGetitem[Key0, CanGetitem[Key1, CanGetitem[Key2, Value]]], default: object, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Key2, Value](keys: tuple[Key0, Key1, Key2], coll: CanGetitem[Key0, CanGetitem[Key1, CanGetitem[Key2, Value]]], default: object = None, *, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Key2, Key3, Value](keys: tuple[Key0, Key1, Key2, Key3], coll: Mapping[Key0, Mapping[Key1, Mapping[Key2, Mapping[Key3, Value]]]], default: object, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Key2, Key3, Value](keys: tuple[Key0, Key1, Key2, Key3], coll: Mapping[Key0, Mapping[Key1, Mapping[Key2, Mapping[Key3, Value]]]], default: object = None, *, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Key2, Key3, Value](keys: tuple[Key0, Key1, Key2, Key3], coll: CanGetitem[Key0, CanGetitem[Key1, CanGetitem[Key2, CanGetitem[Key3, Value]]]], default: object, no_default: Literal[True]) -> Value: ...
@overload
def get_in[Key0, Key1, Key2, Key3, Value](keys: tuple[Key0, Key1, Key2, Key3], coll: CanGetitem[Key0, CanGetitem[Key1, CanGetitem[Key2, CanGetitem[Key3, Value]]]], default: object = None, *, no_default: Literal[True]) -> Value: ...

@overload
def get_in[Key0, Value, Value_default](keys: tuple[Key0], coll: CanGetitem[Key0, Value], default: Value_default, no_default: CanBool = False) -> Value | Value_default:
    ...

@overload
def get_in[Key0, Value](keys: tuple[Key0], coll: CanGetitem[Key0, Value], default: None = None, no_default: CanBool = False) -> Value | None:
    ...

@overload
def get_in[Key0, Key1, Value, Value_default](keys: tuple[Key0, Key1], coll: Mapping[Key0, Mapping[Key1, Value]], default: Value_default, no_default: CanBool = False) -> Value | Value_default:
    ...

@overload
def get_in[Key0, Key1, Value](keys: tuple[Key0, Key1], coll: Mapping[Key0, Mapping[Key1, Value]], default: None = None, no_default: CanBool = False) -> Value | None:
    ...

@overload
def get_in[Key0, Key1, Value, Value_default](keys: tuple[Key0, Key1], coll: CanGetitem[Key0, CanGetSetitem[Key1, Value]], default: Value_default, no_default: CanBool = False) -> Value | Value_default:
    ...

@overload
def get_in[Key0, Key1, Value](keys: tuple[Key0, Key1], coll: CanGetitem[Key0, CanGetSetitem[Key1, Value]], default: None = None, no_default: CanBool = False) -> Value | None:
    ...

@overload
def get_in[Key0, Key1, Value, Value_default](keys: tuple[Key0, Key1], coll: CanGetitem[Key0, CanGetitem[Key1, Value]], default: Value_default, no_default: CanBool = False) -> Value | Value_default:
    ...

@overload
def get_in[Key0, Key1, Value](keys: tuple[Key0, Key1], coll: CanGetitem[Key0, CanGetitem[Key1, Value]], default: None = None, no_default: CanBool = False) -> Value | None:
    ...

@overload
def get_in[Key0, Key1, Key2, Value, Value_default](keys: tuple[Key0, Key1, Key2], coll: Mapping[Key0, Mapping[Key1, Mapping[Key2, Value]]], default: Value_default, no_default: CanBool = False) -> Value | Value_default:
    ...

@overload
def get_in[Key0, Key1, Key2, Value](keys: tuple[Key0, Key1, Key2], coll: Mapping[Key0, Mapping[Key1, Mapping[Key2, Value]]], default: None = None, no_default: CanBool = False) -> Value | None:
    ...

@overload
def get_in[Key0, Key1, Key2, Value, Value_default](keys: tuple[Key0, Key1, Key2], coll: CanGetitem[Key0, CanGetitem[Key1, CanGetitem[Key2, Value]]], default: Value_default, no_default: CanBool = False) -> Value | Value_default:
    ...

@overload
def get_in[Key0, Key1, Key2, Value](keys: tuple[Key0, Key1, Key2], coll: CanGetitem[Key0, CanGetitem[Key1, CanGetitem[Key2, Value]]], default: None = None, no_default: CanBool = False) -> Value | None:
    ...

@overload
def get_in[Key0, Key1, Key2, Key3, Value, Value_default](keys: tuple[Key0, Key1, Key2, Key3], coll: Mapping[Key0, Mapping[Key1, Mapping[Key2, Mapping[Key3, Value]]]], default: Value_default, no_default: CanBool = False) -> Value | Value_default:
    ...

@overload
def get_in[Key0, Key1, Key2, Key3, Value](keys: tuple[Key0, Key1, Key2, Key3], coll: Mapping[Key0, Mapping[Key1, Mapping[Key2, Mapping[Key3, Value]]]], default: None = None, no_default: CanBool = False) -> Value | None:
    ...

@overload
def get_in[Key0, Key1, Key2, Key3, Value, Value_default](keys: tuple[Key0, Key1, Key2, Key3], coll: CanGetitem[Key0, CanGetitem[Key1, CanGetitem[Key2, CanGetitem[Key3, Value]]]], default: Value_default, no_default: CanBool = False) -> Value | Value_default:
    ...

@overload
def get_in[Key0, Key1, Key2, Key3, Value](keys: tuple[Key0, Key1, Key2, Key3], coll: CanGetitem[Key0, CanGetitem[Key1, CanGetitem[Key2, CanGetitem[Key3, Value]]]], default: None = None, no_default: CanBool = False) -> Value | None:
    ...

@overload
def get_in(keys: AnyIterable[object], coll: object, default: object = None, no_default: CanBool = False) -> Any:
    ...

@overload
def itemfilter[K0: Hashable, V0, K1: Hashable, V1](predicate: Callable[[tuple[K0, V0]], TypeIs[tuple[K1, V1]]], d: Mapping[K0, V0], factory: Callable[[], dict[K1, V1]] = dict) -> dict[K1, V1]:
    ...

@overload
def itemfilter[K0: Hashable, V0, K1: Hashable, V1](predicate: Callable[[tuple[K0, V0]], TypeGuard[tuple[K1, V1]]], d: Mapping[K0, V0], factory: Callable[[], dict[K1, V1]] = dict) -> dict[K1, V1]:
    ...

@overload
def itemfilter[K0: Hashable, V0](predicate: Callable[[tuple[K0, V0]], bool], d: Mapping[K0, V0], factory: Callable[[], dict[K0, V0]] = dict) -> dict[K0, V0]:
    ...

@overload
def itemfilter[K0: Hashable, V0, K1: Hashable, V1](predicate: Callable[[tuple[K0, V0]], TypeIs[tuple[K1, V1]]], d: Mapping[K0, V0], factory: Callable[[], MutableMapping[K1, V1]]) -> MutableMapping[K1, V1]:
    ...

@overload
def itemfilter[K0: Hashable, V0, K1: Hashable, V1](predicate: Callable[[tuple[K0, V0]], TypeGuard[tuple[K1, V1]]], d: Mapping[K0, V0], factory: Callable[[], MutableMapping[K1, V1]]) -> MutableMapping[K1, V1]:
    ...

@overload
def itemfilter[K0: Hashable, V0](predicate: Callable[[tuple[K0, V0]], bool], d: Mapping[K0, V0], factory: Callable[[], MutableMapping[K0, V0]]) -> MutableMapping[K0, V0]:
    ...

@overload
def itemmap[K0: Hashable, V0, K1: Hashable, V1](func: Callable[[tuple[K0, V0]], tuple[K1, V1]], d: Mapping[K0, V0], factory: Callable[[], dict[K1, V1]] = dict) -> dict[K1, V1]:
    ...

@overload
def itemmap[K0: Hashable, V0, K1: Hashable, V1](func: Callable[[tuple[K0, V0]], tuple[K1, V1]], d: Mapping[K0, V0], factory: Callable[[], MutableMapping[K1, V1]]) -> MutableMapping[K1, V1]:
    ...

@overload
def keyfilter[K0: Hashable, K1: Hashable, V](predicate: Callable[[K0], TypeIs[K1]], d: Mapping[K0, V], factory: Callable[[], dict[K1, V]] = dict) -> dict[K1, V]:
    ...

@overload
def keyfilter[K0: Hashable, K1: Hashable, V](predicate: Callable[[K0], TypeGuard[K1]], d: Mapping[K0, V], factory: Callable[[], dict[K1, V]] = dict) -> dict[K1, V]:
    ...

@overload
def keyfilter[K0: Hashable, V](predicate: Callable[[K0], bool], d: Mapping[K0, V], factory: Callable[[], dict[K0, V]] = dict) -> dict[K0, V]:
    ...

@overload
def keyfilter[K0: Hashable, K1: Hashable, V](predicate: Callable[[K0], TypeIs[K1]], d: Mapping[K0, V], factory: Callable[[], MutableMapping[K1, V]]) -> MutableMapping[K1, V]:
    ...

@overload
def keyfilter[K0: Hashable, K1: Hashable, V](predicate: Callable[[K0], TypeGuard[K1]], d: Mapping[K0, V], factory: Callable[[], MutableMapping[K1, V]]) -> MutableMapping[K1, V]:
    ...

@overload
def keyfilter[K0: Hashable, V](predicate: Callable[[K0], bool], d: Mapping[K0, V], factory: Callable[[], MutableMapping[K0, V]]) -> MutableMapping[K0, V]:
    ...

@overload
def keymap[K0: Hashable, K1: Hashable, V](func: Callable[[K0], K1], d: Mapping[K0, V], factory: Callable[[], dict[K1, V]] = dict) -> dict[K1, V]:
    ...

@overload
def keymap[K0: Hashable, K1: Hashable, V](func: Callable[[K0], K1], d: Mapping[K0, V], factory: Callable[[], MutableMapping[K1, V]]) -> MutableMapping[K1, V]:
    ...

@overload
def merge[K: Hashable, V](*dicts: Mapping[K, V], factory: Callable[[], dict[K, V]] = dict) -> dict[K, V]:
    ...

@overload
def merge[K: Hashable, V](*dicts: Mapping[K, V], factory: Callable[[], MutableMapping[K, V]]) -> MutableMapping[K, V]:
    ...

@overload
def merge[K: Hashable, V](dicts: Iterable[Mapping[K, V]], /, *, factory: Callable[[], dict[K, V]] = dict) -> dict[K, V]:
    ...

@overload
def merge[K: Hashable, V](dicts: Iterable[Mapping[K, V]], /, *, factory: Callable[[], MutableMapping[K, V]]) -> MutableMapping[K, V]:
    ...

@overload
def merge_with[V, ValueResult, K: Hashable](func: Callable[[list[V]], ValueResult], *dicts: Mapping[K, V], factory: Callable[[], dict[K, ValueResult]] = dict) -> dict[K, ValueResult]:
    ...

@overload
def merge_with[V, ValueResult, K: Hashable](func: Callable[[list[V]], ValueResult], *dicts: Mapping[K, V], factory: Callable[[], MutableMapping[K, ValueResult]]) -> MutableMapping[K, ValueResult]:
    ...

@overload
def merge_with[V, ValueResult, K: Hashable](func: Callable[[list[V]], ValueResult], dicts: Iterable[Mapping[K, V]], /, *, factory: Callable[[], dict[K, ValueResult]] = dict) -> dict[K, ValueResult]:
    ...

@overload
def merge_with[V, ValueResult, K: Hashable](func: Callable[[list[V]], ValueResult], dicts: Iterable[Mapping[K, V]], /, *, factory: Callable[[], MutableMapping[K, ValueResult]]) -> MutableMapping[K, ValueResult]:
    ...

@overload
def update_in[K1: Hashable, KeyPath: Hashable, V1, Value](
	d: Mapping[K1, V1], keys: tuple[KeyPath], func: Callable[[V1 | None], Value], default: None = None
) -> dict[K1 | KeyPath, V1 | Value]: ...

@overload
def update_in[K1: Hashable, KeyPath: Hashable, V1, Value_default, Value](
	d: Mapping[K1, V1], keys: tuple[KeyPath], func: Callable[[V1 | Value_default], Value], default: Value_default
) -> dict[K1 | KeyPath, V1 | Value]: ...

@overload
def update_in[K1: Hashable, K2: Hashable, V2, Value](
	d: Mapping[K1, Mapping[K2, V2]], keys: tuple[K1, K2], func: Callable[[V2 | None], Value], default: None = None
) -> dict[K1, Mapping[K2, V2 | Value]]: ...

@overload
def update_in[K1: Hashable, K2: Hashable, V2, Value_default, Value](
	d: Mapping[K1, Mapping[K2, V2]], keys: tuple[K1, K2], func: Callable[[V2 | Value_default], Value], default: Value_default
) -> dict[K1, Mapping[K2, V2 | Value]]: ...

@overload
def update_in[K1: Hashable, K2: Hashable, K3: Hashable, V3, Value](
	d: Mapping[K1, Mapping[K2, Mapping[K3, V3]]], keys: tuple[K1, K2, K3], func: Callable[[V3 | None], Value], default: None = None
) -> dict[K1, Mapping[K2, Mapping[K3, V3 | Value]]]: ...

@overload
def update_in[K1: Hashable, K2: Hashable, K3: Hashable, V3, Value_default, Value](
	d: Mapping[K1, Mapping[K2, Mapping[K3, V3]]], keys: tuple[K1, K2, K3], func: Callable[[V3 | Value_default], Value], default: Value_default
) -> dict[K1, Mapping[K2, Mapping[K3, V3 | Value]]]: ...

@overload
def update_in(d: Mapping[Any, object], keys: AnyIterable[Hashable], func: Callable[[Any], object], default: object = None) -> dict[Any, Any]: ...

@overload
def update_in[MappingResult: MutableMapping[Any, Any]](
	d: Mapping[Any, object], keys: AnyIterable[Hashable], func: Callable[[Any], object], default: object, factory: Callable[[], MappingResult]
) -> MappingResult: ...

@overload
def update_in[MappingResult: MutableMapping[Any, Any]](
	d: Mapping[Any, object], keys: AnyIterable[Hashable], func: Callable[[Any], object], default: object = None, *, factory: Callable[[], MappingResult]
) -> MappingResult: ...

@overload
def valfilter[K: Hashable, V0, V1](predicate: Callable[[V0], TypeIs[V1]], d: Mapping[K, V0], factory: Callable[[], dict[K, V1]] = dict) -> dict[K, V1]:
    ...

@overload
def valfilter[K: Hashable, V0, V1](predicate: Callable[[V0], TypeGuard[V1]], d: Mapping[K, V0], factory: Callable[[], dict[K, V1]] = dict) -> dict[K, V1]:
    ...

@overload
def valfilter[K: Hashable, V0](predicate: Callable[[V0], bool], d: Mapping[K, V0], factory: Callable[[], dict[K, V0]] = dict) -> dict[K, V0]:
    ...

@overload
def valfilter[K: Hashable, V0, V1](predicate: Callable[[V0], TypeIs[V1]], d: Mapping[K, V0], factory: Callable[[], MutableMapping[K, V1]]) -> MutableMapping[K, V1]:
    ...

@overload
def valfilter[K: Hashable, V0, V1](predicate: Callable[[V0], TypeGuard[V1]], d: Mapping[K, V0], factory: Callable[[], MutableMapping[K, V1]]) -> MutableMapping[K, V1]:
    ...

@overload
def valfilter[K: Hashable, V0](predicate: Callable[[V0], bool], d: Mapping[K, V0], factory: Callable[[], MutableMapping[K, V0]]) -> MutableMapping[K, V0]:
    ...

@overload
def valmap[V0, V1, K: Hashable](func: Callable[[V0], V1], d: Mapping[K, V0], factory: Callable[[], dict[K, V1]] = dict) -> dict[K, V1]:
    ...

@overload
def valmap[V0, V1, K: Hashable](func: Callable[[V0], V1], d: Mapping[K, V0], factory: Callable[[], MutableMapping[K, V1]]) -> MutableMapping[K, V1]:
    ...
