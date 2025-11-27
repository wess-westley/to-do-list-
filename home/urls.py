
from django.urls import path
from . import views

urlpatterns = [
    path("",views.home, name="home"),
    path("add/",views.addtask, name="addtask"),
    path("complete/<int:pk>/",views.completed,name='completed'),
    path("delete/<int:pk>/",views.delete,name="clear"),
    path("edit/<int:pk>/",views.edit,name="edit"),
    path("undo/<int:pk>/",views.undo,name="undo"),
]

