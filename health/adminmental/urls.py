from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include
from .import views

app_name = 'adminmental'
urlpatterns = [
        # INDEX
    path('', views.admin_dashboard, name='admin_dashboard'),
    path('admin_patients/', views.admin_patients, name='admin_patients'),

    path('manage_doctors/', views.admin_manage_doctors, name='admin_manage_doctors'),
path('add_doctor/', views.admin_add_doctor, name='admin_add_doctor'),
path('edit_doctor/', views.admin_edit_doctor, name='admin_edit_doctor'),
path('delete_doctor/', views.admin_delete_doctor, name='admin_delete_doctor'),


    # Articles
    path('admin-articles/', views.admin_articles, name='admin_articles'),
    path('admin-add-article/', views.admin_add_article, name='admin_add_article'),
    path('admin-edit-article/', views.admin_edit_article, name='admin_edit_article'),
    path('admin-delete-article/', views.admin_delete_article, name='admin_delete_article'),

    # Videos
    path('admin-videos/', views.admin_videos, name='admin_videos'),
    path('admin-add-video/', views.admin_add_video, name='admin_add_video'),
    path('admin-edit-video/', views.admin_edit_video, name='admin_edit_video'),
    path('admin-delete-video/', views.admin_delete_video, name='admin_delete_video'),
    path('admin-feedback/', views.admin_feedback, name='admin_feedback'),

    # Questions
    path('manage-questions/', views.admin_manage_questions, name='admin_manage_questions'),
    path('edit-question/', views.admin_edit_question, name='admin_edit_question'), # Note: No ID in URL, it's in the POST data
    path('delete-question/<int:question_id>/', views.admin_delete_question, name='admin_delete_question'),

    path('admin-doctor-reviews/', views.admin_doctor_reviews, name='admin_doctor_reviews'),


]