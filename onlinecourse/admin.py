from django.contrib import admin
from .models import Course, Lesson, Enrollment, Question, Choice, Submission

# Inline for choices
class ChoiceInline(admin.TabularInline):
    model = Choice

# Inline for questions
class QuestionInline(admin.TabularInline):
    model = Question

# Question admin
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]

# Lesson admin
class LessonAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]

# Register models
admin.site.register(Course)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Enrollment)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)