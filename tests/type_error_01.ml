# Boolean argument to a function
# expect ast: (fun double n (* n 2) (call double true))
# expect check: TYPE ERROR: argument of double must be int, but got bool
let fun double(n) = n * 2 in
double(true)
