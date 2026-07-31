from django.shortcuts import render, redirect
from actions.models import Task

# Create your views here.


def homepage(request):
    all_tasks = Task.objects.all()
    context = {"tasks": all_tasks}
    return render(request, "index.html", context)


def addpage(request):
    if request.method == "POST":
        body = request.POST
        title = body.get("title")
        description = body.get("description")
        due_date = body.get("due_date")
        priority = body.get("priority")
        new_task = Task()
        new_task.title = title
        # new_task.title = request.POST.get('title')
        new_task.description = description
        new_task.duedate = due_date
        new_task.priority = priority
        new_task.save()
        return redirect("/")
    return render(request, "add.html")


def viewtask(request, task_id):
    selected_task = Task.objects.get(id=task_id)
    context = {"task": selected_task}
    return render(request, "detail.html", context)


def deletetask(request, task_id):
    selected_task = Task.objects.get(id=task_id)
    selected_task.delete()
    return redirect("/")


# def edittask(request, task_id):
#     selected_task = Task.objects.get(id=task_id)

#     context = {"task": selected_task}
#     if request.method == "POST":
#         baddie = request.POST
#         title = baddie.get("title")
#         description = baddie.get("description")
#         duedate = baddie.get("due_date")
#         priority = baddie.get("priority")
#         status = baddie.get("status")

#         selected_task = Task()
#         selected_task.title = title
#         selected_task.description = description
#         selected_task.duedate = duedate
#         selected_task.priority = priority
#         selected_task.status = status

#         selected_task.save()

#         return redirect("/")

#     return render(request, "add.html", context)
# ignore this