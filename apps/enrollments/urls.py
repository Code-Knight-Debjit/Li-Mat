from django.urls import path

from .views import EnrollmentPageView, EnrollmentSubmitView

urlpatterns = [
    path("enroll/", EnrollmentSubmitView.as_view(), name="enroll.submit"),
    path("enroll/<slug:course>/", EnrollmentPageView.as_view(), name="enroll"),
]
