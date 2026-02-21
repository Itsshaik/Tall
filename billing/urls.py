from django.urls import path
from . import views

urlpatterns = [
    path('', views.InvoiceListView.as_view(), name='invoice_list'),
    path('add/', views.InvoiceCreateView.as_view(), name='invoice_add'),
    path('<int:pk>/', views.InvoiceDetailView.as_view(), name='invoice_detail'),
]