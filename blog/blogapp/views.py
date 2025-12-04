
from django.shortcuts import render, redirect
from .forms import BlogForm, CategoryForm
from .models import Blog, Category
from django.shortcuts import get_object_or_404
from django.db.models import ProtectedError
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.core.paginator import Paginator





# Create your views here.


@login_required(login_url='login')
def dashboard_home(request):
    total_blogs = Blog.objects.count()
    total_categories = Category.objects.count()

    context = {
        'total_blogs': total_blogs,
        'total_categories': total_categories,
    }
    return render(request, 'dashboard.html', context)

@login_required(login_url='login')

def base(request):
    return render(request, "base.html")


@login_required(login_url='login')

def addblog(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)  # important for image
        if form.is_valid():
            form.save()
            messages.success(request, "Blog added successfully!")
            return redirect('manageblog')
    else:
        form = BlogForm()
    return render(request, 'addblog.html', {'form': form})


@login_required(login_url='login')

def addcategory(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('managecategory')
    else:
        form = CategoryForm()

    return render(request, 'category.html', {'form': form})



# def manageblog(request):
#     blogs = Blog.objects.all()
#     return render(request, 'manage_blog.html', {'blogs': blogs})


@login_required(login_url='login')

def manageblog(request):
    blogs_list = Blog.objects.all().order_by('-created_at')  # latest first
    paginator = Paginator(blogs_list, 7)  # 5 blogs per page

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'manage_blog.html', {'page_obj': page_obj})



@login_required(login_url='login')

def managecategory(request):
    categories = Category.objects.all()
    return render(request, 'manage_category.html', {'categories': categories})

@login_required(login_url='login')

def deleteblog(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    blog.delete()
    return redirect('manageblog')

@login_required(login_url='login')

def deletecategory(request, pk):
    category = get_object_or_404(Category, pk=pk)
    try:
        category.delete()
        messages.success(request, 'Category deleted successfully.')
    except ProtectedError:
        messages.error(request, 'Cannot delete this category because it has blogs assigned.')
    return redirect('managecategory')


@login_required(login_url='login')

def updateblog(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            form.save()
            messages.success(request, "Blog updated successfully!")
            return redirect('manageblog')
    else:
        form = BlogForm(instance=blog)
    return render(request, 'addblog.html', {'form': form})


def blog_home(request):
    category_id = request.GET.get('category')  # optional filter
    if category_id:
        blogs = Blog.objects.filter(category_id=category_id).order_by('-created_at')
        selected_category = int(category_id)
    else:
        blogs = Blog.objects.all().order_by('-created_at')  # latest first
        selected_category = None

    categories = Category.objects.all()  # for navbar

    return render(request, 'frontend/blog_home.html', {
        'blogs': blogs,
        'categories': categories,
        'selected_category': selected_category,
        'now': timezone.now()
    })


def public(request):
    return render(request, 'frontend/public_base.html')



def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    latest_blogs = Blog.objects.exclude(id=pk).order_by('-created_at')[:3]

    # 1. Fetch the categories list
    categories = Category.objects.all() # Fetch categories for the Navbar

    # 2. Pass the categories list in the context
    return render(request, 'frontend/blog_detail.html', {
        'blog': blog,
        'latest_blogs': latest_blogs,
        'categories': categories, # Explicitly passing to the detail page
    })

def bill(request):
    return render(request, 'bill.html')


