from django.shortcuts import render, get_object_or_404
from .models import Enrollment, Submission, Choice


def submit(request, course_id):
    if request.method == 'POST':
        selected_choices = request.POST.getlist('choices')

        enrollment = Enrollment.objects.first()

        submission = Submission.objects.create(enrollment=enrollment)

        for choice_id in selected_choices:
            choice = Choice.objects.get(id=choice_id)
            submission.choices.add(choice)

        return show_exam_result(request, submission.id)


def show_exam_result(request, submission_id):
    submission = get_object_or_404(Submission, pk=submission_id)

    total = submission.choices.count()
    correct = submission.choices.filter(is_correct=True).count()

    score = int((correct / total) * 100) if total > 0 else 0

    return render(request, 'onlinecourse/result.html', {
        'score': score,
        'correct': correct,
        'total': total,
        'submission': submission
    })