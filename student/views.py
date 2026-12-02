from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from .models import Course, Student
from .serializers import CourseSerializer, StudentSerializer
import uuid


class CourseListCreateView(ListCreateAPIView):

    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class CourseRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    lookup_field='uuid'
    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class StudentListCreateView(ListCreateAPIView):

    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    lookup_field='uuid'
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
