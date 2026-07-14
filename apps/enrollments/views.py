from django.contrib import messages
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views import View

from apps.pages.catalog import PAGE_REGISTRY, get_page
from .forms import EnrollmentForm


class EnrollmentPageView(View):
    template_name = "enrollments/enroll.html"

    def get(self, request: HttpRequest, course: str) -> HttpResponse:
        course_data = get_page(course)
        course_name = course_data["title"] if course_data and course_data.get("kind") == "course" else course.replace("-", " ").title()
        initial_course = course if course_data and course_data.get("kind") == "course" else "all-courses"
        form = EnrollmentForm(initial={"course": initial_course, "mode": "offline", "semester": "1"})
        context = self._build_context(initial_course, course_name, course_data, form)
        return render(request, self.template_name, context)

    def _build_context(self, course: str, course_name: str, course_data: dict[str, object] | None, form: EnrollmentForm) -> dict[str, object]:
        fees = 15000
        discount = 10
        fees_after_discount = fees - (fees * discount / 100)
        return {
            "course_slug": course,
            "course_name": course_name,
            "course_title": course_name,
            "fees": fees,
            "discount": discount,
            "fees_after_discount": int(fees_after_discount),
            "form": form,
            "page": course_data,
        }


class EnrollmentSubmitView(View):
    def post(self, request: HttpRequest) -> HttpResponse:
        form = EnrollmentForm(request.POST)
        course = request.POST.get("course", "all-courses")
        course_data = get_page(course) or PAGE_REGISTRY.get("home")
        course_name = course_data["title"] if course_data and course_data.get("kind") == "course" else course.replace("-", " ").title()

        if not form.is_valid():
            course_slug = course if course_data and course_data.get("kind") == "course" else "all-courses"
            context = {
                "course_slug": course_slug,
                "course_name": course_name,
                "course_title": course_name,
                "fees": 15000,
                "discount": 10,
                "fees_after_discount": 13500,
                "form": form,
                "page": course_data,
            }
            return render(request, "enrollments/enroll.html", context, status=400)

        messages.success(request, "Registration submitted successfully! Our team will contact you soon.")
        redirect_course = course if course_data and course_data.get("kind") == "course" else "all-courses"
        return redirect(reverse("enroll", kwargs={"course": redirect_course}))
