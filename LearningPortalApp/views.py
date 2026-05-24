import base64
from datetime import datetime
import os
import random
import re
import shutil

from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods

from DashboardApp.models import DashboardContent
from LearningPortalApp.models import CourseContent
from RegistrationApp.forms import StudentRegistrationForm
from RegistrationApp.models import StudentRegistration
from utility import generate_otp, send_otp_email



# Create your views here.
def mainpage(request, id):  # Change parameter name to 'id'
    student = get_object_or_404(StudentRegistration, id=id)

    course = CourseContent.objects.all()
    # rest of your view logic
    return render(request, 'LearningPortalApp/mainpage.html', {'student': student, 'course': course})


