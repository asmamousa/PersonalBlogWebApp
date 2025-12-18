from django.urls import path
from .views import home_page, article_detail

urlpatterns = [
    path('', home_page),
    path('home/', home_page, name='home'),
    path('article/<int:article_id>/', article_detail, name='article_detail'),
]