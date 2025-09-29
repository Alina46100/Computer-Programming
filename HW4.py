from sympy import *
var("x")
print(limit(((x+1)**0.5-1)/x,x,0))#Q1
print(diff(x*sin(x**2+1),x,1))#Q2
print(integrate((x+2)/sqrt(2*x+1), (x, 0, 4)))#Q3 變數變換integrate((x+2)/sqrt(2*x+1), (x, 0, 4))
i=integrate((exp(-x**2)),(x,0,oo))
print(integrate((exp(-(x**2))),(x,0,oo)))#Q4
print(integrate(2*x/(x**2-1),x))#Q5
print(log(x).series(x, 1, 4))#Q6
