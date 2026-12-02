from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser

class Profile(AbstractUser):
    username=models.CharField(max_length=25,unique=True)
    role=models.CharField(max_length=10) #student or admin

# class CourseChoices(models.TextChoices):
#     Python='python','python'
#     Java='java','java'


# class Profile(AbstractUser):

#     name=models.CharField(max_length=25)
#     roll_number=models.CharField(max_length=10)
#     course=models.CharField(max_length=25,choices=CourseChoices.choices)
#     age=models.IntegerField()
#     place=models.CharField(max_length=25)

    class Meta:
        verbose_name='Profile'
        verbose_name_plural='Profiles'
    def __str__(self):

        return f'{self.username}-{self.role}'

