from django.contrib import admin
from .models import (
    Course, Subject, Unit, Enrollment,
    Recording, StudyMaterial, Test , Question , Answer 
)

admin.site.register(Course)
admin.site.register(Subject)
admin.site.register(Unit)
admin.site.register(Enrollment)
admin.site.register(Recording)
admin.site.register(StudyMaterial)
admin.site.register(Test)
admin.site.register(Question)
admin.site.register(Answer)


