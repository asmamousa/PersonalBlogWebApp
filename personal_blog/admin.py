from django.contrib import admin
from .models import Article

# Only choose one: Basic, Advanced

#Basic: Register model alone gives you: Add article, Edit article, Delete article
#admin.site.register(Article)

#Adnanced: Customize admin display
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at')
    list_filter = ('published_at',)
    search_fields = ('title',)
    ordering = ('-published_at',)
