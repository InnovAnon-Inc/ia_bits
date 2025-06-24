# ia_bits

## Overview

The `ia_bits` module provides functions for manipulating binary data using bit arrays. It includes functionality for packing and unpacking bit strings, rotating bit arrays, and checking for rotations between two integers. This module is particularly useful in applications involving low-level data manipulation and cryptography.

### Features

- **Packing and Unpacking**: Convert a `bitarray` to an integer and vice versa.
- **Bit Rotation**: Rotate the contents of a `bitarray` to the left.
- **Rotation Check**: Determine if one integer is a rotation of another.

## Functions

### `pack_bitstring(bitarr: bitarray, n: int) -> int`

Converts a `bitarray` to an integer representation. The function asserts that unpacking the integer returns the original `bitarray`.

### `unpack_bitstring(bitstring: int, n: int) -> bitarray`

Converts an integer back to a `bitarray` of a specified length.

### `rotate(l: bitarray, i: int) -> bitarray`

Rotates the contents of the given `bitarray` `l` to the left by `i` positions.

### `is_rotation(s1: int, s2: int) -> bool`

Checks if the integer `s2` is a rotation of the integer `s1`.

## Usage

To use the module, you can run the script directly, which includes example calculations:

```python
if __name__ == '__main__':
    from bitarray import bitarray

    # Example of packing and unpacking a bitarray
    bits = bitarray('1101')
    packed = pack_bitstring(bits, len(bits))
    print("Packed:", packed)  # Output: Packed: 13

    unpacked = unpack_bitstring(packed, len(bits))
    print("Unpacked:", unpacked)  # Output: Unpacked: bitarray('1101')

    # Example of rotating a bitarray
    rotated = rotate(bits, 2)
    print("Rotated:", rotated)  # Output: Rotated: bitarray('0111')

    # Example of checking for rotation
    is_rotated = is_rotation(13, 7)  # 13 (1101) rotated is 7 (0111)
    print("Is rotation:", is_rotated)  # Output: Is rotation: True
```

## Requirements

This module requires the `bitarray` library. You can install it using pip:

```bash
pip install bitarray
```

## Author

This module is developed by InnovAnon, Inc.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

-- you.com
