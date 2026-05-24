from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

app_name = 'CourseApp'

urlpatterns = [
    path('computerinformationtechnology/<int:student_id>/<int:course_id>/', views.computerinformationtechnology,name='computerinformationtechnology'),
    path('basicmathematic/<int:student_id>/<int:course_id>/', views.basicmathematic, name='basicmathematic'),
    path('programminginc/<int:student_id>/<int:course_id>/', views.programminginc, name='programminginc'),
    path('businesscommunication/<int:student_id>/<int:course_id>/', views.businesscommunication, name='businesscommunication'),
    path('datastructureusingc/<int:student_id>/<int:course_id>/', views.datastructureusingc, name='datastructureusingc'),
    path('operatingsystemconcepts/<int:student_id>/<int:course_id>/', views.operatingsystemconcepts, name='operatingsystemconcepts'),
    path('computationalstatistics/<int:student_id>/<int:course_id>/', views.computationalstatistics, name='computationalstatistics'),
    path('introductiontodbms/<int:student_id>/<int:course_id>/', views.introductiontodbms, name='introductiontodbms'),

    path('syllabus/<int:student_id>/<int:course_id>/', views.syllabus, name='syllabus'),
    path('syllabusPDF/<int:student_id>/<int:course_id>/', views.syllabusPDF, name='syllabusPDF'),
    path('coursecontents/<int:student_id>/<int:course_id>/<int:content_id>/', views.coursecontents, name='coursecontents')





]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)