from django.urls import path
from .classbaseview import Home

from  .views import add_students , update_student , delete_student

urlpatterns = [
 path("",Home.as_view(),name="home"),
 path("add_student/",add_students,name="add_student"),
 path("update_student/<int:pk>/",update_student,name="update_student"),
 path("delete_student/<int:pk>/",delete_student,name="delete_student")



]
