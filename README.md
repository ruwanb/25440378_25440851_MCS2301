# MiniLang: MCS2301 Group Assignment

## Members
- Selvasothy Anuraj, 25440378
- R D M S R Bandara, 25440851

## Variant
d1 = 8, d2 = 1
- `^` is right-associative
- Construct A: `xor`
- Construct B: `%`

## Video
YouTube: (to be added)

## Requirements
Python 3.10 or later, standard library only

## Running the tests
    python run_tests.py
    python run_tests.py tests/public

## Running each test
    python minilang.py ast tests/power.ml
    python minilang.py check tests/power.ml
    python minilang.py run tests/power.ml --scope=static
    python minilang.py run tests/power.ml --scope=dynamic