from django.contrib import admin
from .models import Recording

# Register your models here.
admin.site.register(Recording)

from .models import StudyMaterial

admin.site.register(StudyMaterial)

from .models import Test, Question, Answer

admin.site.register(Test)
admin.site.register(Question)
admin.site.register(Answer)

