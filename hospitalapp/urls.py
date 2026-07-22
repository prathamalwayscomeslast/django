from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('add/', views.add_patient, name='add'),

    path('edit/<int:pk>/', views.edit_patient, name='edit'),

    path('delete/<int:pk>/', views.delete_patient, name='delete'),

    path('welcome/', views.welcome, name='welcome'),

]