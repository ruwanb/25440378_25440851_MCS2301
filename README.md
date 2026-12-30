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
YouTube: (https://youtu.be/QCVzfE_GJ8Y)

## Requirements
Python 3.10 or later, standard library only

## Running the tests
All tests, writing `results.txt`:

    python run_tests.py --cmd "python minilang.py"

Public tests only (use another output file, so `results.txt` is not overwritten):

    python run_tests.py tests/public --out public_results.txt

## Running each test

Exclusive or on two variables:

    python minilang.py ast tests/ok_1.ml
    python minilang.py check tests/ok_1.ml
    python minilang.py run tests/ok_1.ml --scope=static
    python minilang.py run tests/ok_1.ml --scope=dynamic

Modulo keeps the sign of the left operand:

    python minilang.py ast tests/ok_2.ml
    python minilang.py check tests/ok_2.ml
    python minilang.py run tests/ok_2.ml --scope=static
    python minilang.py run tests/ok_2.ml --scope=dynamic

Comparisons cannot be chained:

    python minilang.py ast tests/parse_error_01.ml

Missing 'then' in a conditional:

    python minilang.py ast tests/parse_error_02.ml

Test sentence 1: ^ is right-associative, - is left-associative:

    python minilang.py ast tests/power.ml
    python minilang.py check tests/power.ml
    python minilang.py run tests/power.ml --scope=static
    python minilang.py run tests/power.ml --scope=dynamic

Division by zero:

    python minilang.py ast tests/runtime_error_01.ml
    python minilang.py check tests/runtime_error_01.ml
    python minilang.py run tests/runtime_error_01.ml --scope=static
    python minilang.py run tests/runtime_error_01.ml --scope=dynamic

Negative exponent:

    python minilang.py ast tests/runtime_error_02.ml
    python minilang.py check tests/runtime_error_02.ml
    python minilang.py run tests/runtime_error_02.ml --scope=static
    python minilang.py run tests/runtime_error_02.ml --scope=dynamic

Type-correct under static scoping, but dynamic scoping finds a bool for x:

    python minilang.py ast tests/runtime_error_03.ml
    python minilang.py check tests/runtime_error_03.ml
    python minilang.py run tests/runtime_error_03.ml --scope=static
    python minilang.py run tests/runtime_error_03.ml --scope=dynamic

The function's free variable is rebound before the call:

    python minilang.py ast tests/scope_1.ml
    python minilang.py check tests/scope_1.ml
    python minilang.py run tests/scope_1.ml --scope=static
    python minilang.py run tests/scope_1.ml --scope=dynamic

The calling function's parameter hides the outer variable:

    python minilang.py ast tests/scope_2.ml
    python minilang.py check tests/scope_2.ml
    python minilang.py run tests/scope_2.ml --scope=static
    python minilang.py run tests/scope_2.ml --scope=dynamic

Test sentence 3: % and * share one left-associative level:

    python minilang.py ast tests/sentence_modulo.ml
    python minilang.py check tests/sentence_modulo.ml
    python minilang.py run tests/sentence_modulo.ml --scope=static
    python minilang.py run tests/sentence_modulo.ml --scope=dynamic

Test sentence 2: xor binds tighter than or, looser than and:

    python minilang.py ast tests/sentence_xor.ml
    python minilang.py check tests/sentence_xor.ml
    python minilang.py run tests/sentence_xor.ml --scope=static
    python minilang.py run tests/sentence_xor.ml --scope=dynamic

Boolean argument to a function:

    python minilang.py ast tests/type_error_01.ml
    python minilang.py check tests/type_error_01.ml

A let variable is not visible outside its body:

    python minilang.py ast tests/type_error_02.ml
    python minilang.py check tests/type_error_02.ml

Precedence of + - * / and a single ^:

    python minilang.py ast tests/public/01_arithmetic.ml
    python minilang.py check tests/public/01_arithmetic.ml
    python minilang.py run tests/public/01_arithmetic.ml --scope=static
    python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic

let, if, comparison and boolean operators:

    python minilang.py ast tests/public/02_let_if.ml
    python minilang.py check tests/public/02_let_if.ml
    python minilang.py run tests/public/02_let_if.ml --scope=static
    python minilang.py run tests/public/02_let_if.ml --scope=dynamic

Static vs dynamic scoping (the example in the assignment brief):

    python minilang.py ast tests/public/03_scoping.ml
    python minilang.py check tests/public/03_scoping.ml
    python minilang.py run tests/public/03_scoping.ml --scope=static
    python minilang.py run tests/public/03_scoping.ml --scope=dynamic

Branches of an if have different types:

    python minilang.py ast tests/public/04_type_error.ml
    python minilang.py check tests/public/04_type_error.ml

Missing 'in' after the let binding:

    python minilang.py ast tests/public/05_parse_error.ml
