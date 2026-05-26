"""
Definition of forms.
"""

from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _
from .models import Comment, Blog  # Добавлен Blog в импорт


class BootstrapAuthenticationForm(AuthenticationForm):
    """Форма авторизации с русскими названиями"""
    username = forms.CharField(max_length=254,
                               widget=forms.TextInput({
                                   'class': 'form-control',
                                   'placeholder': 'Имя пользователя'
                               }))
    password = forms.CharField(label=_("Пароль"),
                               widget=forms.PasswordInput({
                                   'class': 'form-control',
                                   'placeholder': 'Пароль'
                               }))


class FeedbackForm(forms.Form):
    """Форма обратной связи для страницы pool.html"""
    
    RATING_CHOICES = [
        (5, 'Отлично'),
        (4, 'Хорошо'),
        (3, 'Удовлетворительно'),
        (2, 'Плохо'),
        (1, 'Ужасно'),
    ]
    
    VISIT_FREQUENCY_CHOICES = [
        ('first', 'В первый раз'),
        ('daily', 'Ежедневно'),
        ('weekly', 'Несколько раз в неделю'),
        ('monthly', 'Несколько раз в месяц'),
        ('rarely', 'Редко'),
    ]
    
    FEATURES_CHOICES = [
        ('calculator', 'Калькулятор'),
        ('design', 'Дизайн сайта'),
        ('useful_links', 'Полезные ресурсы'),
        ('speed', 'Быстродействие'),
        ('content', 'Содержание'),
    ]
    
    name = forms.CharField(
        label='Ваше имя',
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите ваше имя'}),
        error_messages={'required': 'Пожалуйста, укажите ваше имя'}
    )
    
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.ru'}),
        error_messages={'required': 'Пожалуйста, укажите email', 'invalid': 'Введите корректный email'}
    )
    
    rating = forms.ChoiceField(
        label='Оцените работу сайта',
        choices=RATING_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'rating-radio'}),
        initial=5
    )
    
    visit_frequency = forms.ChoiceField(
        label='Как часто вы посещаете наш сайт?',
        choices=VISIT_FREQUENCY_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
        initial='first'
    )
    
    features = forms.MultipleChoiceField(
        label='Что вам понравилось на сайте?',
        choices=FEATURES_CHOICES,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'feature-checkbox'}),
        required=False
    )
    
    suggestions = forms.CharField(
        label='Ваши пожелания по улучшению сайта',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Напишите ваши пожелания...'}),
        required=False
    )
    
    consent = forms.BooleanField(
        label='Я согласен на обработку моих персональных данных',
        widget=forms.CheckboxInput(attrs={'class': 'consent-checkbox'}),
        required=True,
        error_messages={'required': 'Необходимо дать согласие на обработку данных'}
    )


class CommentForm(forms.ModelForm):
    """Форма для добавления комментария"""
    
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': 'Комментарий'}
        widgets = {
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Введите ваш комментарий...'})
        }


# ДОБАВЬТЕ ЭТОТ КЛАСС
class BlogForm(forms.ModelForm):
    """Форма для добавления статьи блога"""
    
    class Meta:
        model = Blog
        fields = ('title', 'description', 'content', 'image')
        labels = {
            'title': 'Заголовок',
            'description': 'Краткое содержание',
            'content': 'Полное содержание',
            'image': 'Изображение'
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите заголовок'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Краткое описание'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10, 'placeholder': 'Полный текст статьи'}),
            'image': forms.FileInput(attrs={'class': 'form-control'})
        }