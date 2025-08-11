from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("studentapp.urls")),  # Include studentapp URLs
    path("api2/", include("app2.urls")),
]
