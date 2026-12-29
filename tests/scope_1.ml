# The function's free variable is rebound before the call
# expect ast: (let base 10 (fun wrap n (% n base) (let base 4 (call wrap 27))))
# expect check: OK
# expect static: 7
# expect dynamic: 3
let base = 10 in
let fun wrap(n) = n % base in
let base = 4 in
wrap(27)
