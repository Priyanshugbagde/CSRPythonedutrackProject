from django.urls import path
# from .views import StudentInfoView
from django.urls import path
from .views import *

urlpatterns = [

    path("1/<int:roll>/", StudentByPath.as_view(), name="1"),
    path("2/", StudentByQuery.as_view(), name="2"),
    path("3/", StudentByJSON.as_view(), name="3"),
]
