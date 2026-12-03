from django.urls import path
from . import views

urlpatterns = [
    path('<int:Songss_id>/', views.player, name='player'),  # Added closing > and trailing slash
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('debug/', views.debug_songs, name='debug_songs'),
]