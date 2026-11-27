
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('items/', views.item_list, name='item_list'),
    path('add-item/', views.add_item, name='add_item'),
    path('register/', views.student_register, name='student_register'),

    path('login/', views.student_login, name='student_login'),

    path('logout/', views.student_logout, name='student_logout'),

    path('dashboard/', views.student_dashboard,
         name='student_dashboard'),

]

