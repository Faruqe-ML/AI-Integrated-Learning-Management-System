from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views
app_name = 'LoginApp'
urlpatterns = [
    path('login/', views.login, name='login'),
    path('login_view/', views.login_view, name='login_view'),
    path('verify_otp2/', views.verify_otp2, name= 'verify_otp2'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)