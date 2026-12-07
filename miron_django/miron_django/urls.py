"""
Definition of urls for miron_django.
"""

from datetime import datetime
from django.urls import path
from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from app import forms, views
from django.conf import settings
from django.conf.urls.static import static




urlpatterns = [
    path('', views.home, name='home'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('login/',
         LoginView.as_view
         (
             template_name='app/login.html',
             authentication_form=forms.BootstrapAuthenticationForm,
             extra_context=
             {
                 'title': 'Вход',
                 'year' : datetime.now().year,
             }
         ),
         name='login'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path('links/', views.links, name='links'),
    path('pool/', views.pool, name='pool'),
    path('register/', views.register, name='register'),
    path('admin/', admin.site.urls),
    path('blog/', views.blog, name='blog'),
    path('blog/<int:parameter>/', views.blogpost, name='blogpost'),
    path('blog/new/', views.newpost, name='newpost'),
    path('video/', views.video, name='video'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)