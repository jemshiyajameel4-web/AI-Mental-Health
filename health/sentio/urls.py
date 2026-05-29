
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include
from .import views

app_name = 'sentio'
urlpatterns = [
        # INDEX
    path('', views.index, name='index'),

    # REGISTRATION
    path('patient-register/', views.patient_register, name='patient_register'),
    

    # LOGIN / LOGOUT
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('feedback/', views.feedback, name='feedback'),
    path('doctors/', views.user_doctors, name='user_doctors'),
path('doctor/<int:doctor_id>/', views.doctor_detail_review, name='doctor_detail_review'),



]
if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)






