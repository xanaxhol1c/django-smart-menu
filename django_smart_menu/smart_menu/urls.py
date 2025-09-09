from django.urls import path
from . import views

app_name = 'smart_menu'

urlpatterns = [
    path('', views.index, name='index'),
    path('about-us/', views.about_us, name='about-us'),
    path('about-us/founding/', views.founding, name='founding'),
    path('about-us/founding/1/', views.founding, name='founding'),
    path('contacts/', views.founding, name='founding'),
]
