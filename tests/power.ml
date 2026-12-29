# Test sentence 1: ^ is right-associative, - is left-associative
# expect ast: (- (- (^ 2 (^ 3 2)) 4) (* 1 8))
# expect check: OK
# expect static: 500
# expect dynamic: 500
2 ^ 3 ^ 2 - 4 - 1 * 8
