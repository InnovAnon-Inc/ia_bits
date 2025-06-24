#! /usr/bin/env python
# cython: language_level=3
# distutils: language=c++

from typing   import Iterable

from bitarray import bitarray

def pack_bitstring(bitarr:bitarray, n:int) -> int:
    res = bitarr.to01()
    res = int(res, 2)
    assert unpack_bitstring(res, n) == bitarr
    return res

def unpack_bitstring(bitstring:int, n:int) -> bitarray:
    return bitarray(map(int, format(bitstring, f'0{n}b')))

def rotate(l:bitarray, i:int)->bitarray:
    return l[i:] + l[0:i]

def is_rotation(s1: int, s2: int) -> bool:
    n:int = len(bin(s1)) - 2
    for _ in range(n):
        if s1 == s2:
            return True
        s2 = ((s2 << 1) & ((1 << n) - 1)) | (s2 >> (n - 1))  # Perform rotation
    return False

__author__:str = 'InnovAnon, Inc.' # NOQA
