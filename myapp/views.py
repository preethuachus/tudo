from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .form import TaskForm


def create(request):
    tasks = Task.objects.all().order_by('-created')
    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create')   # redirect back to same page

    return render(request, 'create.html', {
        'tasks': tasks,
        'form': form
    })


def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('create')


def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('create')
