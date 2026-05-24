from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

app_name = 'ExaminationApp'

urlpatterns = [
    path('admit_card_popup/<int:id>/', views.admit_card_popup, name='admit_card_popup'),
    path('admit_card/<int:id>/', views.admit_card, name='admit_card'),
    path('exam_access/<int:student_id>/', views.exam_access, name='exam_access'),
    path('grant_access/<int:student_id>/', views.grant_access, name='grant_access'),
    path('start_exam/<int:student_id>/<int:exam_id>/', views.start_exam, name='start_exam'),
    path('getready/<int:student_id>/<int:exam_id>/', views.getready, name='getready'),
    path("startSession/<int:student_id>/<int:exam_id>/<str:section>/",views.startSession, name="startSession")


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)