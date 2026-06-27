import sympy as sp
from sympy.plotting import plot_implicit

x, y = sp.symbols('x y')

expr = (x**2 + y**2 - 1)**3 - x**2 * y**3

plot_implicit(
    expr,
    (x, -1.5, 1.5),
    (y, -1.5, 1.5),
    title="❤️ Mathematical Heart (Symbolic Plot)"
)