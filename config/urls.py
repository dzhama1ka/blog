from django.contrib import admin
from django.urls import path
from blog_app import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path('about/', views.about, name='about'),

    path('collection/', views.collection, name='collection'),

    path('post/', views.post, name='post'),

    path('post/<slug:slug>/', views.post, name='post_detail'),

    path('guestbook/', views.guestbook, name='guestbook'),
]