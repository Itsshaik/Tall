import os
import django
from datetime import date, timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinic_management.settings')
django.setup()

from accounts.models import User
from patients.models import Patient, Appointment, Visit
from pharmacy.models import Medicine
from billing.models import Invoice, InvoiceItem

def seed_data():
    # 1. Ensure Superuser/Doctor
    doctor, created = User.objects.get_or_create(
        username='doctor1',
        defaults={
            'email': 'doctor@example.com',
            'role': 'DOCTOR',
            'is_staff': True
        }
    )
    if created:
        doctor.set_password('admin')
        doctor.save()

    # 2. Add Patients
    p1, _ = Patient.objects.get_or_create(
        patient_id='P001',
        defaults={
            'first_name': 'John',
            'last_name': 'Doe',
            'dob': date(1985, 5, 20),
            'gender': 'Male',
            'phone': '1234567890',
            'address': '123 Main St'
        }
    )
    p2, _ = Patient.objects.get_or_create(
        patient_id='P002',
        defaults={
            'first_name': 'Jane',
            'last_name': 'Smith',
            'dob': date(1990, 8, 15),
            'gender': 'Female',
            'phone': '0987654321',
            'address': '456 Oak Ave'
        }
    )

    # 3. Add Medicines
    m1, _ = Medicine.objects.get_or_create(
        name='Paracetamol',
        defaults={
            'batch_number': 'B001',
            'expiry_date': date(2027, 12, 31),
            'stock_quantity': 100,
            'price': 5.50
        }
    )
    m2, _ = Medicine.objects.get_or_create(
        name='Amoxicillin',
        defaults={
            'batch_number': 'B002',
            'expiry_date': date(2026, 6, 30),
            'stock_quantity': 5,  # Low stock
            'price': 12.00
        }
    )

    # 4. Add Appointment for today
    Appointment.objects.get_or_create(
        patient=p1,
        doctor=doctor,
        appointment_date=timezone.now(),
        defaults={'status': 'PENDING', 'reason': 'Regular Checkup'}
    )

    # 5. Add a Visit
    v1, _ = Visit.objects.get_or_create(
        patient=p1,
        doctor=doctor,
        defaults={'diagnosis': 'Common Cold', 'notes': 'Rest and hydration'}
    )

    # 6. Add an Invoice
    inv1, _ = Invoice.objects.get_or_create(
        patient=p1,
        defaults={'total_amount': 17.50}
    )
    InvoiceItem.objects.get_or_create(
        invoice=inv1,
        medicine=m1,
        defaults={'quantity': 1, 'price': 5.50, 'subtotal': 5.50}
    )
    InvoiceItem.objects.get_or_create(
        invoice=inv1,
        medicine=m2,
        defaults={'quantity': 1, 'price': 12.00, 'subtotal': 12.00}
    )

    print("Dummy data seeded successfully!")

if __name__ == '__main__':
    seed_data()
