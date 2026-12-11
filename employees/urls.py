from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('search/', views.search, name='search'),
    path('employees/', views.show_all, name='show_all'),
    path('update/<int:emp_id>/', views.update, name='update'),
    path('delete/<int:emp_id>/', views.delete, name='delete'),

]