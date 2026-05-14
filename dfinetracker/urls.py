
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('finance.urls')),
    path('accounts/', include('django.contrib.auth.urls'))#we get all urls which present in urls(logn, logout, password reset etc)
]
