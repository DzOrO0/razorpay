from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(User),
admin.site.register(Category)

class CourseModel(admin.ModelAdmin):
    exclude=["owner"]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.owner=request.user
        super().save_model(request, obj, form, change)


admin.site.register(Courses,CourseModel)

class ModuleModel(admin.ModelAdmin):
    exclude=["order"]

admin.site.register(Module,ModuleModel)

class LessonModel(admin.ModelAdmin):
    exclude=["order"]
admin.site.register(Lesson,LessonModel)