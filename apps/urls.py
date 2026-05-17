from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('app/<slug:slug>/', views.app_view, name='app_view'),
    path('api/apps/', views.api_apps_view, name='api_apps'),
    path('api/app-visited/<slug:slug>/', views.api_app_visited, name='api_app_visited'),
    path('app/weather/data/', views.weather_data_view, name='weather_data'),
]
