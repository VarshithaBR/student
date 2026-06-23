from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Employee
from .serializers import EmployeeSerializer


def employee_form(request):

    return render(
        request,
        'employee_add.html'
    )


@api_view(['GET'])
def employee_list(request):

    employees = Employee.objects.all()

    serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)


@api_view(['POST'])
def add_employee(request):

    serializer = EmployeeSerializer(
        data=request.data
    )

    if serializer.is_valid():

        serializer.save()

        return Response(
            {
                "message":
                "Employee Added Successfully"
            }
        )

    return Response(
        serializer.errors
    )