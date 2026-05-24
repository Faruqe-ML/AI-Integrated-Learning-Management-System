from django.contrib import admin
from .models import StudentRegistration, UserImages


@admin.register(StudentRegistration)
class StudentRegistrationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'first_name',
        'last_name',
        'email',
        'mobile',
        'is_verified'
    )

    search_fields = ('first_name', 'email', 'mobile')
    list_display_links = ('id', 'first_name')


@admin.register(UserImages)
class UserImagesAdmin(admin.ModelAdmin):
    list_display = ('user', 'face_image')
    search_fields = ('user__username',)