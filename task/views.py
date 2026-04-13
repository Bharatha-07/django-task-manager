from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

# Create your views here.


def home(request):

    filter_type = request.GET.get(pip

    if filter_type == "completed":
        tasks = Task.objects.filter(status=True)
    elif filter_type == "pending":
        tasks = Task.objects.filter(status=False)
    else:
        tasks = Task.objects.all()

    return render(
        request,
        "task/home.html",
        context={"tasks": tasks, "filter_type": filter_type or "all"},
    )
    

def add_task(request):

    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        Task.objects.create(title=title, description=description)

    return redirect("home")


def update_task(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        updated_title = request.POST.get("title")
        updated_description = request.POST.get("description")

        task.title = updated_title
        task.description = updated_description
        task.save()
        return redirect("home")

    return render(request, "task/update.html", context={"task": task})


def delete_task(request, id):

    task = get_object_or_404(Task, id=id)
    task.delete()

    return redirect("home")


def toggle_status(request, id):

    task = get_object_or_404(Task, id=id)

    # if task.status:
    #     task.status = False
    # else:
    #     task.status = True

    # simple implementation

    task.status = not task.status

    task.save()

    return redirect("home")
