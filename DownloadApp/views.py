import os

from django.http import Http404, FileResponse
from django.shortcuts import render, get_object_or_404

from LearningPortalApp.models import CourseContent
from RegistrationApp.models import StudentRegistration


def download(request, student_id):

    student = get_object_or_404(StudentRegistration, id=student_id)
    courses = CourseContent.objects.all()

    return render(request, "DownloadApp/download.html", {
        'student': student,
        'courses': courses
    })

def download_course(request, course_id):
    course = get_object_or_404(CourseContent, id=course_id)

    if not course.study_material:
        raise Http404("No file available for this course")

    file_path = course.study_material.path

    return FileResponse(
        open(file_path, 'rb'),
        as_attachment=True,
        filename=os.path.basename(file_path),
    )



