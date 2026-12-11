from django.urls import path
from . import views
from .views import owner_required

urlpatterns = [
    path('', views.dashboard, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('products/', views.product_list, name='product_list'),
    path('add/', views.add_product, name='add_product'),
    path('sell/', views.record_sale, name='record_sale'),
    path('history/', views.sales_history, name='history'),
    path('reports/', views.reports, name='reports'),
    path('expenses/add/', views.add_expense, name='add_expense'),
    path('lang/<str:code>/', views.set_lang, name='set_lang'),
    path('restock/', views.restock, name='restock'),
    path('products/<int:pk>/edit/', views.edit_product, name='edit_product'),
    path('products/<int:pk>/delete/', views.delete_product, name='delete_product'),
    path('log/', views.item_log, name='item_log'),
]