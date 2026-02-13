from django.shortcuts import render, redirect

from myapp.models import Tasklist


# Create your views here.
def home(request):
    data = Tasklist.objects.all()
    return render(request,'home.html',{"datas":data})


def create(request):
    if request.method == "POST":
        name = request.POST["task"]
        description = request.POST["description"]
        Tasklist(name=name,description=description).save()
        return redirect("/")

    return render(request,'create.html')

def edit(request,eid):
    data = Tasklist.objects.get(id=eid)
    if request.method == 'POST':
        data.name = request.POST["task"]
        data.description=request.POST["description"]
        data.save()
        return redirect('home')
    return render(request,'edit.html',{"data":data})

def delete(request,eid):
    data= Tasklist.objects.get(id=eid)
    data.delete()
    return redirect('home')
