from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('goofy/', views.goofy, name='goofy'),
    path('formal/', views.formal, name='formal'),
    path('message/',views.message,name='message')
]