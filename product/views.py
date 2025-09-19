from django.shortcuts import render , redirect

# Create your views here.
from .models import Blog
from .forms import BlogForm

def home(request):
    blogs = Blog.objects.all()
    context = {'blogs':blogs}
    return render(request,'product/home.html',context)
    
def add_blog(request):
    if request.method == 'POST':
        form = BlogForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BlogForm()
    return render(request, 'product/add_blog.html', {'form': form})
