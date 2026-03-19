from django.contrib import admin
from .models import Course, Lesson, Enrollment, Question, Choice, Submission, Instructor, Learner


class ChoiceInline(admin.TabularInline):
    model = Choice


class QuestionInline(admin.TabularInline):
    model = Question


class LessonInline(admin.TabularInline):
    model = Lesson


class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]


class LessonAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]


class CourseAdmin(admin.ModelAdmin):
    inlines = [LessonInline]


admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Enrollment)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)
admin.site.register(Instructor)
admin.site.register(Learner)