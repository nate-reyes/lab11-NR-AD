"""
calculator.py
- Defines functions used to create a simple calculator

One function per operation, in order.
"""
# First example
import math
def add(a, b): 
    ans=a+b
    return ans
def subtract(a,b):
    ans=a-b
    return ans
def multiply(a,b):
    ans=a*b
    return ans
def divide(a,b):
    if a==0:
        raise ZeroDivisionError
    ans=b/a
    return ans
def logarithm(a,b):
    if b<=0:
        raise ValueError
    ans=math.log(b,a)
    return ans
def exponent(a,b):
    ans=a**b
    return ans




