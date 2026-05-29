from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from sentio.models import TblPatient, TblDoctor, TblLogin, TblDoctorReview
from .models import TblArticles, TblVideos, TblQuestions 
from sentio.models import TblFeedback
from sentio.models import TblLogin, TblDoctor, TblPatient, TblFeedback
from django.db.models import Count

def admin_dashboard(request):
    # 1. Security Check
    if 'login_id' not in request.session:
        messages.error(request, "Please login to access this page.")
        return redirect('sentio:login')
    
    login_id = request.session['login_id']
    try:
        login = TblLogin.objects.get(id=login_id)
        if login.role != 'admin':
            messages.error(request, "You are not authorized.")
            return redirect('sentio:login')
    except TblLogin.DoesNotExist:
        return redirect('sentio:login')

    # 2. Calculate Statistics
    total_doctors = TblDoctor.objects.count()
    active_doctors = TblDoctor.objects.filter(status='active').count()
    inactive_doctors = total_doctors - active_doctors
    
    total_patients = TblPatient.objects.count()
    total_feedbacks = TblFeedback.objects.count()

    # 3. Get Recent Data (Last 5 records)
    recent_doctors = TblDoctor.objects.all().order_by('-created_at')[:5]
    recent_patients = TblPatient.objects.all().order_by('-id')[:5] # Assuming no created_at on patient
    recent_feedbacks = TblFeedback.objects.all().order_by('-date')[:3]

    context = {
        'login': login,
        'total_doctors': total_doctors,
        'active_doctors': active_doctors,
        'inactive_doctors': inactive_doctors,
        'total_patients': total_patients,
        'total_feedbacks': total_feedbacks,
        'recent_doctors': recent_doctors,
        'recent_patients': recent_patients,
        'recent_feedbacks': recent_feedbacks,
    }
    
    return render(request, 'admin_dashboard.html', context)

def admin_patients(request):
    patients = TblPatient.objects.select_related('login').all()
    return render(request, 'patients.html', {'patients': patients})

def admin_manage_doctors(request):
    doctors = TblDoctor.objects.select_related('login').all()
    return render(request, 'admin_manage_doctor.html', {'doctors': doctors})

def admin_add_doctor(request):
    if request.method == 'POST':
        # Create login
        login = TblLogin.objects.create(
            email=request.POST['email'],
            password=request.POST['password'],  # Add hashing in production
            role='doctor'
        )
        
        # Create doctor
        TblDoctor.objects.create(
            login=login,
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            contact_no=request.POST['contact_no'],
            specialization=request.POST['specialization'],
            experience=request.POST['experience'],
            status=request.POST['status']
        )
        
        messages.success(request, "Doctor added successfully")
        return redirect('adminmental:admin_manage_doctors')
    
    return redirect('adminmental:admin_manage_doctors')

def admin_edit_doctor(request):
    if request.method == 'POST':
        doctor_id = request.POST['doctor_id']
        doctor = get_object_or_404(TblDoctor, id=doctor_id)
        login = doctor.login
        
        # Update login
        login.email = request.POST['email']
        if request.POST['password']:  # Only update password if provided
            login.password = request.POST['password']  # Add hashing in production
        login.save()
        
        # Update doctor
        doctor.first_name = request.POST['first_name']
        doctor.last_name = request.POST['last_name']
        doctor.contact_no = request.POST['contact_no']
        doctor.specialization = request.POST['specialization']
        doctor.experience = request.POST['experience']
        doctor.status = request.POST['status']
        doctor.save()
        
        messages.success(request, "Doctor updated successfully")
    
    return redirect('adminmental:admin_manage_doctors')

def admin_delete_doctor(request):
    if request.method == 'POST':
        doctor_id = request.POST['doctor_id']
        doctor = get_object_or_404(TblDoctor, id=doctor_id)
        login = doctor.login
        
        # Delete doctor and login
        doctor.delete()
        login.delete()
        
        messages.success(request, "Doctor deleted successfully")
    
    return redirect('adminmental:admin_manage_doctors')



def admin_articles(request):
    articles = TblArticles.objects.all().order_by('-created_at')
    return render(request, 'admin_articles.html', {'articles': articles})

def admin_add_article(request):
    if request.method == 'POST':
        TblArticles.objects.create(
            title=request.POST['title'],
            content=request.POST['content']
        )
        messages.success(request, "Article added successfully")
        return redirect('adminmental:admin_articles')
    return redirect('adminmental:admin_articles')

def admin_edit_article(request):
    if request.method == 'POST':
        article_id = request.POST['article_id']
        article = get_object_or_404(TblArticles, article_id=article_id)
        
        article.title = request.POST['title']
        article.content = request.POST['content']
        article.save()
        
        messages.success(request, "Article updated successfully")
    return redirect('adminmental:admin_articles')

def admin_delete_article(request):
    if request.method == 'POST':
        article_id = request.POST['article_id']
        article = get_object_or_404(TblArticles, article_id=article_id)
        article.delete()
        messages.success(request, "Article deleted successfully")
    return redirect('adminmental:admin_articles')

# ================= VIDEOS VIEWS =================

def admin_videos(request):
    videos = TblVideos.objects.all().order_by('-created_at')
    return render(request, 'admin_videos.html', {'videos': videos})

def admin_add_video(request):
    if request.method == 'POST':
        # Check if a file is present
        video_file = request.FILES.get('video_file')
        
        if video_file:
            TblVideos.objects.create(
                title=request.POST['title'],
                video_file=video_file,
                description=request.POST['description']
            )
            messages.success(request, "Video added successfully")
        else:
            messages.error(request, "Please select a video file to upload.")
            
        return redirect('adminmental:admin_videos')
    return redirect('adminmental:admin_videos')

def admin_edit_video(request):
    if request.method == 'POST':
        video_id = request.POST['video_id']
        video = get_object_or_404(TblVideos, video_id=video_id)
        
        video.title = request.POST['title']
        video.description = request.POST['description']
        
        # Handle file update if a new one is provided
        if 'video_file' in request.FILES:
            video.video_file = request.FILES['video_file']
            
        video.save()
        messages.success(request, "Video updated successfully")
    return redirect('adminmental:admin_videos')

def admin_delete_video(request):
    if request.method == 'POST':
        video_id = request.POST['video_id']
        video = get_object_or_404(TblVideos, video_id=video_id)
        
        # Delete the file from storage and DB record
        # Django automatically deletes the file when model is deleted with FileField (in newer versions)
        video.delete()
        
        messages.success(request, "Video deleted successfully")
    return redirect('adminmental:admin_videos')

def admin_feedback(request):
    feedbacks = TblFeedback.objects.all().order_by('-date')
    return render(request, 'admin_feedback.html', {
        'feedbacks': feedbacks
    })


def admin_manage_questions(request):
    """
    Displays all questions and handles adding a new question.
    """
    questions = TblQuestions.objects.all().order_by('question_id')
    
    if request.method == 'POST':
        # Handling the "Add Question" form
        TblQuestions.objects.create(
            question=request.POST.get('question'),
            option_a=request.POST.get('option_a'),
            option_b=request.POST.get('option_b'),
            option_c=request.POST.get('option_c'),
            # --- NEW: Get scores from POST data ---
            option_a_score=request.POST.get('option_a_score', 0),
            option_b_score=request.POST.get('option_b_score', 0),
            option_c_score=request.POST.get('option_c_score', 0),
        )
        messages.success(request, "Question added successfully!")
        return redirect('adminmental:admin_manage_questions')
        
    return render(request, 'admin_manage_questions.html', {'questions': questions})


def admin_edit_question(request):
    """
    Handles the POST request to update an existing question.
    """
    if request.method == 'POST':
        question_id = request.POST.get('question_id')
        question = get_object_or_404(TblQuestions, pk=question_id)
        
        question.question = request.POST.get('question')
        question.option_a = request.POST.get('option_a')
        question.option_b = request.POST.get('option_b')
        question.option_c = request.POST.get('option_c')
        
        # --- NEW: Update scores from POST data ---
        question.option_a_score = request.POST.get('option_a_score', 0)
        question.option_b_score = request.POST.get('option_b_score', 0)
        question.option_c_score = request.POST.get('option_c_score', 0)
        
        question.save()
        
        messages.success(request, "Question updated successfully!")
        
    return redirect('adminmental:admin_manage_questions')




def admin_delete_question(request, question_id):
    """
    Deletes a specific question.
    """
    question = get_object_or_404(TblQuestions, pk=question_id)
    

    
    question.delete()
    messages.success(request, "Question deleted successfully!")
    
    return redirect('adminmental:admin_manage_questions')



def admin_doctor_reviews(request):
    """
    Displays all reviews submitted for all doctors.
    """
    # Fetch all reviews, and efficiently get patient and doctor info in one query
    reviews = TblDoctorReview.objects.select_related('patient', 'doctor').order_by('-created_at')
    
    context = {
        'reviews': reviews
    }
    return render(request, 'admin_doctor_reviews.html', context)
