from django.shortcuts import render

from RegistrationApp.models import StudentRegistration


def icard(request, student_id):
    student = StudentRegistration.objects.filter(id=student_id).first()

    return render(request, "ICardApp/icard.html", {'student' : student

    })

