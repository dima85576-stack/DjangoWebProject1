from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('resources/', views.resources, name='resources'),
    path('pool/', views.pool, name='pool'),
    path('register/', views.register, name='register'),
    path('blog/', views.blog, name='blog'),
    path('blogpost/<int:parametr>/', views.blogpost, name='blogpost'),
    path('newpost/', views.newpost, name='newpost'),  # ДОБАВЛЕНО - страница добавления статьи
    path('video/', views.video, name='video'),        # ДОБАВЛЕНО - страница с видео
]