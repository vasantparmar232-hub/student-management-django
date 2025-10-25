
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from .serializers import StudentSerializer
from . forms import StudentForm
from . models import Student


def home(request):
    return render (request,'home.html')

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

@login_required(login_url="login_user")
def student_List(request):
    data=Student.objects.all()
    return render(request,"student_List.html",{"students":data})

#Add Student
def add_student(request):
    if request.method=="POST":
        form=StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("students")
    else:
        form=StudentForm()
    return render(request,"add_student.html",{"form":form})

#Edit-------
def edit_student(request,id):
    student=Student.objects.get(id=id)
    if request.method=="POST":
        form=StudentForm(request.POST,instance=student)
        if form.is_valid():
            form.save()
            return redirect("students")
    else:
        form=StudentForm(instance=student)
    return render(request,"edit_student.html",{"form":form})

def delete_student(request,id):
    student=Student.objects.get(id=id)
    student.delete()
    return redirect("students")

def register_user(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get("email")
        password=request.POST.get("password")
        User.objects.create_user(username=username,email=email,password=password)
        return redirect("login_user")
    return render(request,"register.html")

def login_user(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        user=authenticate(request,username=username,password=password)

        if user is not None:
            login(request,user)
            return redirect("students")
        else:
            return render(request,"login.html",{"error":"invalid Credentials"})
    return render(request,"login.html")

def logout_user(request):
    logout(request)
    return redirect("login_user")

@api_view(['GET',"POST","PUT","DELETE"])
@permission_classes(IsAuthenticated)
def student_api(request,id=None):

    if request.method=="GET":
        if id:
            student=Student.objects.get(id=id)
            serializer=StudentSerializer(student)
            return Response(serializer.data)
        students=Student.objects.all()
        serializer=StudentSerializer(students,many= True)
        return Response(serializer.data)
    
    if request.method=="POST":
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg":"Student added sucessfully"})
        return Response(serializer.errors)
    
    if request.method=="PUT":
        student=Student.objects.get(id=id)
        serializer=StudentSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg":"Student updated Successfully"})
        return Response(serializer.errors)
    
    if request.method=="DELETE":
        student=Student.objects.get(id=id)
        student.delete()
        return Response({"msg":"Student deleted Successfully"})
    


    




    







