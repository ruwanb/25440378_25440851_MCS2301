# A let variable is not visible outside its body
# expect ast: (+ (let x 1 x) x)
# expect check: TYPE ERROR: undeclared variable x
(let x = 1 in x) + x
