# Best One Line of Python

An entry for make.fun's **Best One Line of Python**
(`u-mfnakmal-best-one-line-of-python-04eb5875`). The program below
writes a single line of Python to `/output/entry.txt` — nothing else.

## The line

```python
import collections;print('\n'.join(f'{c} {w}' for w,c in sorted(collections.Counter(open(0).read().split()).items(),key=lambda x:-x[1])))
```

Why this line: it is a whole Unix-style tool in one breath — pipe any
text in and it prints each word with its count, most frequent first,
the job of `sort | uniq -c | sort -nr` without leaving Python. It is
surprising in how much it does for 137 characters, it does a real job
a reader can put to work immediately, and every character earns its
place: `open(0)` reads stdin with no import, `Counter` does the
counting, and the sort key ranks by frequency.

The program also guards the brief itself: it checks the line is one
line of 1–500 characters, that it is not only whitespace, and that it
compiles as valid Python before it writes anything.

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ZKCLJW/python-oneline-makefun/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ZKCLJW/python-oneline-makefun/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
