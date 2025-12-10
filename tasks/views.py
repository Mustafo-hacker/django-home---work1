from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from django.contrib.auth.models import User


# Create your views here.

def home(request):
    query = request.GET.get('q')  
    if query:
        task = Task.objects.filter(title__icontains=query)
    else:
        task = Task.objects.all()

    context = {
        'task': task,
        'query': query
    }
    return render(request, 'home.html', context)


def add_task(request):
    if request.method == "GET":
        users = User.objects.all()  
        return render(request, 'add.html', {'users': users})

    elif request.method == "POST":
        user_id = request.POST.get('user')
        title = request.POST.get('title')
        description = request.POST.get('description')
        due_date = request.POST.get('due_date')
        image = request.FILES.get('image')

        Task.objects.create(
            user=User.objects.get(id=user_id),
            title=title,
            description=description,
            due_date=due_date,
            image=image
        )

        return redirect('home')

def edit_task(request, pk):
    task = Task.objects.filter(id=pk).first()
    users = User.objects.all()

    if request.method == "GET":
        return render(request, 'edit.html', {
            'task': task,
            'users': users
        })

    elif request.method == "POST":
        user_id = request.POST.get('user')
        task.user = User.objects.get(id=user_id)
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.due_date = request.POST.get('due_date')

        if request.FILES.get('image'):
            task.image = request.FILES.get('image')

        task.save()

        return redirect('home')


def confirm_delete(request, pk):
    task = Task.objects.filter(id=pk).first()

    if request.method == "POST":
        task.delete()
        return redirect('/')

    return render(request, 'confirm_delete.html', {'task': task})

