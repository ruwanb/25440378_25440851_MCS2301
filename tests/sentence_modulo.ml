# Test sentence 3: % and * share one left-associative level
# expect ast: (+ (* (% 7 3) 2) 1)
# expect check: OK
# expect static: 3
# expect dynamic: 3
7 % 3 * 2 + 1
