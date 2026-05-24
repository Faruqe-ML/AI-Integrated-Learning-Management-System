import os
import random
import uuid

import requests
from django.shortcuts import render, redirect
from twilio.rest import Client
from django.conf import settings
from django.http import HttpResponse
from django.core.mail import send_mail


client = Client(
    settings.TWILIO_ACCOUNT_SID,
    settings.TWILIO_AUTH_TOKEN
)

def generate_otp():
    return random.randint(100000, 999999)


def send_otp_email(email, otp, catagory):
    send_mail(
        'OTP for Your Registration',
        f"Dear User,\n\nYour One-Time Password (OTP) for {catagory} is {otp}.\n\nThis OTP is valid for a short time. Please do not share it with anyone.",
        'faruqeansari9@gmail.com',
        [email],
        fail_silently=False,
    )


def send_otp(phone_number, otp):

    message = client.messages.create(
        body=f"Your OTP is {otp}",
        from_=settings.TWILIO_PHONE_NUMBER,
        to=phone_number
    )

    return message.sid

def send_otp_view(request, otp):
    if request.method == "POST":
        email = request.POST['email']
        mobile = request.POST['mobile']

        otp = generate_otp()

        # send OTP
        send_otp_email(email, otp)


        # store OTP in session
        request.session['otp'] = otp
        request.session['email'] = email

        return redirect('verify_otp')

    return render(request, 'send_otp.html')

def verify_otp_view(request):
    if request.method == "POST":
        user_otp = request.POST['otp']
        session_otp = str(request.session.get('otp'))

        if user_otp == session_otp:
            return render(request, "success.html")
        else:
            return render(request, "verify.html", {"error": "Invalid OTP"})

    return render(request, "verify.html")


def generate_access_key():
    return str(uuid.uuid4()).replace("-", "").upper()[:10]