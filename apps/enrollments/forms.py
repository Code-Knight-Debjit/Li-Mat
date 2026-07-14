from django import forms

from apps.pages.catalog import PAGE_REGISTRY

COURSE_CHOICES = [
    (slug, data["title"]) for slug, data in PAGE_REGISTRY.items()
    if slug and data.get("kind") == "course"
]
COURSE_CHOICES.append(("all-courses", "All Courses / Not Sure Yet"))

EXPERIENCE_CHOICES = [
    ("fresher", "Fresher / Student"),
    ("0-1", "0–1 years"),
    ("1-3", "1–3 years"),
    ("3-5", "3–5 years"),
    ("5+", "5+ years"),
]

MODE_CHOICES = [
    ("offline", "Offline (Bengaluru Center)"),
    ("online", "Online (Live Classes)"),
    ("hybrid", "Hybrid"),
]

HEARD_CHOICES = [
    ("", "Select an option"),
    ("google", "Google Search"),
    ("instagram", "Instagram"),
    ("linkedin", "LinkedIn"),
    ("youtube", "YouTube"),
    ("friend", "Friend / Referral"),
    ("college", "College / Campus"),
    ("other", "Other"),
]

BRANCH_CHOICES = [
    ("", "Select branch"),
    ("cse", "Computer Science"),
    ("ece", "Electronics & Communication"),
    ("eee", "Electrical & Electronics"),
    ("it", "Information Technology"),
    ("mech", "Mechanical"),
    ("civil", "Civil"),
    ("other", "Other"),
]

SEMESTER_CHOICES = [(str(index), str(index)) for index in range(1, 9)]


class EnrollmentForm(forms.Form):
    name = forms.CharField(max_length=255, widget=forms.TextInput(attrs={"autocomplete": "name", "placeholder": "Priya Sharma"}))
    email = forms.EmailField(max_length=255, widget=forms.EmailInput(attrs={"autocomplete": "email", "placeholder": "priya@example.com"}))
    phone = forms.CharField(max_length=20, widget=forms.TextInput(attrs={"autocomplete": "tel", "placeholder": "+91 98765 43210"}))
    location = forms.CharField(max_length=255, widget=forms.TextInput(attrs={"autocomplete": "address-level2", "placeholder": "Bengaluru"}))
    qualification = forms.ChoiceField(
        choices=[
            ("10th", "10th / SSLC"),
            ("12th", "12th / PUC"),
            ("diploma", "Diploma"),
            ("ug", "Under Graduate (B.E / B.Tech / BCA / BSc)"),
            ("pg", "Post Graduate (M.Tech / MCA / MSc)"),
            ("working", "Working Professional"),
        ],
        required=False,
    )
    experience = forms.ChoiceField(choices=EXPERIENCE_CHOICES, required=False)
    course = forms.ChoiceField(choices=COURSE_CHOICES)
    mode = forms.ChoiceField(choices=MODE_CHOICES)
    how_heard = forms.ChoiceField(choices=HEARD_CHOICES, required=False)
    college_office = forms.CharField(max_length=255, widget=forms.TextInput(attrs={"placeholder": "College / Office / Company name"}))
    branch = forms.ChoiceField(choices=BRANCH_CHOICES)
    semester = forms.ChoiceField(choices=SEMESTER_CHOICES)
    message = forms.CharField(required=False, widget=forms.Textarea(attrs={"rows": 4, "placeholder": "Any specific questions, scheduling preferences, or things you'd like us to know…"}))
    terms = forms.BooleanField(required=True)

    def clean_phone(self):
        value = self.cleaned_data["phone"].strip()
        if len(value) < 8:
            raise forms.ValidationError("Enter a valid phone number.")
        return value

    def clean(self):
        cleaned_data = super().clean()
        semester = cleaned_data.get("semester")
        if semester and semester not in {str(index) for index in range(1, 9)}:
            raise forms.ValidationError("Semester must be between 1 and 8.")
        return cleaned_data
