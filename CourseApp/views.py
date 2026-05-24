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

from CourseApp.models import Module, ModuleContent
from DashboardApp.models import DashboardContent
from LearningPortalApp.models import CourseContent, Syllabus
from RegistrationApp.forms import StudentRegistrationForm
from RegistrationApp.models import StudentRegistration
from utility import generate_otp, send_otp_email



# Create your views here.
def computerinformationtechnology(request, student_id, course_id):

    current_course = CourseContent.objects.filter(id=course_id).first()
    student = StudentRegistration.objects.filter(id=student_id).first()

    modules = Module.objects.filter(course=current_course).order_by('order')

    # all module contents for this course (via module relationship)
    module_contents = ModuleContent.objects.filter(
        module__course=current_course
    ).order_by('order')

    return render(request, "CourseApp/course.html", {
        'course': current_course,
        'student': student,
        'modules': modules,

    })

def basicmathematic(request, student_id, course_id):
    # Get the specific course
    current_course = CourseContent.objects.filter(id=course_id).first()

    # Get student from database

    student = StudentRegistration.objects.filter(id=student_id).first()

    return render(request, "CourseApp/course.html", {
        'course': current_course,
        'student': student,
    })



def programminginc(request, student_id, course_id):
    # Get the specific course
    current_course = CourseContent.objects.filter(id=course_id).first()

    # Get student from database

    student = StudentRegistration.objects.filter(id=student_id).first()

    return render(request, "CourseApp/course.html", {
        'course': current_course,
        'student': student,
    })



def businesscommunication(request, student_id, course_id):
    # Get the specific course
    current_course = CourseContent.objects.filter(id=course_id).first()

    # Get student from database

    student = StudentRegistration.objects.filter(id=student_id).first()

    return render(request, "CourseApp/course.html", {
        'course': current_course,
        'student': student,
    })


def datastructureusingc(request, student_id, course_id):
    # Get the specific course
    current_course = CourseContent.objects.filter(id=course_id).first()

    # Get student from database

    student = StudentRegistration.objects.filter(id=student_id).first()

    return render(request, "CourseApp/course.html", {
        'course': current_course,
        'student': student,
    })


def operatingsystemconcepts(request, student_id, course_id):
    # Get the specific course
    current_course = CourseContent.objects.filter(id=course_id).first()

    # Get student from database

    student = StudentRegistration.objects.filter(id=student_id).first()

    return render(request, "CourseApp/course.html", {
        'course': current_course,
        'student': student,
    })



def computationalstatistics(request, student_id, course_id):
    # Get the specific course
    current_course = CourseContent.objects.filter(id=course_id).first()

    # Get student from database

    student = StudentRegistration.objects.filter(id=student_id).first()

    return render(request, "CourseApp/course.html", {
        'course': current_course,
        'student': student,
    })


def introductiontodbms(request, student_id, course_id):
    # Get the specific course
    current_course = CourseContent.objects.filter(id=course_id).first()

    # Get student from database

    student = StudentRegistration.objects.filter(id=student_id).first()

    return render(request, "CourseApp/course.html", {
        'course': current_course,
        'student': student,
    })

class Course:
    pass

def syllabus(request, student_id, course_id):
    course = get_object_or_404(CourseContent, id=course_id)
    syllabus = Syllabus.objects.filter(course=course)
    student = StudentRegistration.objects.filter(id=student_id).first()
    print(student.first_name)
    return render(request, "CourseApp/syllabus.html", {
        'course': course,
        'syllabus': syllabus,
        'student': student
    })

def syllabusPDF(request, student_id, course_id):
    course = get_object_or_404(CourseContent, id=course_id)
    #syllabus = Syllabus.objects.filter(course=course).first()
    print("DEBUG:", course.study_material)  # ✔ prints in terminal
    print("URL:", course.study_material.url)
    student_id = request.session.get('student_id')
    student = StudentRegistration.objects.filter(id=student_id).first()



    return render(request, "CourseApp/syllabusPDF.html", {
        'course': course,
        'student': student
    })

def coursecontents(request, student_id, course_id, content_id):

    course = get_object_or_404(CourseContent, id=course_id)
    student = get_object_or_404(StudentRegistration, id=student_id)
    modules = Module.objects.filter(course=course).order_by('order')
    content = get_object_or_404(ModuleContent, id=content_id)
    content_description = content.description

    print(content_description)
    print("*" * 50)

    syllabus = Syllabus.objects.filter(course=course)

    return render(request, "CourseApp/coursecontents.html", {
        'student': student,
        'course': course,
        'syllabus': syllabus,
        'modules' : modules,
        'content_des' : content_description
    })














