from django.urls import path
from . import views

app_name = 'technews'

urlpatterns = [
    # Function-Based Views
    path('', views.news_list, name='news_list'),
    path('<slug:slug>/', views.news_detail, name='news_detail'),

    # Class-Based Generic Views
    path('cbv/', views.NewsListView.as_view(), name='news_list_cbv'),
    path('cbv/<slug:slug>/', views.NewsDetailView.as_view(), name='news_detail_cbv'),
]
