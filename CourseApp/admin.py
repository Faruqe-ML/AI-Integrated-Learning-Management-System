from django.contrib import admin
from .models import CourseContent, Module, ModuleContent



@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ('module_title', 'course', 'order')
    list_filter = ('course',)
    ordering = ('course', 'order')



@admin.register(ModuleContent)
class ModuleContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'module', 'order')
    list_filter = ('module',)
    ordering = ('module', 'order')
