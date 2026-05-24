from django.db import models


class CourseContent(models.Model):
    coursename = models.CharField(max_length=200)
    link = models.CharField(max_length=255, null=True, blank=True)
    image = models.ImageField(upload_to='course_img/')
    study_material = models.FileField(upload_to='study_material/', blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.coursename


class Syllabus(models.Model):
    course = models.ForeignKey(CourseContent, on_delete=models.CASCADE, related_name='syllabus')

    # Module 1
    module1_title = models.CharField(max_length=200, default="Module I")
    module1_content = models.TextField(default="")

    # Module 2
    module2_title = models.CharField(max_length=200, default="Module II")
    module2_content = models.TextField(default="")

    # Module 3
    module3_title = models.CharField(max_length=200, default="Module III")
    module3_content = models.TextField(default="")

    # Module 4
    module4_title = models.CharField(max_length=200, default="Module IV")
    module4_content = models.TextField(default="")

    # Module 5
    module5_title = models.CharField(max_length=200, default="Module V")
    module5_content = models.TextField(default="")

    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Syllabus for {self.course.coursename}"

    def get_module_count(self):
        """Returns number of non-empty modules"""
        count = 0
        for i in range(1, 6):
            if getattr(self, f'module{i}_content'):
                count += 1
        return count