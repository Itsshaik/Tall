from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Medicine
from .forms import MedicineForm

class MedicineListView(LoginRequiredMixin, ListView):
    model = Medicine
    template_name = 'pharmacy/medicine_list.html'
    context_object_name = 'medicines'

class MedicineCreateView(LoginRequiredMixin, CreateView):
    model = Medicine
    form_class = MedicineForm
    template_name = 'pharmacy/medicine_form.html'
    success_url = reverse_lazy('medicine_list')

class MedicineUpdateView(LoginRequiredMixin, UpdateView):
    model = Medicine
    form_class = MedicineForm
    template_name = 'pharmacy/medicine_form.html'
    success_url = reverse_lazy('medicine_list')

class MedicineDeleteView(LoginRequiredMixin, DeleteView):
    model = Medicine
    template_name = 'pharmacy/medicine_confirm_delete.html'
    success_url = reverse_lazy('medicine_list')
