from backprop import Value
from visualize import draw_dot


a = Value(2, _name='a')
b = Value(3, _name='b')
c = Value(4, _name='c')
f = a + b
g = c * f
h = g * a

h.backward()

draw_dot(h)
