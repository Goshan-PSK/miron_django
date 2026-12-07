"""
Definition of views.
"""

from datetime import datetime
from django.shortcuts import render
from django.http import HttpRequest

from django.shortcuts import render
from .forms import FeedbackForm

from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

from django.shortcuts import render, get_object_or_404
from .models import Post  
from .forms import CommentForm
from django.contrib.auth.decorators import user_passes_test
from .forms import PostForm

@user_passes_test(lambda u: u.is_staff)  # Доступ только для администраторов/менеджеров
def newpost(request):
    """Страница добавления новой статьи блога"""
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES) # Важно: request.FILES для картинок!
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('blog')
    else:
        form = PostForm()
    return render(request, 'app/newpost.html', {'form': form})

def video(request):
    """Страница с воспроизведением видео-фрагментов"""
    return render(request, 'app/video.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'app/register.html', {
        'form': form
    })


def pool(request):
    data = None

    if request.method == 'POST':
        form = FeedbackForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

    else:
        form = FeedbackForm()

    return render(request, 'app/pool.html', {
        'form': form,
        'data': data
    })

def home(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/index.html',
        {
            'title':'Home Page',
            'year':datetime.now().year,
        }
    )

def contact(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/contact.html',
        {
            'title':'Contact',
            'message':'Your contact page.',
            'year':datetime.now().year,
        }
    )

def about(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/about.html',
        {
            'title':'About',
            'message':'Your application description page.',
            'year':datetime.now().year,
        }
    )

def links(request):
    """Отображает страницу 'Полезные ресурсы'."""
    from datetime import datetime
    return render(
        request,
        'app/links.html',
        {
            'title': 'Полезные ресурсы',
            'year': datetime.now().year,
        }
    )




def blog(request):
    """Отображение ленты всех статей блога"""
    posts = Post.objects.all().order_by('-published_date') # Сортировка: новые сверху
    return render(request, 'app/blog.html', {'posts': posts})

def blogpost(request, parameter):
    """Отображение одной полной статьи и комментариев к ней"""
    post = get_object_or_404(Post, id=parameter)
    comments = post.comments.all()  # Получаем все комментарии к статье (сортировка из модели)
    
    if request.method == "POST":
        if request.user.is_authenticated:  # Проверка авторизации
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.author = request.user
                comment.post = post
                comment.save()
                return redirect('blogpost', parameter=post.id)
        else:
            return redirect('login')
    else:
        form = CommentForm()
        
    return render(request, 'app/blogpost.html', {
        'post': post,
        'comments': comments,
        'form': form
    })
