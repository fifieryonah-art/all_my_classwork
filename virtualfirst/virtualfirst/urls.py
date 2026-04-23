"""
URL configuration for virtualfirst project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
#from davidapp.views import indexPage
from davidapp import views as davidapp_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", davidapp_views.indexPage),
    path("about/", davidapp_views.aboutPage),
    path("home/",davidapp_views.homePage),
    path("add/", davidapp_views.addPage),
    path("login/", davidapp_views.loginPage),
    path("logout/", davidapp_views.logoutPage),
    path("taxes/", davidapp_views.taxesPage),
]
