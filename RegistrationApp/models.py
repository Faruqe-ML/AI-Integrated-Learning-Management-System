from django.db import models
from django.contrib.auth.models import User

class StudentRegistration(models.Model):

    COURSE_CHOICES = [
        ('SELECT', 'Select Your Course'),
        ('BCA', 'Bachelor of Computer Application'),
        ('MCA', 'Master of Computer Application'),
        ('BBA', 'Bachelor of Business Administration'),
        ('MBA', 'Master of Business Administration'),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    course = models.CharField(max_length=50, choices=COURSE_CHOICES, default='SELECT')
    date_of_birth = models.DateField()
    street = models.CharField(max_length=300)
    city = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    mobile = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)

    enrollment_number = models.CharField(max_length=20)

    profile_image = models.ImageField(upload_to='students_image/', null=True, blank=True)

    username = models.CharField(max_length=100)
    plain_password = models.CharField(max_length=50)

    # ✅ NEW FIELD
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.first_name


class UserImages(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE )
    face_image = models.ImageField(upload_to='students_image/')

    def __str__(self):
        return self.user.username