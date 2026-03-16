from django.contrib import admin

from .models import Student, Teacher


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "group", "teachers_list")
    list_filter = ("group", "teachers")
    search_fields = ("name", "group", "teachers__name")
    filter_horizontal = ("teachers",)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.prefetch_related("teachers")

    @admin.display(description="Преподаватели")
    def teachers_list(self, obj):
        return ", ".join(f"{t.name} ({t.subject})" for t in obj.teachers.all()) or "—"


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "subject")
    search_fields = ("name", "subject")