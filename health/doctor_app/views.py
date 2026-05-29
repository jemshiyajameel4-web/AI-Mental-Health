from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Max
from sentio.models import (
    TblDoctor, TblLogin, TblProfile, 
    TblPatient, TblChat, TblPatientDoctor, TblDoctorReview
)


from django.db.models import Count
from django.db.models.functions import TruncDate
from datetime import datetime, timedelta
from sentio.models import TblLogin, TblDoctor, TblChat, TblDoctorReview, TblPatient

# Helper to check doctor role
def check_doctor_role(request):
    if 'login_id' not in request.session:
        messages.error(request, "Please login first.")
        return False, redirect('sentio:login')
    
    login_id = request.session['login_id']
    try:
        login = TblLogin.objects.get(id=login_id)
        if login.role != 'doctor':
            messages.error(request, "Access denied.")
            return False, redirect('sentio:login')
        return True, login
    except TblLogin.DoesNotExist:
        return False, redirect('sentio:login')

def doctor_dashboard(request):
    is_valid, result = check_doctor_role(request)
    if not is_valid:
        return result

    doctor = get_object_or_404(TblDoctor, login=result)

    # --- 1. Data for Bar Chart (Last 7 Days Chat Activity) ---
    today = datetime.now().date()
    last_7_days = today - timedelta(days=6)
    
    chat_data = (
        TblChat.objects
        .filter(doctor=doctor, time_stamp__date__gte=last_7_days)
        .annotate(day=TruncDate('time_stamp'))
        .values('day')
        .annotate(count=Count('chat_id'))
        .order_by('day')
    )

    # Prepare labels and data for Chart.js
    chart_labels = []
    chart_data_points = []
    
    # Create a dictionary of existing data
    data_map = {item['day']: item['count'] for item in chat_data}

    # Fill in the last 7 days (including days with 0 messages)
    for i in range(7):
        day = today - timedelta(days=6-i)
        chart_labels.append(day.strftime('%a (%d)')) # e.g., "Mon (01)"
        chart_data_points.append(data_map.get(day, 0))

    # --- 2. Recent Chats ---
    # Get distinct patients the doctor has chatted with, ordered by most recent message
    recent_chats = (
        TblChat.objects
        .filter(doctor=doctor)
        .select_related('patient')
        .order_by('-time_stamp')[:5]
    )

    # --- 3. Recent Reviews ---
    recent_reviews = (
        TblDoctorReview.objects
        .filter(doctor=doctor)
        .select_related('patient')
        .order_by('-created_at')[:3]
    )

    # --- 4. Stats for cards ---
    total_patients_chatted = TblChat.objects.filter(doctor=doctor).values('patient').distinct().count()
    total_reviews = TblDoctorReview.objects.filter(doctor=doctor).count()

    context = {
        'doctor': doctor,
        'chart_labels': chart_labels,
        'chart_data_points': chart_data_points,
        'recent_chats': recent_chats,
        'recent_reviews': recent_reviews,
        'total_patients_chatted': total_patients_chatted,
        'total_reviews': total_reviews,
    }
    
    return render(request, 'doctor_dashboard.html', context)



def doctor_manage_profile(request):
    if 'login_id' not in request.session:
        return redirect('sentio:login')

    login_id = request.session['login_id']
    doctor = get_object_or_404(TblDoctor, login_id=login_id)
    login_instance = doctor.login

    # Get or create the profile for this doctor
    profile, created = TblProfile.objects.get_or_create(doctor=doctor)

    if request.method == 'POST':
        # --- Update Doctor Information ---
        doctor.first_name = request.POST.get('first_name')
        doctor.last_name = request.POST.get('last_name')
        doctor.contact_no = request.POST.get('contact_no')
        doctor.specialization = request.POST.get('specialization')
        doctor.experience = request.POST.get('experience')
        doctor.save()

        # --- Update Profile Information ---
        profile.description = request.POST.get('description', '')
        profile.social_media_links = request.POST.get('social_media_links', '')

        # Handle photo upload
        if 'photo' in request.FILES:
            profile.photo = request.FILES['photo']
        
        profile.save()

        # --- Handle Password Change ---
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if new_password: # Only proceed if a new password is entered
            if login_instance.password == current_password:
                if new_password == confirm_password:
                    login_instance.password = new_password # In production, use make_password()
                    login_instance.save()
                else:
                    messages.error(request, "New passwords do not match.")
                    return redirect('doctor_manage_profile')
            else:
                messages.error(request, "Current password is incorrect.")
                return redirect('doctor_manage_profile')

        messages.success(request, "Profile updated successfully!")
        return redirect('doctor_manage_profile') # Stay on the same page to see changes

    context = {
        'doctor': doctor,
        'profile': profile # Pass the profile object to the template
    }
    return render(request, 'doctor_manage_profile.html', context)



def doctor_chat(request, patient_id=None):
    """
    Displays the list of patient chats and the selected chat interface.
    If patient_id is provided, it shows the chat with that patient.
    """
    if 'login_id' not in request.session:
        return redirect('sentio:login')

    doctor = get_object_or_404(TblDoctor, login_id=request.session['login_id'])
    
    # --- Get all patients the doctor has chatted with ---
    # Find all patient mappings for this doctor
    patient_mappings = TblPatientDoctor.objects.filter(doctor=doctor).select_related('patient')
    
    # Get the latest message for each patient
    latest_messages = TblChat.objects.filter(
        doctor=doctor,
        patient__in=[mapping.patient for mapping in patient_mappings]
    ).values('patient_id').annotate(
        latest_message_time=Max('time_stamp')
    )

    # Create a dictionary for quick lookup: {patient_id: latest_message_time}
    latest_msg_times = {msg['patient_id']: msg['latest_message_time'] for msg in latest_messages}

    # Build the chat list, fetching the actual latest message for each patient
    chat_list = []
    for mapping in patient_mappings:
        patient = mapping.patient
        latest_time = latest_msg_times.get(patient.id)
        if latest_time:
            # Fetch the actual message object for the latest time
            last_message = TblChat.objects.filter(
                doctor=doctor, patient=patient, time_stamp=latest_time
            ).first()
            chat_list.append({
                'patient': patient,
                'last_message': last_message,
            })

    # Sort the chat list by the latest message time
    chat_list.sort(key=lambda x: x['last_message'].time_stamp, reverse=True)


    # --- Handle Chat Interface ---
    selected_patient = None
    chat_history = []
    if patient_id:
        selected_patient = get_object_or_404(TblPatient, id=patient_id)
        
        # Handle sending a new message from the doctor
        if request.method == 'POST':
            message_text = request.POST.get('message')
            if message_text:
                TblChat.objects.create(
                    doctor=doctor,
                    patient=selected_patient,
                    sender='Doctor',
                    message=message_text
                )
                return redirect('doctor_chat_with_patient', patient_id=patient_id)
        
        # Fetch chat history with the selected patient
        chat_history = TblChat.objects.filter(
            doctor=doctor, patient=selected_patient
        ).order_by('time_stamp')

    context = {
        'doctor': doctor,
        'chat_list': chat_list,
        'selected_patient': selected_patient,
        'chat_history': chat_history,
    }
    return render(request, 'doctor_chat.html', context)

def doctor_view_reviews(request):
    """
    Displays all reviews for the currently logged-in doctor.
    """
    if 'login_id' not in request.session:
        return redirect('sentio:login')

    doctor = get_object_or_404(TblDoctor, login_id=request.session['login_id'])
    
    # Fetch all reviews for this doctor, ordered by newest first.
    # Use select_related to get patient info efficiently.
    reviews = TblDoctorReview.objects.filter(
        doctor=doctor
    ).select_related('patient').order_by('-created_at')

    context = {
        'doctor': doctor,
        'reviews': reviews
    }
    return render(request, 'doctor_view_reviews.html', context)