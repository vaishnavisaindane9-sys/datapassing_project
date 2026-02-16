import math
from  django.shortcuts import render,HttpResponse


# Create your views here.

def add_view(request):
    a = 5
    b = 10
    result = a + b 
    return HttpResponse(f"the result of {a} + {b} is {result}")




def circle_area_view(request,num1):
    r = 5
    area = math.pi * r * r
    return HttpResponse(f"the area of circle with radius {r} is {area}")



def sub_view(request):
    a = 20
    b = 10
    result = a - b
    return HttpResponse(f"the result of {a} - {b} is {result}")



def mul_view(request):
    a = 6
    b = 7
    result = a * b
    return HttpResponse(f"the result of {a} * {b} is {result}")



def div_view(request):
    a = 20
    b = 4
    result = a / b
    return HttpResponse(f"the result of {a} / {b} is {result}")



def fibonacci_view(request,n):
    a = 0
    b = 1
    series = []

    for i in range(n):
        series.append(a)
        a, b = b, a + b

    return HttpResponse(f"fibonacci series up to {n} terms: {series}")



def odd_even_view(request, num):
    if num % 2 == 0:
        result = "even"
    else:
        result = "odd"
        return HttpResponse(f"The number {num} is {result}")    