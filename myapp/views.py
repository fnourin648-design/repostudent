from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import VehicleSerializer, studentSerializer
from .models import Vehicle, student

class VehicleAPIView(APIView):
    def get(self, request):
        vehicles = Vehicle.objects.all()
        serializer = VehicleSerializer(vehicles, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = VehicleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VehicleDetailAPIView(APIView):
    def get(self, request, id):
        v = Vehicle.objects.get(id=id)
        serializer = VehicleSerializer(v)
        return Response(serializer.data)

    def put(self, request, id):
        v = Vehicle.objects.get(id=id)
        serializer = VehicleSerializer(v, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        v = Vehicle.objects.get(id=id)
        v.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class StudentAPIView(APIView):
    def get(self, request):
        students = student.objects.all()
        serializer = studentSerializer(students, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = studentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StudentDetailAPIView(APIView):
    def get(self, request, id):
        s = student.objects.get(id=id)
        serializer = studentSerializer(s)
        return Response(serializer.data)

    def put(self, request, id):
        s = student.objects.get(id=id)
        serializer = studentSerializer(s, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        s = student.objects.get(id=id)
        s.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
