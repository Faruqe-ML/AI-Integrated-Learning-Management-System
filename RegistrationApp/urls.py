from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views
app_name = 'RegistrationApp'
urlpatterns = [
    path('register/', views.register, name= 'register'),
    path('/submit_registration', views.submit_registration, name= 'submit_registration'),
    path('/verify_otp', views.verify_otp, name= 'verify_otp'),





]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)