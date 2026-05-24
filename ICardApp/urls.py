from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views
app_name = 'ICardApp'
urlpatterns = [
    path('icard/<int:student_id>/', views.icard, name= 'icard'),



]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)