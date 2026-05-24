from django.db import models


class DashboardContent(models.Model):
    title = models.CharField(max_length=200)
    link = models.CharField(max_length=300)  # 👈 ADD THIS
    image = models.ImageField(upload_to='dashboard_img/')
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class StudentRegistration:
    pass