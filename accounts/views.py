from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from patients.models import Patient, Appointment
from pharmacy.models import Medicine
from billing.models import Invoice
from django.utils import timezone

@login_required
def dashboard(request):
    total_patients = Patient.objects.count()
    today_appointments = Appointment.objects.filter(appointment_date__date=timezone.now().date()).count()
    low_stock = Medicine.objects.filter(stock_quantity__lt=10).count()
    
    context = {
        'total_patients': total_patients,
        'today_appointments': today_appointments,
        'low_stock': low_stock,
    }
    return render(request, 'accounts/dashboard.html', context)
