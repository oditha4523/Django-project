from django.urls import path
from . import views

urlpatterns = [
    # List all tasks (home page)
    path('', views.task_list, name='task_list'),
    
    # Create a new task
    path('create/', views.task_create, name='task_create'),
    
    # View task detail
    path('<int:pk>/', views.task_detail, name='task_detail'),
    
    # Update a task
    path('<int:pk>/edit/', views.task_update, name='task_update'),
    
    # Delete a task
    path('<int:pk>/delete/', views.task_delete, name='task_delete'),
]
