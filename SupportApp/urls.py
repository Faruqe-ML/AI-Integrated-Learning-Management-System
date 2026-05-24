from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

app_name = 'SupportApp'

urlpatterns = [
    path('support/<int:id>/', views.support, name='support')


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)