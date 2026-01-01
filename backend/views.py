from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Task


# CREATE - Display form and handle new task creation
def task_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        status = request.POST.get('status', 'pending')
        
        if title:
            Task.objects.create(
                title=title,
                description=description,
                status=status
            )
            messages.success(request, 'Task created successfully!')
            return redirect('task_list')
        else:
            messages.error(request, 'Title is required!')
    
    return render(request, 'backend/task_form.html', {'action': 'Create'})


# READ - List all tasks
def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'backend/task_list.html', {'tasks': tasks})


# READ - View single task detail
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, 'backend/task_detail.html', {'task': task})


# UPDATE - Edit existing task
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        status = request.POST.get('status', 'pending')
        
        if title:
            task.title = title
            task.description = description
            task.status = status
            task.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('task_detail', pk=task.pk)
        else:
            messages.error(request, 'Title is required!')
    
    return render(request, 'backend/task_form.html', {'task': task, 'action': 'Update'})


# DELETE - Remove a task
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')
        return redirect('task_list')
    
    return render(request, 'backend/task_confirm_delete.html', {'task': task})
