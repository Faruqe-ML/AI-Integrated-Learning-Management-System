from django.http import JsonResponse
from django.shortcuts import render, redirect

from QuestionAnswerApp.model_util import get_answer, get_chat_answer
from RegistrationApp.models import StudentRegistration





def questionanswer(request, id):
    student_id = request.session.get('student_id')
    student = StudentRegistration.objects.filter(id=student_id).first()

    return render(request, "QuestionAnswerApp/question-answer.html", {
        "student": student,

    })

def ask(request):
    user_msg = request.GET.get("msg")
    answer = get_answer(user_msg)
    return JsonResponse({"response": answer})

def chat_lms(request, id):
    student_id = request.session.get('student_id')
    student = StudentRegistration.objects.filter(id=student_id).first()

    return render(request, "QuestionAnswerApp/chat_lms.html", {
        "student": student,

    })

def ask_chat(request):
    user_msg = request.GET.get("msg")
    answer = get_chat_answer(user_msg)
    return JsonResponse({"response": answer})



