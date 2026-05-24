from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views
app_name = 'HomepageApp'
urlpatterns = [
    path('', views.homepage, name= 'homepage'),
    path('choose/', views.choose, name= 'choose'),
    path('popup/<int:id>/', views.product_popup, name= 'product_popup'),





]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)