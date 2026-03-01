from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.db.models import Q

from .models import AITool, Category
from .forms import AIToolForm


# =============================================================================
# Function-Based Views
# =============================================================================

def tool_list(request):
    """List all AI tools with search and category filtering."""
    tools = AITool.objects.select_related('category').all()
    categories = Category.objects.all()

    # Search functionality via request parameters
    query = request.GET.get('q', '')
    if query:
        tools = tools.filter(
            Q(name__icontains=query) |
            Q(company__icontains=query) |
            Q(description__icontains=query)
        )

    # Category filter
    category_slug = request.GET.get('category', '')
    if category_slug:
        tools = tools.filter(category__slug=category_slug)

    # Trending filter
    trending_only = request.GET.get('trending', '')
    if trending_only:
        tools = tools.filter(is_trending=True)

    context = {
        'tools': tools,
        'categories': categories,
        'query': query,
        'selected_category': category_slug,
        'trending_only': trending_only,
        'total_count': tools.count(),
    }
    return render(request, 'aitools/tool_list.html', context)


def tool_detail(request, slug):
    """Display detailed information about a specific AI tool."""
    tool = get_object_or_404(AITool.objects.select_related('category'), slug=slug)
    related_news = tool.news_articles.all()[:5]
    similar_tools = AITool.objects.filter(category=tool.category).exclude(pk=tool.pk)[:4]

    context = {
        'tool': tool,
        'related_news': related_news,
        'similar_tools': similar_tools,
    }
    return render(request, 'aitools/tool_detail.html', context)


# =============================================================================
# Class-Based Generic Views
# =============================================================================

class ToolListView(ListView):
    """Class-based view for listing AI tools."""
    model = AITool
    template_name = 'aitools/tool_list.html'
    context_object_name = 'tools'
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset().select_related('category')
        query = self.request.GET.get('q', '')
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(company__icontains=query) |
                Q(description__icontains=query)
            )
        category_slug = self.request.GET.get('category', '')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        trending = self.request.GET.get('trending', '')
        if trending:
            queryset = queryset.filter(is_trending=True)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['query'] = self.request.GET.get('q', '')
        context['selected_category'] = self.request.GET.get('category', '')
        context['trending_only'] = self.request.GET.get('trending', '')
        context['total_count'] = self.get_queryset().count()
        return context


class ToolDetailView(DetailView):
    """Class-based view for AI tool details."""
    model = AITool
    template_name = 'aitools/tool_detail.html'
    context_object_name = 'tool'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_news'] = self.object.news_articles.all()[:5]
        context['similar_tools'] = AITool.objects.filter(
            category=self.object.category
        ).exclude(pk=self.object.pk)[:4]
        return context


class ToolCreateView(CreateView):
    """Class-based view for creating a new AI tool."""
    model = AITool
    form_class = AIToolForm
    template_name = 'aitools/tool_form.html'
    success_url = reverse_lazy('aitools:tool_list')
