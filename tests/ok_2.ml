# Modulo keeps the sign of the left operand
# expect ast: (fun rem n (% n 2) (+ (call rem 7) (* (call rem (- 0 7)) 10)))
# expect check: OK
# expect static: -9
# expect dynamic: -9
let fun rem(n) = n % 2 in
rem(7) + rem(0 - 7) * 10