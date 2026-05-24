import base64
from datetime import datetime, date, timedelta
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
from ExaminationApp.models import ExamSchedule, QuestionBank

from LearningPortalApp.models import CourseContent
from RegistrationApp.forms import StudentRegistrationForm
from RegistrationApp.models import StudentRegistration
from utility import generate_otp, send_otp_email, generate_access_key
from .models import ExamSchedule


# Create your views here.
def admit_card_popup(request, id):
    student = StudentRegistration.objects.filter(id=id).first()

    return render(request, "ExaminationApp/admit_card_popup.html", {
        "student": student

    })


def admit_card(request, id):
    student = get_object_or_404(StudentRegistration, id=id)

    courses = CourseContent.objects.all()

    start_date = date.today()

    for i, course in enumerate(courses):

        # check if already exists
        if not ExamSchedule.objects.filter(course=course).exists():
            ExamSchedule.objects.create(
                course=course,
                exam_date=start_date + timedelta(days=i * 3),
                access_key=generate_access_key()
            )
    exams = ExamSchedule.objects.all()

    return render(request, "ExaminationApp/admit_card.html", {
        "student": student,
        "exams": exams
    })


def exam_access(request, student_id):
    student = get_object_or_404(StudentRegistration, id=student_id)

    return render(request, "ExaminationApp/exam_access.html", {
        "student": student,  # ✅ full object, not just ID
    })


def grant_access(request, student_id):
    student = get_object_or_404(StudentRegistration, id=student_id)

    context = {
        "student": student,
    }

    if request.method == "POST":
        access_key = request.POST.get("access_key", "").strip()

        try:
            exam = ExamSchedule.objects.get(access_key=access_key)

            context["exam"] = exam
            return render(request, "ExaminationApp/examination.html", context)

        except ExamSchedule.DoesNotExist:
            context["error"] = "Invalid Access Key"

    return render(request, "ExaminationApp/exam_access.html", context)


def start_exam(request, student_id, exam_id):
    student = get_object_or_404(StudentRegistration, id=student_id)
    exam = ExamSchedule.objects.filter(id=exam_id).first()

    return render(request, "ExaminationApp/start_exam.html", {
        "student": student,
        "exam": exam,

    })

def getready(request, student_id, exam_id):
    print(exam_id)

    student = get_object_or_404(StudentRegistration, id=student_id)
    exam = get_object_or_404(ExamSchedule, id=exam_id)

    section = None

    if request.method == "POST":
        section = request.POST.get("section")

    request.session["section"] = section

    print(section)

    return render(request, "ExaminationApp/start_exam.html", {
        "student": student,
        "exam": exam,
        "section": request.session.get("section")
    })






def startSession(request, student_id, exam_id, section):

    print(student_id, exam_id, section)

    student = get_object_or_404(StudentRegistration, id=student_id)
    exam = get_object_or_404(ExamSchedule, id=exam_id)

    if section == "A":

        question_qs = QuestionBank.objects.filter(
            exam=exam,
            section="A"
        )

        questions = random.sample(
            list(question_qs),
            min(4, question_qs.count())
        )

        return render(request, "ExaminationApp/sessionA.html", {
            "student": student,
            "exam": exam,
            "questions": questions,
            "current_section": section
        })
    elif section == "B":

        question_qs = QuestionBank.objects.filter(
            exam=exam,
            section="B"
        )

        questions = random.sample(
            list(question_qs),
            min(2, question_qs.count())
        )

        return render(request, "ExaminationApp/sessionB.html", {
            "student": student,
            "exam": exam,
            "questions": questions,
            "current_section": section
        })

    elif section == "C":

        question_qs = QuestionBank.objects.filter(
            exam=exam,
            section="C"
        )

        questions = random.sample(
            list(question_qs),
            min(20, question_qs.count())
        )

        return render(request, "ExaminationApp/sessionC.html", {
            "student": student,
            "exam": exam,
            "questions": questions,
            "current_section": section
        })

    return render(request, "ExaminationApp/start_exam.html", {
        "student": student,
    })
