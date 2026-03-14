from django.urls import path
from . import views

urlpatterns =[
    path("",views.home),
    path("get_employee_record/<int:input_id>/",views.get_employee_record),
    path("all_records",views.all_employee_record),
    path("update/<int:input_id>/",views.update_employee_record),
    path('create_employee/',views.create_employee_record),
]