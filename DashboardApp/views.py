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
from django.shortcuts import render, redirect
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods

from DashboardApp.models import DashboardContent
from RegistrationApp.forms import StudentRegistrationForm
from RegistrationApp.models import StudentRegistration
from utility import generate_otp, send_otp_email



# Create your views here.
def dashboard(request, id):
    student_id = request.session.get('student_id')
    student = StudentRegistration.objects.filter(id=student_id).first()
    dashboard = DashboardContent.objects.all()

    print("DEBUG DASHBOARD:", dashboard)

    print("=" * 50)
    print(f"Number of dashboard items: {dashboard.count()}")
    for item in dashboard:
        print(f"Item: {item.title}")
        print(f"  - Link field value: '{item.link}'")
        print(f"  - Link field type: {type(item.link)}")
        print(f"  - Is link empty? {not item.link}")
    print("=" * 50)

    return render(request, "DashboardApp/dashboard.html", {
        "student": student,
        "dashboard" : dashboard
    })

