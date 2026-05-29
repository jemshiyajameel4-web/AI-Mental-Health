from django.conf import settings
from django.conf.urls.static import static
from django.urls import path,include
from .import views


urlpatterns = [
        # INDEX
    path('', views.user_dashboard, name='user_dashboard'),
    path('mental-chatbot/', views.user_mental_chatbot, name='user_mental_chatbot'),
    path('doctors/', views.user_doctors, name='user_doctors'),
path('doctor/<int:doctor_id>/', views.doctor_detail_review, name='doctor_detail_review'),
 path('chat-doctors/', views.user_chat_doctors, name='user_chat_doctors'),
    path('chat/<int:doctor_id>/', views.user_chat_interface, name='user_chat_interface'),

     path('assessment/', views.user_assessment, name='user_assessment'),
    path('assessment/result/', views.user_assessment_result, name='user_assessment_result'),
     path('about/', views.about_page, name='about_page'),

       path('resources/', views.user_resources, name='user_resources'),
    path('resources/article/<int:article_id>/', views.view_article, name='view_article'),
    path('resources/video/<int:video_id>/', views.view_video, name='view_video'),


     # Profile URLs
    path('profile/', views.user_profile, name='user_profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('profile/change-password/', views.change_password, name='change_password'),
]

if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
