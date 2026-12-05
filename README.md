# Advent of Code

All my Advent of Code solutions in one repo. Each year looks like:

```
YEAR/
  input/        puzzle inputs (gitignored; download your own)
  <language>/   solutions, one folder per language used that year
```

Files are named by day: solutions `NN.ext` (Lean/Clojure use `Day01.lean` /
`day01.clj`, since their module names can't start with a digit), inputs
`input/NN.txt` (extras like `NN-test.txt`), 2020 answers `output/NN-P.out`.

Solutions read their input from `../input/`, so run them from inside the
language folder (for 2024 and 2025, from the Lean/Clojure project root, which is that folder).

| Year | Languages | Previously |
|------|-----------|------------|
| 2020 | [OCaml](2020/ocaml) (answers in [`output/`](2020/output)) | [Tevqoon/Advent-of-code](https://github.com/Tevqoon/Advent-of-code) |
| 2021 | [Racket](2021/racket), [Python](2021/python), [Haskell](2021/haskell) | [Tevqoon/RacketOfCode](https://github.com/Tevqoon/RacketOfCode) |
| 2022 | [Racket](2022/racket), [Python](2022/python), [Haskell](2022/haskell) | [Tevqoon/aoc-22](https://github.com/Tevqoon/aoc-22) |
| 2023 | [Haskell](2023/haskell) | [Tevqoon/Koledar-2023-kode-adventa](https://github.com/Tevqoon/Koledar-2023-kode-adventa) |
| 2024 | [Lean 4](2024/lean) | [Tevqoon/AoC-2024---Lean](https://github.com/Tevqoon/AoC-2024---Lean) |
| 2025 | [Clojure](2025/clojure) | local only |
| 2026 | [Python](2026/python), [Haskell](2026/haskell) | local only |

The full commit history of each original repo is preserved, rewritten onto
these paths (`git log -- 2023/`).
