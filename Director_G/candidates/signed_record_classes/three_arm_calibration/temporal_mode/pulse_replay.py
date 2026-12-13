"""Integrated output of a one-pole response for each piecewise constant input."""
from math import exp,sqrt,expm1


def segment(y, x, duration):
    d=y-x
    a=-expm1(-duration)
    e=x*x*duration+2*x*d*a-d*d*expm1(-2*duration)/2
    return x+d*exp(-duration),e


def response(rate):
    score=0
    for sign in [-1,1]:
        y=0
        n=max(1,2*rate)
        for j in range(n):
            x=(sign*sqrt(3)+(-1)**j)/2 if rate else 1
            y,e=segment(y,x,1/n)
            score+=e/2
        score+=segment(y,0,2)[1]/2
    return score


if __name__=='__main__':
    for rate in [0,1,8,128]:
        print(rate,format(response(rate),'.10f'))
