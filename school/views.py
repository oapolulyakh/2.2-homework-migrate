from django.shortcuts import render

from .models import Student


def students_list(request):
    template = "school/students_list.html"

    # используйте этот параметр для упорядочивания результатов
    ordering = "group"

    students = Student.objects.prefetch_related("teachers").order_by(ordering, "name")
    context = {"object_list": students}

    return render(request, template, context)