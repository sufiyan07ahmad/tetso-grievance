# grievances/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Web Pages
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('registry/', views.registry_view, name='registry'),
    path('submit/', views.submit_view, name='submit'),
    
    # API
    path('api/grievances/', views.grievance_api, name='grievance_api'),
]