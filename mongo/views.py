from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Students


def index(request):
    students = Students.objects.all()
    return render(request, 'home.html', {'students': students})


def add_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")

        if not name or not age:
            messages.error(request, "All fields are required!")
            return redirect("add_student")

        student = Students(
            name=name,
            age=int(age)
        )
        student.save()

        messages.success(request, "Student added successfully!")
        return redirect("index")

    return render(request, "add_student.html")
