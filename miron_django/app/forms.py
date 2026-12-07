"""
Definition of forms.
"""

from django import forms
from .models import Comment
from django.contrib.auth.forms import AuthenticationForm
from .models import Post
from django.utils.translation import gettext_lazy as _

class BootstrapAuthenticationForm(AuthenticationForm):
    """Authentication form which uses boostrap CSS."""
    username = forms.CharField(max_length=254,
                               widget=forms.TextInput({
                                   'class': 'form-control',
                                   'placeholder': 'Имя пользователя'}))
    password = forms.CharField(label=_("Password"),
                               widget=forms.PasswordInput({
                                   'class': 'form-control',
                                   'placeholder':'Пароль'}))
    
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'short_description', 'content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'short_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
            'image': forms.FileInput(attrs={'class': 'form-control-file'}),
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control', 
                'rows': 3, 
                'placeholder': 'Напишите ваш комментарий здесь...'
            }),
        }    

class FeedbackForm(forms.Form):
    name = forms.CharField(
        label='Ваше имя',
        min_length=2,
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )

    rating = forms.ChoiceField(
        label='Оценка сайта',
        choices=[
            ('5', 'Отлично'),
            ('4', 'Хорошо'),
            ('3', 'Удовлетворительно'),
            ('2', 'Плохо')
        ],
        widget=forms.RadioSelect
    )

    sections = forms.MultipleChoiceField(
        label='Что вам понравилось?',
        required=False,
        choices=[
            ('Дизайн', 'Дизайн'),
            ('Навигация', 'Навигация'),
            ('Контент', 'Содержание'),
            ('скорость работы', 'Скорость работы')
        ],
        widget=forms.CheckboxSelectMultiple
    )

    visit_frequency = forms.ChoiceField(
        label='Как часто вы посещаете сайт?',
        choices=[
            ('Ежедневно', 'Каждый день'),
            ('Еженедельно', 'Раз в неделю'),
            ('Ежемесячно', 'Раз в месяц'),
            ('Редко', 'Редко')
        ],
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    comments = forms.CharField(
        label='Ваши пожелания',
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5
        })
    )



 