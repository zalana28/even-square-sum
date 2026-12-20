[![](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
![](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/zalana28/even-square-sum/rank.svg)
![](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/zalana28/even-square-sum/reward.svg)

# First-to-Pass Even-Square Sum

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` (Python 3.13, standard library only) reads the single
`/input/<id>.in` file the grader provides — one line of 1 to 500,000
space-separated integers, each up to 1,000 digits and possibly negative —
and writes the exact sum of the squares of the even integers (0 and
negative evens included, odds ignored, 0 when there are none) as a
decimal number plus a line feed to `/output/<id>.out`.

## Approach

- Read the input as bytes and split on whitespace.
- Decide parity from each token's last byte before converting anything:
  ASCII `'0'` is 48 (even), so a digit byte is even exactly when the
  digit is, and an integer is even exactly when its last digit is. Odd
  tokens — including 1,000-digit ones — are skipped without an `int()`
  conversion.
- Convert even tokens with Python's exact big integers and add their
  squares. Squares of long tokens (over 18 bytes) are memoised by token,
  so lines built from a few repeated large values convert each distinct
  value once; short tokens skip the cache, where a lookup would cost
  more than the conversion.
- `sys.set_int_max_str_digits(10000)` keeps the 1,000-digit inputs and
  the roughly 2,006-digit answer safely inside the conversion cap.

This keeps the largest shapes (500,000 small integers, 4,000 integers of
100–1,000 digits, 250,000 all-odd integers) at a small fraction of the
per-test time limits, with exact arithmetic throughout — no floating
point and no fixed-width overflow anywhere.

## License

MIT — see [LICENSE](LICENSE).
