from datetime import datetime
import random

from sentio.models import TblLogin, TblDoctor, TblDoctorReview, TblPatient, TblProfile, TblChat, TblPatientDoctor, TblResponse, TblAssessmentResult, TblEmotionAnalysis
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from adminmental.models import TblQuestions, TblArticles, TblVideos
from .forms import EditProfileForm, ChangePasswordForm
from .ai_engine import engine


ASSESSMENT_QUESTION_COUNT = 10
ASSESSMENT_SESSION_KEY = "active_assessment_question_ids"


# --- HELPER FUNCTION FOR SECURITY CHECKS ---
# This makes the code cleaner and avoids repetition.
def check_user_role(request):
    """Checks if a user is logged in and has the 'user' role."""
    if 'login_id' not in request.session:
        messages.error(request, "You must be logged in to view this page.")
        return False, redirect('sentio:login')

    login_id = request.session['login_id']
    try:
        login_object = TblLogin.objects.get(id=login_id)
        if login_object.role != 'user':
            messages.error(request, "You are not authorized to access this page.")
            return False, redirect('sentio:login')
        return True, login_object
    except TblLogin.DoesNotExist:
        messages.error(request, "Invalid session. Please log in again.")
        return False, redirect('sentio:login')


def build_recommendations(score: float, emotion: TblEmotionAnalysis | None = None) -> list[str]:
    recommendations: list[str] = []

    if score >= 80:
        recommendations.extend([
            "Keep your routine consistent: sleep, hydration, movement, and social connection.",
            "Continue journaling or gratitude check-ins to maintain emotional stability.",
            "Schedule preventive mental-health check-ins monthly.",
        ])
    elif score >= 60:
        recommendations.extend([
            "Add one stress-management habit daily (breathing or short meditation).",
            "Maintain regular sleep timing and reduce late-night screen exposure.",
            "Talk with a trusted person weekly to stay emotionally grounded.",
        ])
    elif score >= 40:
        recommendations.extend([
            "Break tasks into smaller goals and avoid overload.",
            "Take short walks and maintain a light physical routine.",
            "Consider booking a doctor session for proactive support.",
        ])
    else:
        recommendations.extend([
            "Seek professional support soon; early care improves outcomes.",
            "Avoid isolation and inform a trusted contact about your current state.",
            "Use structured daily routine for food, sleep, and small activities.",
        ])

    if emotion and emotion.negative_count > emotion.positive_count:
        recommendations.append(
            "Recent conversation sentiment shows more negative emotion; prioritize a counseling follow-up."
        )

    return recommendations


def calculate_assessment_metrics(questions, answer_map: dict[str, str]) -> tuple[int, int, float]:
    total_score = 0
    max_score = 0
    for question in questions:
        selected_option_key = answer_map.get(f'question_{question.question_id}')
        if selected_option_key:
            score = int(getattr(question, f'{selected_option_key}_score', 0))
            total_score += score
            max_score += 10
    performance_percentage = (total_score / max_score * 100) if max_score > 0 else 0
    return total_score, max_score, performance_percentage


def build_emotion_summary(score_0_to_1: float) -> tuple[str, str]:
    score_percent = round(float(score_0_to_1) * 100, 1)
    if score_percent >= 80:
        return (
            "Strong Positive Trend",
            f"AI mood score is {score_percent}%. Your recent conversation reflects a strong positive emotional pattern.",
        )
    if score_percent >= 60:
        return (
            "Balanced Positive Trend",
            f"AI mood score is {score_percent}%. Your conversation appears mostly stable with a positive tilt.",
        )
    if score_percent >= 40:
        return (
            "Mixed Emotional Trend",
            f"AI mood score is {score_percent}%. Your recent messages show mixed emotions and some fluctuation.",
        )
    return (
        "Low Mood Trend",
        f"AI mood score is {score_percent}%. Your recent conversation suggests emotional strain and may need extra support.",
    )


# Create your views here.
def user_dashboard(request):
    # --- SECURITY CHECK ADDED ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result
    
    return render(request, 'user_dashboard.html')


def user_doctors(request):
    # --- SECURITY CHECK ADDED ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result

    doctors = TblDoctor.objects.filter(status='active').select_related('profile')
    return render(request, 'user_doctors.html', {'doctors': doctors})


def doctor_detail_review(request, doctor_id):
    # --- SECURITY CHECK MOVED TO TOP AND ROLE CHECK ADDED ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result
    
    # The patient object is now fetched after the security check
    patient = get_object_or_404(TblPatient, login=result)
    doctor = get_object_or_404(TblDoctor, id=doctor_id)
    profile, created = TblProfile.objects.get_or_create(doctor=doctor)
    reviews = TblDoctorReview.objects.filter(doctor=doctor).select_related('patient').order_by('-created_at')

    if request.method == 'POST':
        TblDoctorReview.objects.create(
            patient=patient,
            doctor=doctor,
            review=request.POST['review']
        )
        messages.success(request, "Your review was submitted successfully!")
        return redirect('sentio:doctor_detail_review', doctor_id=doctor.id)

    context = {
        'doctor': doctor,
        'profile': profile,
        'reviews': reviews
    }
    return render(request, 'doctor_detail_review.html', context)


def user_chat_doctors(request):
    # --- SECURITY CHECK ADDED ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result

    doctors = TblDoctor.objects.filter(status='active').select_related('profile')
    return render(request, 'user_chat_doctors.html', {'doctors': doctors})


def user_chat_interface(request, doctor_id):
    # --- ROLE CHECK ADDED TO EXISTING LOGIN CHECK ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result
    
    patient = get_object_or_404(TblPatient, login=result)
    doctor = get_object_or_404(TblDoctor.objects.select_related('profile'), id=doctor_id)

    patient_doctor_mapping, created = TblPatientDoctor.objects.get_or_create(
        patient=patient, 
        doctor=doctor
    )

    if request.method == 'POST':
        message_text = request.POST.get('message')
        if message_text:
            TblChat.objects.create(
                doctor=doctor,
                patient=patient,
                sender='Patient',
                message=message_text
            )
            return redirect('user_chat_interface', doctor_id=doctor_id)

    chat_history = TblChat.objects.filter(
        doctor=doctor, 
        patient=patient
    ).order_by('time_stamp')

    context = {
        'doctor': doctor,
        'patient': patient,
        'chat_history': chat_history,
    }
    return render(request, 'user_chat_interface.html', context)


def user_assessment(request):
    # --- ROLE CHECK ADDED TO EXISTING LOGIN CHECK ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result
    
    patient = get_object_or_404(TblPatient, login=result)
    if request.method == 'POST':
        selected_question_ids = request.session.get(ASSESSMENT_SESSION_KEY, [])
        if not selected_question_ids:
            messages.error(request, "Assessment session expired. Please start again.")
            return redirect('user_assessment')
        question_map = {
            question.question_id: question
            for question in TblQuestions.objects.filter(question_id__in=selected_question_ids)
        }
        questions = [
            question_map[q_id]
            for q_id in selected_question_ids
            if q_id in question_map
        ]
    else:
        all_question_ids = list(TblQuestions.objects.values_list('question_id', flat=True))
        if not all_question_ids:
            messages.error(request, "No assessment questions are available.")
            return redirect('user_dashboard')
        selected_question_ids = random.sample(
            all_question_ids,
            k=min(ASSESSMENT_QUESTION_COUNT, len(all_question_ids))
        )
        request.session[ASSESSMENT_SESSION_KEY] = selected_question_ids
        request.session.modified = True
        question_map = {
            question.question_id: question
            for question in TblQuestions.objects.filter(question_id__in=selected_question_ids)
        }
        questions = [
            question_map[q_id]
            for q_id in selected_question_ids
            if q_id in question_map
        ]

    if request.method == 'POST':
        TblResponse.objects.filter(patient=patient).delete()

        for question in questions:
            selected_option_key = request.POST.get(f'question_{question.question_id}')
            if selected_option_key:
                TblResponse.objects.create(
                    patient=patient,
                    question=question,
                    option=selected_option_key
                )

        total_score, max_score, performance_percentage = calculate_assessment_metrics(
            questions,
            request.POST,
        )
        TblAssessmentResult.objects.create(
            patient=patient,
            total_score=total_score,
            max_score=max_score,
            performance_percentage=performance_percentage
        )
        request.session.pop(ASSESSMENT_SESSION_KEY, None)
        messages.success(request, "Assessment submitted successfully!")
        return redirect('user_assessment_result')

    return render(request, 'user_assessment.html', {'questions': questions})


def user_assessment_result(request):
    # --- THIS VIEW WAS ALREADY CORRECT, NO CHANGES NEEDED ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result
        
    patient = get_object_or_404(TblPatient, login=result)
    latest_result = TblAssessmentResult.objects.filter(patient=patient).first()
    past_results = TblAssessmentResult.objects.filter(patient=patient).all()
    latest_emotion = TblEmotionAnalysis.objects.filter(patient=patient).first()
    emotion_summary_title = None
    emotion_summary_message = None
    if latest_emotion:
        emotion_summary_title, emotion_summary_message = build_emotion_summary(latest_emotion.total_score)

    status = ""
    status_color = ""
    status_message = ""

    if latest_result:
        score = latest_result.performance_percentage
        if score >= 80:
            status = "Excellent"; status_color = "bg-success"; status_message = "You are showing excellent mental well-being. Keep up the great work!"
        elif score >= 60:
            status = "Good"; status_color = "bg-info"; status_message = "You have a positive state of mind. Continue your healthy habits."
        elif score >= 40:
            status = "Moderate"; status_color = "bg-warning"; status_message = "You may be facing some challenges. Consider speaking with a professional."
        else:
            status = "Needs Attention"; status_color = "bg-danger"; status_message = "It's important to seek support. Our doctors are here to help you."

    recommendations = build_recommendations(
        latest_result.performance_percentage if latest_result else 0,
        latest_emotion,
    )

    chart_labels = []
    questionnaire_scores = []
    emotion_scores = []
    ordered_results = list(past_results.order_by('created_at'))
    for result_item in ordered_results:
        chart_labels.append(result_item.created_at.strftime("%d %b %Y %H:%M"))
        questionnaire_scores.append(round(float(result_item.performance_percentage), 2))
        linked_emotion = getattr(result_item, 'emotion_analysis', None)
        if linked_emotion is not None:
            emotion_scores.append(round(float(linked_emotion.total_score) * 100, 2))
        else:
            emotion_scores.append(None)

    context = {
        'latest_result': latest_result,
        'past_results': past_results,
        'status': status,
        'status_color': status_color,
        'status_message': status_message,
        'latest_emotion': latest_emotion,
        'emotion_summary_title': emotion_summary_title,
        'emotion_summary_message': emotion_summary_message,
        'recommendations': recommendations,
        'chart_labels': chart_labels,
        'questionnaire_scores': questionnaire_scores,
        'emotion_scores': emotion_scores,
    }
    return render(request, 'user_assessment_result.html', context)


def about_page(request):
    # --- SECURITY CHECK ADDED (assuming it's for logged-in users) ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result
        
    return render(request, 'about.html')


def user_resources(request):
    # --- SECURITY CHECK ADDED ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result

    articles = TblArticles.objects.all().order_by('-created_at')
    videos = TblVideos.objects.all().order_by('-created_at')
    
    context = { 'articles': articles, 'videos': videos }
    return render(request, 'user_resources.html', context)


def view_article(request, article_id):
    # --- SECURITY CHECK ADDED ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result

    article = get_object_or_404(TblArticles, article_id=article_id)
    context = { 'article': article }
    return render(request, 'view_article.html', context)


def view_video(request, video_id):
    # --- SECURITY CHECK ADDED ---
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result

    video = get_object_or_404(TblVideos, video_id=video_id)
    context = { 'video': video }
    return render(request, 'view_video.html', context)


def user_mental_chatbot(request):
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result

    patient = get_object_or_404(TblPatient, login=result)
    chats = request.session.get('mental_ai_chats', [])

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'send':
            user_message = (request.POST.get('message') or '').strip()
            if not user_message:
                messages.error(request, "Please enter a message.")
                return redirect('user_mental_chatbot')
            try:
                ai_response = engine.generate_chatbot_response(user_message)
                chats.append({
                    "user_query": ai_response["user_query"],
                    "chatbot_response": ai_response["chatbot_response"],
                    "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
                })
                request.session['mental_ai_chats'] = chats
                request.session.modified = True
            except Exception as exc:
                messages.error(request, f"Chatbot inference failed: {exc}")
            return redirect('user_mental_chatbot')

        if action == 'analyze':
            user_sentences = [chat["user_query"] for chat in chats]
            if len(user_sentences) < 3:
                messages.error(request, "Please send at least 3 chat messages before analysis.")
                return redirect('user_mental_chatbot')

            try:
                sentiment_data = engine.analyze_sentiment(user_sentences)
                percentage = float(sentiment_data["total_score"]) * 100
                assessment_result = TblAssessmentResult.objects.create(
                    patient=patient,
                    total_score=int(round(percentage)),
                    max_score=100,
                    performance_percentage=round(percentage, 2),
                )
                TblEmotionAnalysis.objects.create(
                    patient=patient,
                    assessment_result=assessment_result,
                    total_score=float(sentiment_data["total_score"]),
                    positive_count=int(sentiment_data["positive_score"]),
                    negative_count=int(sentiment_data["negative_score"]),
                    sentence_count=int(sentiment_data["sentence_count"]),
                )
                messages.success(request, "Emotion analysis complete. Added to your tracking history.")
                return redirect('user_assessment_result')
            except Exception as exc:
                messages.error(request, f"Emotion analysis failed: {exc}")
                return redirect('user_mental_chatbot')

        if action == 'clear':
            request.session['mental_ai_chats'] = []
            request.session.modified = True
            messages.info(request, "Chatbot session cleared.")
            return redirect('user_mental_chatbot')

    context = {
        'chats': chats,
        'analysis_enabled': len(chats) >= 3,
        'show_analysis_popup': len(chats) == 3,
    }
    return render(request, 'user_mental_chatbot.html', context)






#edit profile
def user_profile(request):
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result

    # 'result' is the login_object from check_user_role
    patient = get_object_or_404(TblPatient, login=result)
    
    context = {
        'patient': patient,
        'login': result
    }
    return render(request, 'user_profile.html', context)

def edit_profile(request):
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result

    patient = get_object_or_404(TblPatient, login=result)

    if request.method == 'POST':
        form = EditProfileForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('user_profile')
    else:
        form = EditProfileForm(instance=patient)

    return render(request, 'edit_profile.html', {'form': form})

def change_password(request):
    is_valid, result = check_user_role(request)
    if not is_valid:
        return result

    if request.method == 'POST':
        form = ChangePasswordForm(request.POST, request=request)
        if form.is_valid():
            # Update the password in TblLogin
            result.password = form.cleaned_data['new_password']
            result.save()
            messages.success(request, "Password changed successfully!")
            return redirect('user_profile')
    else:
        form = ChangePasswordForm(request=request)

    return render(request, 'change_password.html', {'form': form})