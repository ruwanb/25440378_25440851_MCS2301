# The calling function's parameter hides the outer variable
# expect ast: (let step 1 (fun next n (+ n step) (fun twice step (call next (call next step)) (call twice 5))))
# expect check: OK
# expect static: 7
# expect dynamic: 15
let step = 1 in
let fun next(n) = n + step in
let fun twice(step) = next(next(step)) in
twice(5)
