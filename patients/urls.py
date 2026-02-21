from django.urls import path
from . import views

urlpatterns = [
    path('', views.PatientListView.as_view(), name='patient_list'),
    path('add/', views.PatientCreateView.as_view(), name='patient_add'),
    path('<int:pk>/', views.PatientDetailView.as_view(), name='patient_detail'),
    path('<int:pk>/edit/', views.PatientUpdateView.as_view(), name='patient_edit'),
    path('<int:pk>/delete/', views.PatientDeleteView.as_view(), name='patient_delete'),
]