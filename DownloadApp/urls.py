from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views
app_name = 'DownloadApp'
urlpatterns = [
    path('download/<int:student_id>/', views.download, name='download'),
    path('download_course/<int:course_id>/', views.download_course, name='download_course'),



]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)