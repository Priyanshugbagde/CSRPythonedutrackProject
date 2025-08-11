from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response

# 1. URL path param class
class StudentByPath(APIView):
    def get(self, request, roll):
        print("in get method")
        return Response({"message": f"The roll number of the student (from path) is {roll}"})


# 2. Query param class (?roll=12)
class StudentByQuery(APIView):
    def get(self, request):
        print("in get method")
        roll = request.query_params.get("roll")
        # roll = request.GET.get("roll")  # Alternative way to get query params
        return Response({"message": f"The roll number of the student (from query) is {roll}"})


# 3. JSON body POST
class StudentByJSON(APIView):
    def post(self, request):
        print("in post method")
        roll = request.data.get("roll")
        return Response({"message": f"The roll number of the student (from JSON body) is {roll}"})
