from django.contrib import admin
from django.contrib import admin
from django.urls import path
from vaishuapp.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path('add-two/', add_view, name = "add" ),
    path('circle/<int:num1>/', circle_area_view,),
    path('sub/', sub_view , name = "sub" ),
    path('mul/', mul_view , name = "mul" ),
    path('div/', div_view , name = "div" ),
    path('fibo/<int:n>/', fibonacci_view , name = "fibo" ),
    path('oddeven/<int:num>/', odd_even_view, name="odd_even"),

]