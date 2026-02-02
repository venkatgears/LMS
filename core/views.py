from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from .models import (
    Enrollment, Course, Subject, Unit,
    Recording, StudyMaterial,
    Test, Question, Answer
)

# -------------------------
# DASHBOARD
# -------------------------
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


# -------------------------
# COURSES (ENROLLMENT ENTRY)
# -------------------------
@login_required
def my_courses(request):
    enrollments = Enrollment.objects.filter(student=request.user)
    courses = [e.course for e in enrollments]
    return render(request, 'courses.html', {'courses': courses})


# -------------------------
# SUBJECTS UNDER COURSE
# -------------------------
@login_required
def subjects(request, course_id):
    if not Enrollment.objects.filter(
        student=request.user,
        course_id=course_id
    ).exists():
        return HttpResponseForbidden("You are not enrolled in this course")

    subjects = Subject.objects.filter(course_id=course_id)
    return render(request, 'subjects.html', {'subjects': subjects})


# -------------------------
# UNITS UNDER SUBJECT
# -------------------------
@login_required
def units(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)

    if not Enrollment.objects.filter(
        student=request.user,
        course=subject.course
    ).exists():
        return HttpResponseForbidden("Access denied")

    units = Unit.objects.filter(subject=subject)
    return render(request, 'units.html', {'units': units})


# -------------------------
# UNIT DASHBOARD
# -------------------------
@login_required
def unit_detail(request, unit_id):
    unit = get_object_or_404(Unit, id=unit_id)
    print("unit:", unit)
    print("unit_id:", unit_id)

    if not Enrollment.objects.filter(
        student=request.user,
        course=unit.subject.course
    ).exists():
        print("Access denied")
        return HttpResponseForbidden("Access denied")

    return render(request, 'unit_detail.html', {'unit': unit})


# -------------------------
# UNIT RECORDINGS
# -------------------------
@login_required
def unit_recordings(request, unit_id):
    unit = get_object_or_404(Unit, id=unit_id)

    if not Enrollment.objects.filter(
        student=request.user,
        course=unit.subject.course
    ).exists():
        return HttpResponseForbidden()

    recordings = Recording.objects.filter(unit=unit).order_by('-date')
    return render(request, 'recordings.html', {'recordings': recordings})


# -------------------------
# UNIT MATERIALS
# -------------------------
@login_required
def unit_materials(request, unit_id):
    unit = get_object_or_404(Unit, id=unit_id)

    if not Enrollment.objects.filter(
        student=request.user,
        course=unit.subject.course
    ).exists():
        return HttpResponseForbidden()

    materials = StudyMaterial.objects.filter(unit=unit)
    return render(request, 'materials.html', {'materials': materials})


# -------------------------
# UNIT TEST LIST
# -------------------------
@login_required
def unit_tests(request, unit_id):
    unit = get_object_or_404(Unit, id=unit_id)

    if not Enrollment.objects.filter(
        student=request.user,
        course=unit.subject.course
    ).exists():
        return HttpResponseForbidden()

    tests = Test.objects.filter(unit=unit).order_by('-date')
    return render(request, 'tests.html', {'tests': tests})


# -------------------------
# TAKE TEST
# -------------------------
@login_required
def take_test(request, test_id):
    test = get_object_or_404(Test, id=test_id)
    unit = test.unit

    if not Enrollment.objects.filter(
        student=request.user,
        course=unit.subject.course
    ).exists():
        return HttpResponseForbidden()

    questions = Question.objects.filter(test=test)

    # prevent reattempt
    if Answer.objects.filter(
        student=request.user,
        question__test=test
    ).exists():
        return redirect('test_result', test_id=test.id)

    if request.method == 'POST':
        for q in questions:
            ans = request.POST.get(str(q.id))
            Answer.objects.create(
                student=request.user,
                question=q,
                selected_option=ans,
                is_correct=(ans == q.correct_option)
            )
        return redirect('test_result', test_id=test.id)

    return render(request, 'take_test.html', {'questions': questions})


# -------------------------
# TEST RESULT
# -------------------------
@login_required
def test_result(request, test_id):
    test = get_object_or_404(Test, id=test_id)

    if not Enrollment.objects.filter(
        student=request.user,
        course=test.unit.subject.course
    ).exists():
        return HttpResponseForbidden()

    answers = Answer.objects.filter(
        student=request.user,
        question__test=test
    )

    total = answers.count()
    correct = answers.filter(is_correct=True).count()

    return render(request, 'result.html', {
        'total': total,
        'correct': correct
    })
