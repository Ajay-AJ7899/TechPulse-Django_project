from django.db import models
from django.utils.text import slugify
from aitools.models import AITool


class NewsArticle(models.Model):
    """A technology news article linked to one or more AI tools."""
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=320, unique=True, blank=True)
    content = models.TextField()
    source = models.CharField(max_length=200, help_text="e.g. TechCrunch, The Verge")
    source_url = models.URLField(blank=True)
    image_url = models.URLField(blank=True, help_text="URL to article thumbnail")
    published_date = models.DateField()
    related_tools = models.ManyToManyField(AITool, related_name='news_articles', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-published_date', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
