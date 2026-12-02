from django.urls import path
from .views import CourseListCreateView,CourseRetrieveUpdateDestroyView,StudentListCreateView,StudentRetrieveUpdateDestroyView

urlpatterns=[
    path('courses/',CourseListCreateView.as_view()),
    path('courses/<uuid:uuid>',CourseRetrieveUpdateDestroyView.as_view()),
    path('student/',StudentListCreateView.as_view()),
    path('student/<uuid:uuid>',StudentRetrieveUpdateDestroyView.as_view())

]