
from django.contrib import admin
from django.urls import path
#from loginapp.views import views
from loginapp.views import login_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/',login_view),
]
