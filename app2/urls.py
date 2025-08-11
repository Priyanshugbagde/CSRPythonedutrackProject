from django.urls import path
from .views import *

urlpatterns = [
    path("1/<int:roll>/", student_by_path, name="by-path"),
    path("2/", student_by_query, name="by-query"),
    path("3/", student_by_json, name="by-json"),
]
