from django.contrib import admin
from .models import ExamSchedule, QuestionBank


# =========================
# Exam Schedule Admin
# =========================
@admin.register(ExamSchedule)
class ExamScheduleAdmin(admin.ModelAdmin):
    list_display = ('id', 'course', 'exam_date', 'access_key')
    search_fields = ('course__coursename', 'access_key')
    list_filter = ('exam_date',)


# =========================
# Question Bank Admin
# =========================
@admin.register(QuestionBank)
class QuestionBankAdmin(admin.ModelAdmin):

    list_display = ('id', 'exam', 'section', 'short_question')
    list_filter = ('section', 'exam')
    search_fields = ('question', 'case_study')

    def short_question(self, obj):
        return obj.question[:60]