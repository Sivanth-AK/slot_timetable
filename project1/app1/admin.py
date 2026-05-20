from django.contrib import admin

# Register your models here.
from .models import Student
admin.site.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=('regno','name','cgpa','dept')