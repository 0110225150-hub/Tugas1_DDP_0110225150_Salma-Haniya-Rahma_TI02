from django.contrib import admin
from django.urls import path
from profilePage.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('home/', home),
    path('about/home/', home),
    path('home/about/home', home),
    path('about/', about),
    path('home/about/', about),
    path('gallery/', gallery),
    path('home/gallery/', gallery),
    path('about/gallery/', gallery),
    path('home/about/gallery', gallery),
]
