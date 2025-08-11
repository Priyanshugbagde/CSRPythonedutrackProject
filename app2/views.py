from django.shortcuts import render

# Create your views here.

# app2/views.py

from rest_framework.decorators import api_view
from rest_framework.response import Response

# 1. Path param
@api_view(['GET'])
def student_by_path(request, roll):
    print("in get method (by path)")
    return Response({"message": f"The roll number of the student (from path) is {roll}"})


# 2. Query param (?roll=12)
@api_view(['GET'])
def student_by_query(request):
    print("in get method (by query)")
    roll = request.GET.get("roll")  # query param
    return Response({"message": f"The roll number of the student (from query) is {roll}"})


# 3. JSON Body (POST)
@api_view(['POST'])
def student_by_json(request):
    print("in post method (by json)")
    roll = request.data.get("roll")  # JSON from request body
    return Response({"message": f"The roll number of the student (from JSON body) is {roll}"})
