from django.shortcuts import render, redirect
from django.http import HttpRequest
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
import math
from .models import Blog, Comment
from .forms import FeedbackForm, CommentForm, BlogForm  # ДОБАВЛЕН BlogForm
from datetime import datetime


def register(request):
    """Страница регистрации нового пользователя"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Аккаунт {username} успешно создан! Теперь вы можете войти.')
            return redirect('login')
    else:
        form = UserCreationForm()
    
    return render(request, 'app/register.html', {
        'form': form,
        'title': 'Регистрация',
        'year': 2026
    })

def home(request):
    """Главная страница с калькулятором прямоугольного треугольника"""
    result = None
    error = None
    
    if request.method == 'POST':
        try:
            a = float(request.POST.get('cathetus_a', 0))
            b = float(request.POST.get('cathetus_b', 0))
            
            if a <= 0 or b <= 0:
                error = 'Длины катетов должны быть положительными числами'
            else:
                c = math.sqrt(a**2 + b**2)
                perimeter = a + b + c
                area = (a * b) / 2
                
                result = {
                    'a': round(a, 2),
                    'b': round(b, 2),
                    'c': round(c, 2),
                    'perimeter': round(perimeter, 2),
                    'area': round(area, 2)
                }
        except ValueError:
            error = 'Пожалуйста, введите корректные числа'
    
    return render(request, 'app/index.html', {
        'result': result,
        'error': error,
        'year': 2026
    })

def about(request):
    """Страница 'О сайте'"""
    return render(request, 'app/about.html', {
        'title': 'О сайте',
        'year': 2026
    })

def contact(request):
    """Страница 'Контакты'"""
    return render(request, 'app/contact.html', {
        'title': 'Контакты',
        'year': 2026
    })

def resources(request):
    """Страница 'Полезные ресурсы'"""
    resources_list = [
        {
            'name': 'Math is Fun - Geometry',
            'url': 'https://www.mathsisfun.com/geometry/',
            'logo': 'https://www.mathsisfun.com/images/math-is-fun-logo.png',
            'description': 'Простое и понятное объяснение геометрических понятий на английском языке'
        },
        {
            'name': 'Khan Academy - Геометрия',
            'url': 'https://www.khanacademy.org/math/geometry',
            'logo': 'https://cdn.kastatic.org/images/khan-logo-dark.png',
            'description': 'Бесплатные видеоуроки и упражнения по геометрии'
        },
        {
            'name': 'GeoGebra',
            'url': 'https://www.geogebra.org/geometry',
            'logo': 'https://www.geogebra.org/apps/logo.png',
            'description': 'Интерактивная геометрическая среда для построений'
        },
        {
            'name': 'Формулы по геометрии',
            'url': 'https://www-formula.ru/geometry',
            'logo': '',
            'description': 'Сборник формул по геометрии с пояснениями'
        }
    ]
    return render(request, 'app/resources.html', {
        'resources': resources_list,
        'year': 2026
    })

def pool(request):
    """Страница обратной связи с формой отзывов"""
    form_submitted = False
    submitted_data = None
    form = FeedbackForm()
    
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            submitted_data = {
                'name': form.cleaned_data['name'],
                'email': form.cleaned_data['email'],
                'rating': dict(form.fields['rating'].choices).get(form.cleaned_data['rating'], ''),
                'visit_frequency': dict(form.fields['visit_frequency'].choices).get(form.cleaned_data['visit_frequency'], ''),
                'features': [dict(form.fields['features'].choices).get(f, f) for f in form.cleaned_data['features']],
                'suggestions': form.cleaned_data['suggestions'] or 'Не указано',
                'consent': form.cleaned_data['consent']
            }
            form_submitted = True
            form = FeedbackForm()
    else:
        form = FeedbackForm()
    
    return render(request, 'app/pool.html', {
        'form': form,
        'form_submitted': form_submitted,
        'data': submitted_data,
        'year': 2026,
        'title': 'Обратная связь'
    })

def blog(request):
    """Renders the blog page."""
    posts = Blog.objects.all()
    return render(
        request,
        'app/blog.html',
        {
            'title': 'Блог',
            'posts': posts,
            'year': datetime.now().year,
        }
    )

def blogpost(request, parametr):
    """Renders the blogpost page."""
    post_1 = Blog.objects.get(id=parametr)
    comments = Comment.objects.filter(post=parametr)
    
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment_f = form.save(commit=False)
            comment_f.author = request.user
            comment_f.date = datetime.now()
            comment_f.post = post_1
            comment_f.save()
            return redirect('blogpost', parametr=post_1.id)
    else:
        form = CommentForm()
    
    return render(
        request,
        'app/blogpost.html',
        {
            'post_1': post_1,
            'comments': comments,
            'form': form,
            'year': datetime.now().year,
        }
    )


# НОВЫЕ ФУНКЦИИ:

def newpost(request):
    """Страница добавления новой статьи блога (только для администратора)"""
    if not request.user.is_superuser:
        return redirect('home')
    
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.posted = datetime.now()
            post.save()
            return redirect('blog')
    else:
        form = BlogForm()
    
    return render(request, 'app/newpost.html', {
        'form': form,
        'title': 'Новая статья',
        'year': datetime.now().year,
    })


def video(request):
    """Страница с видео"""
    return render(request, 'app/video.html', {
        'title': 'Видео',
        'year': datetime.now().year,
    })