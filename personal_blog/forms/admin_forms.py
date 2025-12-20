from django import forms
from ..models import Article

# If the form saves a model → use ModelForm
# If the form does NOT save a model → use forms.Form

# Use ModelForm when: The form creates or updates a database row,
# Fields come directly from a model,
# You want .save()

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'published_at', 'content']
        widgets = {
            'published_at': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            ),
        }