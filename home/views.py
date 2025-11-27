from django.shortcuts import render,redirect,get_object_or_404
from.models import Task

from django.http import HttpResponse
def home(request):
    try:
        task=Task.objects.filter(is_completed=False).order_by('-updates_at')
        completedtasks=Task.objects.filter(is_completed=True).order_by("-updates_at")
        context={
            "task":task,
            "completedtasks":completedtasks
        }
        return render(request,"home.html",context)
    except  Exception as e:
        return HttpResponse(f"!!page not found due to {e}")
def addtask(request):
   try:
       if request.method == 'POST':
           task=request.POST.get('task')
           
           Task.objects.create(task=task)
           return redirect("home")           
   except Exception as E:
       return HttpResponse(f'an error occured named as{E}')
def completed(request, pk):
    try:
        task=get_object_or_404(Task,pk=pk)
        task.is_completed=True
        task.save()
        return redirect("home")
    
    except Exception as d:
        return HttpResponse(f"an error occured {d}"
                            )
        
def delete(request,pk):
    try:
        task=get_object_or_404(Task,pk=pk)
        task.delete()
        
        return redirect("home")
    except Exception as E:
        return HttpResponse(f"an error occured {E}"
                            )
def edit(request,pk):
    try:
        get_task=get_object_or_404(Task,pk=pk)
        if request.method == "POST":
            task=request.POST.get("task")
            get_task.task=task
            get_task.save()
            return redirect('home')
        else:
            context={
                'get_task':get_task
            }
        return render(request ,"Edit.html" ,context)
    except Exception:
        return HttpResponse(Exception)
    
def undo(request,pk):
    try:
        task=get_object_or_404(Task,pk=pk)
        task.is_completed=False
        task.save()
        return redirect("home")
    except Exception as a:
        return HttpResponse(f"an error occured {a}")