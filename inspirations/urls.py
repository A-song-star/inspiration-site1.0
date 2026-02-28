from django.urls import path
from . import views

urlpatterns = [
    path('', views.inspiration_list, name='list'),
    path('<int:pk>/', views.inspiration_detail, name='detail'),
]

from .views import InspirationListAPI, InspirationDetailAPI

urlpatterns = [
    path('', views.inspiration_list, name='list'),
    path('<int:pk>/', views.inspiration_detail, name='detail'),
    # API 路径
    path('api/', InspirationListAPI.as_view(), name='api_list'),
    path('api/<int:pk>/', InspirationDetailAPI.as_view(), name='api_detail'),
]