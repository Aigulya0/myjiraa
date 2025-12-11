from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Task, Comment
from .forms import TaskForm, CommentForm
from django.views.decorators.csrf import csrf_exempt
import json

def index(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'tasks/index.html', {'tasks': tasks})

def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        if request.user.is_authenticated:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.task = task
                comment.user = request.user
                comment.save()
                return redirect('task_detail', pk=task.pk)
    else:
        form = CommentForm()
    return render(request, 'tasks/task_detail.html', {'task': task, 'comment_form': form})

def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})

@csrf_exempt
def update_status(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        task_id = data.get('id')
        status = data.get('status')
        task = Task.objects.get(pk=task_id)
        task.status = status
        task.save()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})
