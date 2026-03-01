from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView

from .models import NewsArticle


# =============================================================================
# Function-Based Views
# =============================================================================

def news_list(request):
    """List all news articles."""
    articles = NewsArticle.objects.prefetch_related('related_tools').all()

    # Search
    query = request.GET.get('q', '')
    if query:
        articles = articles.filter(title__icontains=query)

    # Filter by tool
    tool_slug = request.GET.get('tool', '')
    if tool_slug:
        articles = articles.filter(related_tools__slug=tool_slug).distinct()

    context = {
        'articles': articles,
        'query': query,
        'selected_tool': tool_slug,
    }
    return render(request, 'technews/news_list.html', context)


def news_detail(request, slug):
    """Display a specific news article."""
    article = get_object_or_404(
        NewsArticle.objects.prefetch_related('related_tools'),
        slug=slug
    )
    recent_articles = NewsArticle.objects.exclude(pk=article.pk)[:5]

    context = {
        'article': article,
        'recent_articles': recent_articles,
    }
    return render(request, 'technews/news_detail.html', context)


# =============================================================================
# Class-Based Generic Views
# =============================================================================

class NewsListView(ListView):
    """Class-based view for listing news articles."""
    model = NewsArticle
    template_name = 'technews/news_list.html'
    context_object_name = 'articles'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset().prefetch_related('related_tools')
        query = self.request.GET.get('q', '')
        if query:
            queryset = queryset.filter(title__icontains=query)
        tool_slug = self.request.GET.get('tool', '')
        if tool_slug:
            queryset = queryset.filter(related_tools__slug=tool_slug).distinct()
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        context['selected_tool'] = self.request.GET.get('tool', '')
        return context


class NewsDetailView(DetailView):
    """Class-based view for news article details."""
    model = NewsArticle
    template_name = 'technews/news_detail.html'
    context_object_name = 'article'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['recent_articles'] = NewsArticle.objects.exclude(pk=self.object.pk)[:5]
        return context
