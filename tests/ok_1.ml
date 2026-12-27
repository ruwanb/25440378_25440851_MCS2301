# Exclusive or on two variables
# expect ast: (let a true (let b false (if (xor a b) 1 0)))
# expect check: OK
# expect static: 1
# expect dynamic: 1
let a = true in
let b = false in
if a xor b then 1 else 0