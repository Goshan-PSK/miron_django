from django.urls import path
from . import views

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('app.urls')),

    path('accounts/', include('django.contrib.auth.urls')),
    path('blog/', views.blog, name='blog'),
    path('blog/<int:parameter>/', views.blogpost, name='blogpost'),
]

