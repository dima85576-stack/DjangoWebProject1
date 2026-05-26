from django.db import models
from django.contrib import admin
from datetime import datetime
from django.urls import reverse
from django.contrib.auth.models import User

class Blog(models.Model):
    title = models.CharField(max_length=100, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Краткое содержание")
    content = models.TextField(verbose_name="Полное содержание")
    posted = models.DateTimeField(default=datetime.now(), db_index=True, verbose_name="Опубликована")
    author = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True, verbose_name="Автор")
    image = models.ImageField(upload_to='blog_images/', blank=True, null=True, verbose_name="Изображение")  # НОВОЕ ПОЛЕ

    def get_absolute_url(self):
        return reverse('blogpost', args=[str(self.id)])

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-posted']
        verbose_name = "Статья блога"
        verbose_name_plural = "Статьи блога"

class Comment(models.Model):
    text = models.TextField(verbose_name="Текст комментария")
    date = models.DateTimeField(default=datetime.now(), verbose_name="Дата добавления")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    post = models.ForeignKey(Blog, on_delete=models.CASCADE, verbose_name="Статья", related_name='comments')

    def __str__(self):
        return f'Комментарий от {self.author.username} к статье "{self.post.title}"'

    class Meta:
        ordering = ['-date']
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"

admin.site.register(Blog)
admin.site.register(Comment)