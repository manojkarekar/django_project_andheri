from django.urls import path
from .auth_views import register_view

urlpatterns = [
    path("register/",register_view,name="register"),
]
