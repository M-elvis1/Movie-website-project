from django.urls import path
from .import views

urlpatterns=[
    path('', views.home, name='home'),
    path('movie/', views.movie_list, name='movie_list'),
    path('add/', views.add, name='add'),
]