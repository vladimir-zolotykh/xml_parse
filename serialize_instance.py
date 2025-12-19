#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
import json


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if isinstance(other, Point):
            return self.__dict__ == other.__dict__
        return False


def serialize_insance(obj):
    d = {"__classname__": type(obj).__name__}
    d.update(vars(obj))
    return d


def deserialize_object(d):
    clsname = d.pop("__classname__", None)
    if clsname:
        cls = globals()[clsname]
        obj = cls.__new__(cls)
        for name, val in d.items():
            setattr(obj, name, val)
    return obj


if __name__ == "__main__":
    p1 = Point(1, 2)
    json_str = json.dumps(serialize_insance(p1))
    p2 = deserialize_object(json.loads(json_str))
    assert p1 == p2
