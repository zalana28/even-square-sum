"""Sum of the squares of the even integers on one line.

The grader places a single ``<id>.in`` file in ``/input`` holding one line
of space-separated decimal integers (1 to 500,000 of them, each up to
1,000 digits, optionally negative).  The answer -- the exact sum of the
squares of the even integers, odd integers ignored, 0 when there are no
even integers -- is written as a decimal number plus a line feed to
``/output/<id>.out`` with the same id.

Approach
--------
The whole input is read as bytes and split on whitespace.  Parity is
decided from the last byte of each token before any conversion: the
ASCII code of ``'0'`` is 48, an even number, so a digit byte is even
exactly when the digit itself is even, and a decimal integer is even
exactly when its last digit is.  Odd tokens (half the line, typically)
therefore never pay for an ``int()`` conversion, which matters most for
the 100-to-1,000-digit values.  Even tokens are converted with Python's
exact big integers and squared; squares of long tokens (more than 18
bytes, where conversion starts to cost) are memoised by token, so a
line built from a few repeated large values converts each distinct
value once.  Short tokens skip the cache, where a dict lookup would
cost more than the conversion it saves.

``INPUT_DIR`` / ``OUTPUT_DIR`` environment variables may override the
fixed ``/input`` and ``/output`` directories; the grader sets neither.
"""

import os
import sys

# Integers may have 1,000 digits and the answer about 2,006; raise the
# int<->str digit cap well past both so conversion can never refuse.
sys.set_int_max_str_digits(10000)

# Tokens longer than this many bytes (sign included) get their square
# memoised: at that size an int() conversion costs more than a dict
# lookup, while shorter tokens convert faster than they can be cached.
CACHE_MIN_TOKEN_BYTES = 18


def even_square_sum(data: bytes) -> int:
    """Return the sum of squares of the even integers in ``data``."""
    total = 0
    square_cache = {}
    for token in data.split():
        # Last byte even <=> last digit even <=> the integer is even.
        # This also covers 0 and negative evens: "-2" ends in '2'.
        if token[-1] & 1:
            continue  # odd: ignored, never converted
        if len(token) > CACHE_MIN_TOKEN_BYTES:
            square = square_cache.get(token)
            if square is None:
                value = int(token)
                square = value * value
                square_cache[token] = square
            total += square
        else:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    input_dir = os.environ.get("INPUT_DIR", "/input")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")

    # The grader leaves exactly one file in the input directory.
    names = sorted(
        name for name in os.listdir(input_dir) if name.endswith(".in")
    )
    if not names:
        names = sorted(os.listdir(input_dir))
    input_name = names[0]
    stem = input_name[:-3] if input_name.endswith(".in") else input_name

    with open(os.path.join(input_dir, input_name), "rb") as handle:
        data = handle.read()

    # No newline handling is needed here: bytes.split() in
    # even_square_sum() treats a missing final newline, a CRLF ending,
    # and any run of spaces/tabs between tokens all the same way, so
    # the last integer is counted whether or not the line is terminated.
    answer = even_square_sum(data)

    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, stem + ".out")
    with open(output_path, "wb") as handle:
        handle.write(str(answer).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
