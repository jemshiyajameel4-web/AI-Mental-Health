from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import (
    PatientRegistrationForm,
    DoctorRegistrationForm,
    LoginForm
)
from .models import TblLogin, TblPatient, TblDoctor


# =========================
# INDEX
# =========================

def index(request):
    return render(request, 'index.html')

# =========================
# PATIENT REGISTRATION
# =========================

def patient_register(request):
    form = PatientRegistrationForm()

    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            # Create login
            login = TblLogin.objects.create(
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],  # (Hashing can be added later)
                role='user'
            )

            # Create patient
            patient = form.save(commit=False)
            patient.login = login
            patient.save()

            messages.success(request, "Patient registered successfully")
            return redirect('sentio:login')

    return render(request, 'patient_register.html', {'form': form})


# =========================
# DOCTOR REGISTRATION
# =========================


# =========================
# LOGIN
# =========================

def login_view(request):
    form = LoginForm()

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            try:
                login = TblLogin.objects.get(email=email, password=password)

                # Store session data
                request.session['login_id'] = login.id
                request.session['role'] = login.role
                request.session['email'] = login.email

                # Role-based redirection
                if login.role == 'admin':
                    return redirect('adminmental:admin_dashboard')

                elif login.role == 'doctor':
                    doctor = TblDoctor.objects.get(login=login)
                    if doctor.status != 'active':
                        messages.error(request, "Doctor account not approved yet")
                        return redirect('sentio:login')
                    return redirect('doctor_dashboard')

                else:
                    return redirect('user_dashboard')

            except TblLogin.DoesNotExist:
                messages.error(request, "Invalid email or password")

    return render(request, 'login.html', {'form': form})


# =========================
# LOGOUT
# =========================

def logout_view(request):
    request.session.flush()
    return redirect('sentio:login')


from django.shortcuts import render, redirect
from .models import TblFeedback

def feedback(request):
    if request.method == 'POST':
        TblFeedback.objects.create(
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            content=request.POST.get('content'),
        )
        return redirect('sentio:feedback')

    return render(request, 'feedback.html')


from .models import TblDoctor, TblDoctorReview, TblPatient
from django.shortcuts import render, redirect, get_object_or_404
from .models import TblDoctor, TblDoctorReview, TblPatient

def user_doctors(request):
    doctors = TblDoctor.objects.filter(status='active')
    return render(request, 'user_doctors.html', {'doctors': doctors})


def doctor_detail_review(request, doctor_id):
    doctor = get_object_or_404(TblDoctor, id=doctor_id)
    reviews = TblDoctorReview.objects.filter(doctor=doctor)

    if request.method == 'POST':
        patient = TblPatient.objects.get(login=request.session['login_id'])

        TblDoctorReview.objects.create(
            patient=patient,
            doctor=doctor,
            review=request.POST['review']
        )
        return redirect('sentio:doctor_detail_review', doctor_id=doctor.id)

    return render(request, 'doctor_detail_review.html', {
        'doctor': doctor,
        'reviews': reviews
    })
