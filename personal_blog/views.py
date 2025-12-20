from django.shortcuts import render, get_object_or_404, redirect
from .models import Article
from .forms.admin_forms import ArticleForm

def home_page(request):
    articles = Article.objects.order_by('-published_at') # - for descending
    return render(request, 'personal_blog/home_page.html', context={'articles': articles})

def article_detail(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    return render(request, 'personal_blog/article_details_page.html', context={'article': article})

def admin_dashboard(request):
    if not request.session.get('is_admin') == True:
        return redirect('admin_login')

    articles = Article.objects.order_by('-published_at') # - for descending
    return render(request, 'personal_blog/admin_dashboard.html', context={'articles': articles})


def add_new_article(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')

    else:
        form = ArticleForm()

    return render(request, 'personal_blog/add_new_article.html', context={'form': form})

def edit_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    if request.method == 'POST': # django don't use put, just get and post in forms
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        # Why instance=article on GET matters
        # Pre-fills the form with existing data
        # Signals to Django: “This is an update, not a create”
        # Same form → different behavior
        form = ArticleForm(instance=article)

    return render(request, 'personal_blog/edit_article.html', context={'form': form})

def delete_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    article.delete()
    return redirect('admin_dashboard')

def admin_login(request):
    if request.method == 'POST':
        # HTML form submission
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username == 'John Smith' and password == 'admin123':
            request.session['is_admin'] = True
            return redirect('admin_dashboard')

    return render(request, 'personal_blog/login.html')

def admin_logout(request):
    request.session.flush()
    return redirect('admin_login')



