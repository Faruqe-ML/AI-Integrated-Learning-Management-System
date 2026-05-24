import base64
from datetime import datetime
import os
import random
import re
import shutil

from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render

from HomepageApp.models import StatItem, HeroSection, TrendingTopic, FeaturedCourse, Footer, TrendingCourse
from utility import generate_otp, send_otp_email
from .forms import StudentRegistrationForm
from .models import StudentRegistration, UserImages


# Create your views here.
def register(request):
    form = StudentRegistrationForm()
    return render(request,'registrationApp/register.html', {'form' : form})

def submit_registration(request):


    if request.method == 'POST':

        form = StudentRegistrationForm(request.POST, request.FILES)

        if form.is_valid():

            data = form.cleaned_data

            # =========================
            # ✅ STORE FORM DATA
            # =========================
            request.session['form_data'] = {
                'first_name': data['first_name'],
                'last_name': data['last_name'],
                "course": data['course'],
                'date_of_birth': str(data['date_of_birth']),
                'street': data['street'],
                'city': data['city'],
                'country': data['country'],
                'mobile': "+91" + data['mobile'],
                'email': data['email'],
            }


            # =========================
            # 📸 IMAGE HANDLING (BASE64)
            # =========================
            image = request.POST.get('profile_image_base64')

            if image:

                # split base64 header
                try:
                    format, imgstr = image.split(';base64,')
                except ValueError:
                    imgstr = image
                    format = 'image/jpeg'

                ext = format.split('/')[-1]

                # safe filename
                first = re.sub(r'[^a-zA-Z0-9]', '', data['first_name'])
                last = re.sub(r'[^a-zA-Z0-9]', '', data['last_name'])

                new_name = f"{first}_{last}.{ext}"

                # decode image
                decoded_image = ContentFile(
                    base64.b64decode(imgstr),
                    name=new_name
                )

                fs = FileSystemStorage(location='media/temp/')
                filename = fs.save(new_name, decoded_image)

                request.session['temp_image'] = filename

            # =========================
            # 📩 OTP GENERATION
            # =========================
            email = data['email']
            otp = generate_otp()

            send_otp_email(email, otp, "Registration")

            request.session['email'] = email
            request.session['otp'] = otp

            return render(request, 'RegistrationApp/register.html', {
                'message': 'OTP sent to your email',
                'otp': otp,
                'show_otp': True,  # 🔥 THIS IS REQUIRED

            })

        else:
            print("FORM ERRORS:", form.errors)

    return render(request, 'registrationApp/register.html', {
        'form': StudentRegistrationForm()
    })


def verify_otp(request):

    if request.method == "POST":

        user_otp = request.POST.get('otp')
        session_otp = request.session.get('otp')
        print(user_otp)
        print(session_otp)

        if str(user_otp) != str(session_otp):
            return render(request, "registrationApp/verify_otp.html", {
                "error": "Invalid OTP"
            })

        # =========================
        # GET SESSION DATA
        # =========================
        data = request.session.get('form_data')
        temp_image = request.session.get('temp_image')

        if not data:
            return render(request, "registrationApp/verify_otp.html", {
                "error": "Session expired. Please register again."
            })

        # =========================
        # DATE FIX
        # =========================
        dob = data['date_of_birth']
        if isinstance(dob, str):
            dob = datetime.strptime(dob, "%Y-%m-%d").date()

        # =========================
        # PASSWORD LOGIC
        # =========================
        raw_password = f"AU{data['first_name']}{dob.year}"

        # =========================
        # CREATE USER (SAFE)
        # =========================
        user, created = User.objects.get_or_create(
            username=data['email'],
            defaults={
                "password": raw_password
            }
        )

        if created:
            user.set_password(raw_password)
            user.save()

        # =========================
        # CREATE STUDENT
        # =========================
        obj = StudentRegistration(
            first_name=data['first_name'],
            last_name=data['last_name'],
            course=data['course'],
            date_of_birth=dob,
            street=data['street'],
            city=data['city'],
            country=data['country'],
            mobile=data['mobile'],
            email=data['email'],
            username=data['email'],
            plain_password=raw_password,
            enrollment_number="A" + str(random.randint(10**13, 10**14 - 1)) + "(el)",
            is_verified=True
        )

        obj.save()

        # =========================
        # IMAGE SAVE + MOVE
        # =========================
        if temp_image:

            temp_path = os.path.join('media/temp/', temp_image)
            final_path = os.path.join('media/students_image/', temp_image)

            if os.path.exists(temp_path):
                shutil.move(temp_path, final_path)

            obj.profile_image = f"students_image/{temp_image}"
            obj.save()

            # =========================
            # SAVE FACE IMAGE IN DB
            # =========================
            if os.path.exists(final_path):

                with open(final_path, 'rb') as f:
                    django_file = ContentFile(f.read(), name=temp_image)

                UserImages.objects.create(
                    user=user,
                    face_image=django_file
                )

        # =========================
        # CLEAN SESSION
        # =========================
        request.session.flush()

        return render(request, "registrationApp/success.html", {
            "message": "Registration Successful!",
            "student": obj
        })

    return render(request, "registrationApp/verify_otp.html")