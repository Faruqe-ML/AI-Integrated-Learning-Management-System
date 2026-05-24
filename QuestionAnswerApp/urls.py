from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

app_name = 'QuestionAnswerApp'

urlpatterns = [
    path('questionanswer/<int:id>/', views.questionanswer, name='questionanswer'),
    path('chat_lms/<int:id>/', views.chat_lms, name='chat_lms'),
    path("ask/", views.ask, name="ask"),
    path("ask_chat/", views.ask_chat, name="ask_chat"),


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)