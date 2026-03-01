from django.urls import path
from . import views

app_name = 'aitools'

urlpatterns = [
    # Function-Based Views
    path('', views.tool_list, name='tool_list'),
    path('tools/<slug:slug>/', views.tool_detail, name='tool_detail'),

    # Class-Based Generic Views
    path('tools/cbv/', views.ToolListView.as_view(), name='tool_list_cbv'),
    path('tools/cbv/<slug:slug>/', views.ToolDetailView.as_view(), name='tool_detail_cbv'),
    path('tools/add/', views.ToolCreateView.as_view(), name='tool_create'),
]
