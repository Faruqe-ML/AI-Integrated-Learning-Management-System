from django.db import models
from LearningPortalApp.models import CourseContent


class ExamSchedule(models.Model):
    course = models.ForeignKey(CourseContent, on_delete=models.CASCADE)
    exam_date = models.DateField()
    access_key = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.course.coursename} - {self.exam_date}"

class QuestionBank(models.Model):

    SECTION_CHOICES = [
        ("A", "Section A"),
        ("B", "Section B"),
        ("C", "Section C"),
    ]

    exam = models.ForeignKey(ExamSchedule, on_delete=models.CASCADE)
    section = models.CharField(max_length=1, choices=SECTION_CHOICES)

    # COMMON FIELD
    question = models.TextField()

    # SECTION A (theory)
    answer = models.TextField(blank=True, null=True)

    # SECTION B (case study)
    case_study = models.TextField(blank=True, null=True)
    question1 = models.TextField(blank=True, null=True)
    question2 = models.TextField(blank=True, null=True)
    answer1 = models.TextField(blank=True, null=True)
    answer2 = models.TextField(blank=True, null=True)

    # SECTION C (MCQ)
    option1 = models.CharField(max_length=255, blank=True, null=True)
    option2 = models.CharField(max_length=255, blank=True, null=True)
    option3 = models.CharField(max_length=255, blank=True, null=True)
    option4 = models.CharField(max_length=255, blank=True, null=True)
    correct_option = models.CharField(max_length=1, blank=True, null=True)

    def __str__(self):
        return f"{self.exam} - {self.section}"