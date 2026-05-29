from django.conf import settings
from django.conf.urls.static import static
from django.urls import path,include
from .import views


urlpatterns = [
        # INDEX
    path('', views.doctor_dashboard, name='doctor_dashboard'),
path('manage-profile/', views.doctor_manage_profile, name='doctor_manage_profile'),
path('chat/', views.doctor_chat, name='doctor_chat'),
    path('chat/<int:patient_id>/', views.doctor_chat, name='doctor_chat_with_patient'),
        path('reviews/', views.doctor_view_reviews, name='doctor_view_reviews'),
    
]
if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)






