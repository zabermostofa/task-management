from django.urls import path
from .views import *

urlpatterns = [
   path('',student_dashboard,name='student_dashboard'),
   path('student_update/<int:serial>/',student_update,name='student_update'),
   path('delete_student/<int:serial>/',delete_student,name='delete_student'),
   
]
