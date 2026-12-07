from django.shortcuts import render,redirect
from .models import Student,Task
from django.http import HttpResponse

# Create your views here.

def student_dashboard(request):
   title = 'student_dashboard'
   shob = Student.objects.all()

   if request.method == 'POST':
      name = request.POST['name']

      Student.objects.create(
         name=name
      )
      return redirect(title)
   context = {
      'title':title,
      'shob':shob,
      'form_btn':'add',
      'ki_color':'success',
      
   }
   return render(
      request,'student_dashboard.html',context
   )

def student_update(request,serial):
   title = 'student_update'
   shob = Student.objects.all()

   pawa_lagbe = Student.objects.get(
      id = serial
   )
   if request.method == 'POST':
      pawa_lagbe.name = request.POST['name']

      pawa_lagbe.save()
      return redirect('student_dashboard')
   context = {
      'title':title,
      'shob':shob,
      'form_btn':'update',
      'pawa_lagbe':pawa_lagbe,
      'ki_color':'warning',
   }
   return render(
      request,'student_dashboard.html',context
   )

def delete_student(request,serial):
   pawa_lagbe = Student.objects.get(
      id = serial
   )
   if request.method == 'POST':
      pawa_lagbe.delete()
      return redirect('student_dashboard')
   context = {
      'pawa_lagbe':pawa_lagbe
   }
   return render(
      request,'ds.html',context
   )