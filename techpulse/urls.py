"""
URL configuration for techpulse project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('aitools.urls')),
    path('news/', include('technews.urls')),
]
