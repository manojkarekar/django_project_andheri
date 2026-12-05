from django.shortcuts import render , redirect
from .models import Student

# Create your views here.


def add_students(request):

    if request.method == 'POST':
        # print("POST DATA:", request.POST.get("name"))
        name = request.POST.get("name")
        age = request.POST.get("age")
        address = request.POST.get("address")

        stu = Student(name=name,age=age,address=address)
        stu.save()
        return redirect('home')
    return render(request,"student.html")


def update_student(request,pk):
    get_student = Student.objects.get(pk=pk)

    if request.method == 'POST':
        get_student.name = request.POST.get('name')
        get_student.age = request.POST.get('age')
        get_student.address = request.POST.get('address')

        get_student.save()

        return redirect("home")

    return render(request,"student.html",{"stu":get_student})

def delete_student(request,pk):
    get_student = Student.objects.get(pk=pk)
    
    if request.method == 'POST':
        get_student.delete()
        
        return redirect('home')

    return render(request,"student_confirmation.html")

