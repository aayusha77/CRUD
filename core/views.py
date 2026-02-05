from django.shortcuts import render,redirect, get_object_or_404
from .models import BlogModel
from django.http import Http404
from .forms import BlogForm

def home(request):
    data=BlogModel.objects.all()
    if request.method=="POST":
        form=BlogForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=BlogForm()
        context={'data':data,'form':form}
        return render(request,'core/home.html',context=context)
def read_one(request,id=None):
    if id is None:
        raise Http404("No Blog Found")
    obj=get_object_or_404(BlogModel,id=id)
    context={'obj':obj}
    return render(request,'core/read_blog.html',context=context)
def update_one(request,id=None):
    if id is None:
        raise Http404("No Blog Found")
    obj=get_object_or_404(BlogModel,id=id)
    if request.method=="POST":
        form=BlogForm(request.POST,instance=obj)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=BlogForm(instance=obj)
        context={'form':form}
        return render(request,'core/update_blog.html',context=context)   
def delete_one(request,id=None):
    if request.method=='POST':
        if id is None:
            raise Http404("No Blog Found")
        obj=get_object_or_404(BlogModel,id=id)
        obj.delete()
        return redirect('home')
    return render(request,'core/delete_blog.html')    



# Create your views here.
