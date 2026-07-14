from django.urls import path

from .views import HomeView, PageView, SearchView

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("search/", SearchView.as_view(), name="search"),
    path("<slug:slug>/", PageView.as_view(), name="page"),
]
