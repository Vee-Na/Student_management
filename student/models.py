from django.db import models
from authentication.models import Profile
import uuid

class Course(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4,editable=False,unique=True)
    course_name=models.CharField(max_length=25)

    class Meta:
        verbose_name='Course'
        verbose_name_plural='Courses'

        def __str__(self):
            return self.course_name
    

class Student(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4,editable=False,unique=True)
    name=models.CharField(max_length=25)
    roll_number=models.IntegerField()
    course=models.ForeignKey(Course,on_delete=models.PROTECT,related_name='studentcourse')
    age=models.IntegerField()
    place=models.CharField(max_length=25)

    class Meta:
        verbose_name='Student'
        verbose_name_plural='Students'

    def __str__(self):
        return f'{self.name}-{self.course}'

