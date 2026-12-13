# Both magnitude tails at exponent two

The fully populated homogeneous two-rail coin uses the moving shift on the line. The two sharp preparations are checked separately. Let \(u\) be the diagonal-to-off-diagonal magnitude ratio, \(v=\min(u,1/u)>0\), \(x=v^2\), \(p=2+\epsilon\) and \(m=p/2\). The unnormalized fourth-tick residual \(F\) has positive normalization divisor \((1+v^p)^4\) in each orientation.

## Limiting slopes

Set \(\phi(y)=(1-y)^2\log(1-y)\). On \(0<x\le1/1024\), after elimination by the third-tick equation, the two values of \(x^{-2}\partial_p F\) at \(p=2\) are

\[
\begin{split}
9\log3+(-24+2x)\log2-2(1-x)\log x
+[\phi(2x)+8x\phi(x/2)-(2+4x)\phi(x)]/x^2,\\
9\log3+(-12-12x+x^2)\log2+x(x-4)\log x
+4\phi(x/2)+[2\phi(2x)-(4+2x)\phi(x)]/x .
\end{split}
\]

The first line is direct. The fourth-tick nonsingleton bins have profiles \((2;3)\), \((0;1,2)\), and two copies of \((1;2,1)\). For profile \((e;j,b)\), set an absent \(b\) to zero. Its residual slope at \(p=2\) equals

\[
x^e\left[\tfrac e2\log x\,(g-j-bx^2)
+g\log|j-bx|+jbD-bx^2\log x\right],\qquad g=(j-bx)^2,
\]

where \(D=x(x-1)\log x-4x\log2-(1-x)^2\log(1-x)\). On the reciprocal branch reverse the coefficients and replace \(e\) by \(4-e-2d\), where \(d\) is the bin polynomial degree. Both sharp preparations give the same profiles.

For \(0\le y<1\),
\[
\phi(y)=-y+\tfrac32 y^2+r(y),\qquad |r(y)|\le y^3/[3(1-y)] .
\]
The logarithm series gives coefficient \(-2/[n(n-1)(n-2)]\) at every degree \(n\ge3\). Substituting the quadratic into the terms containing \(\phi\) yields \(3-3x\) and \(6x-3x^2/2\), respectively. The respective errors are at most \(4x\) and \(7x^2\). Using \(2/3<\log2<25/36\) and \(\log3>1\) from the atanh series gives strict lower bounds **8** and **1/2** for the two displayed slopes.

## Simultaneous limits

Sequences with \(v\to0\) and \(p\to2\) require a separate argument. In the exact Taylor factorizations of the eight-exponent walk audit, write \(s=v^p,\ q=v^{4-p},\ D_p=2^p-2,\ B=1+s(s-D_p)\), and \(\alpha=1/m\). The direct residual is

\[
F/v^4=2m+v^{2\epsilon}R(p,v).
\]

Every dependence of \(R\) on \(v\) is through \(s,q\) and the smooth positive-base divided Taylor remainders near \(B=1\), \(1+sX=1\), \(4+sY=4\). In fact the remainder coefficient for \(z^\beta\) about \(a>0\) is
\(\beta(\beta-1)\int_0^1(1-h)(a+h(z-a))^{\beta-2}\,dh\).
Near \((2,0)\), \(R\) and \(\partial_pR\) extend continuously to \(v=0\) because \(v^p\log v\) and \(v^{4-p}\log v\) tend uniformly to zero. Unitarity gives \(R(2,v)=-2\). A sequence of roots with \(\epsilon\ne0\) tending to \((2,0)\) would therefore obey
\[
2m\exp(2\epsilon L)=-R=2m+O(\epsilon),\qquad L=-\log v .
\]
Taking logarithms forces \(L=O(1)\), contradicting \(v\to0\).

For the reciprocal orientation \(F/s^2\) and its \(p\) derivative are likewise continuous up to the corner. The limiting expression at \(v=0\) is \(3^p-3-3(2^p-2)\). Its \(p\) derivative is \(9\log3-12\log2>0\) at \(p=2\). Since \(F(2,v)=0\), the mean value theorem excludes roots near the corner for \(\epsilon\ne0\).

These arguments exclude sequences of four-tick roots converging to any \(v\in[0,1/32]\) as \(p\to2\). At positive \(v\) in this interval all bases are strictly positive and the limiting slope bounds apply. The argument supplies an existential radius in \(p\).

The [companion checker](near_two_tail.py) requires Python with SymPy and enabled assertions.
