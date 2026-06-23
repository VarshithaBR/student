from django.urls import path
from . import views

urlpatterns = [

    path(
        'employee-form/',
        views.employee_form
    ),

    path(
        'employees/',
        views.employee_list
    ),

    path(
        'add-employee/',
        views.add_employee
    ),
]