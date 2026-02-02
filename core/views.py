from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


from .models import Recording

@login_required
def recordings(request):
    data = Recording.objects.order_by('-date')
    return render(request, 'recordings.html', {'recordings': data})


from .models import StudyMaterial

@login_required
def materials(request):
    data = StudyMaterial.objects.all()
    return render(request, 'materials.html', {'materials': data})

from .models import Test, Question, Answer

@login_required
def tests(request):
    tests = Test.objects.order_by('-date')
    return render(request, 'tests.html', {'tests': tests})

@login_required
def take_test(request, test_id):
    questions = Question.objects.filter(test_id=test_id)

    # prevent reattempt
    if Answer.objects.filter(student=request.user, question__test_id=test_id).exists():
        return redirect('test_result', test_id=test_id)

    if request.method == 'POST':
        score = 0
        for q in questions:
            ans = request.POST.get(str(q.id))
            correct = ans == q.correct_option
            if correct:
                score += 1

            Answer.objects.create(
                student=request.user,
                question=q,
                selected_option=ans,
                is_correct=correct
            )
        return redirect('test_result', test_id=test_id)

    return render(request, 'take_test.html', {'questions': questions})


@login_required
def test_result(request, test_id):
    answers = Answer.objects.filter(
        student=request.user,
        question__test_id=test_id
    )
    total = answers.count()
    correct = answers.filter(is_correct=True).count()

    return render(request, 'result.html', {
        'total': total,
        'correct': correct
    })
