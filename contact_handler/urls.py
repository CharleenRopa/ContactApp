

from django.urls import path
from . import views 

app_name = 'contact_handler'

urlpatterns = [
    path('', views.contact_list, name='homepage'),
    path('details/<int:pk>/', views.contact_detail, name='contact_detail'),
    path('add/', views.add_contact, name='add_contact'),
    path('edit/<int:pk>/', views.contact_edit, name='contact_edit'),
    path('delete/<int:pk>/', views.contact_delete, name='delete'),

]
