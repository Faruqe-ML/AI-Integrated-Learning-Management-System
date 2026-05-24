from django.db import models

from LearningPortalApp.models import CourseContent


class Module(models.Model):
    course = models.ForeignKey(CourseContent, on_delete=models.CASCADE, related_name='modules')
    module_title = models.CharField(max_length=200)


    order = models.IntegerField(default=0)

    def __str__(self):
        return self.module_title

    class Meta:
        ordering = ['order']


class ModuleContent(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='contents')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['order']
