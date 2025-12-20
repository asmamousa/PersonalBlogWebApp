from django.urls import path
from .views import (home_page, article_detail, admin_dashboard, add_new_article,
                    edit_article, delete_article, admin_login, admin_logout)

urlpatterns = [
    path('', home_page),
    path('home/', home_page, name='home'),
    path('article/<int:article_id>/', article_detail, name='article_detail'),
    path('dashboard/', admin_dashboard, name='admin_dashboard'),
    path('new/', add_new_article, name='new_article'),
    path('article/<int:article_id>/edit', edit_article, name='edit_article'),
    path('article/<int:article_id>/delete', delete_article, name='delete_article'),
    path('login/', admin_login, name='admin_login'),
    path('logout/', admin_logout, name='admin_logout')

]