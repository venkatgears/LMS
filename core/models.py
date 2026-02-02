from django.db import models

class Recording(models.Model):
    title = models.CharField(max_length=200)
    youtube_id = models.CharField(max_length=50)
    date = models.DateField()

    def __str__(self):
        return self.title


class StudyMaterial(models.Model):
    title = models.CharField(max_length=200)
    drive_file_id = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.title


from django.contrib.auth.models import User

class Test(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField()

    def __str__(self):
        return self.title


class Question(models.Model):
    test = models.ForeignKey(Test, on_delete=models.CASCADE)
    text = models.TextField()
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)
    correct_option = models.CharField(
        max_length=1,
        choices=[('A','A'),('B','B'),('C','C'),('D','D')]
    )

    def __str__(self):
        return self.text[:50]

class Answer(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.CharField(max_length=1)
    is_correct = models.BooleanField(default=False)


