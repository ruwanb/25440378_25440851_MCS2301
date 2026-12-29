# Type-correct under static scoping, but dynamic scoping finds a bool for x
# expect ast: (let x 1 (fun f n (+ n x) (let x true (call f 1))))
# expect check: OK
# expect static: 2
# expect dynamic: RUNTIME ERROR: right side of + must be int, but got bool
let x = 1 in
let fun f(n) = n + x in
let x = true in
f(1)
