from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse,JsonResponse
from .models import Employee
from .serializer import EmployeeSerializer
import json
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
def home(req):
    return JsonResponse({"status":"Successfully Completed"})


def get_employee_record(req,input_id):
    obj = get_object_or_404(Employee,id = input_id)
    res = EmployeeSerializer(obj)
    return JsonResponse(res.data)

def all_employee_record(req):
    obj = Employee.objects.all()
    res = EmployeeSerializer(obj,many=True)
    return JsonResponse(res.data,safe=False)


@csrf_exempt
def create_employee_record(req):
    if req.method == "POST":
        try:
            res = json.loads(req.body)
            obj = EmployeeSerializer(data = res)
            if obj.is_valid():
                obj.save()
                return JsonResponse({"status":"Successfully Created"})
            else:
                return JsonResponse(obj.errors, status=400)
        except Exception as e:
            print(e)
            return JsonResponse({"error":str(e)},status=400)
    return HttpResponse("Invalid Details")
         


@csrf_exempt
def update_employee_record(req,input_id):
    try:
        obj = get_object_or_404(Employee,id = input_id)
        json_record = json.loads(req.body)
        method=False
        if req.method == 'PATCH':
            method = True
        up_obj = EmployeeSerializer(obj,data = json_record,partial = method)
        if up_obj.is_valid():
            up_obj.save()
            return JsonResponse({"status":"employee details updated successfully"})
        else:
            return JsonResponse({"status":"Not updated"})
    except Exception as e:
        print(e)





