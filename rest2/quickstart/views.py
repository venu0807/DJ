from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import *
from .serializers import StudentSerializer


@api_view(['GET','POST','PUT','PATCH','DELETE'])
def index(request):
    if request.method == 'GET':
        obj = Student.objects.all()                         # quiery set
        serializer = StudentSerializer(obj , many=True)     #  to convert json
        return Response(serializer.data)
    
    elif request.method == 'POST': 
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        data = request.data
        obj = Student.objects.get(id = data['id'])
        serializer = StudentSerializer(obj , data=data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data)
    
    elif request.method == 'PATCH':
        data = request.data
        obj = Student.objects.get(id=data['id'])
        serializer = StudentSerializer(obj , data=data , partial=True)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data)
    
    else:
        data = request.data
        obj = Student.objects.get(id = data['id'])
        obj.delete()
        return Response({'Message':'Deleted Done'})






#.......................Mixins....................

from rest_framework.mixins import ListModelMixin,CreateModelMixin,RetrieveModelMixin,UpdateModelMixin,DestroyModelMixin
from rest_framework.generics import GenericAPIView

    
class StudentListCreateMixin(GenericAPIView,ListModelMixin,CreateModelMixin):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    def get(self,request):
        return self.list(request)
    
    def post(self,request):
        return self.create(request)
    

class StudentUpdateMixin(GenericAPIView,RetrieveModelMixin,UpdateModelMixin,DestroyModelMixin):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self,request,**kwargs):
        return self.retrieve(request,**kwargs)
      
    def put(self,request,**kwargs):
        return self.update(request,**kwargs)
    
    def delete(self,request,**kwargs):
        return self.destroy(request,**kwargs)
    



    #...............Concrete Generic Views...................

from rest_framework.generics import GenericAPIView,ListAPIView,CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView,ListCreateAPIView,RetrieveDestroyAPIView,RetrieveUpdateAPIView,RetrieveUpdateDestroyAPIView


class Student_L_C(ListAPIView,CreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class Student_R_U_D(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer



#......................Combination CGV .......................


class Student_LC(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class Student_RU(RetrieveUpdateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class Student_RD(RetrieveDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class Student_RUD(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


#...........................View Sets.................................
    
from rest_framework import viewsets
from rest_framework import status


class Student_Viewset(viewsets.ViewSet):
    def list(self,request):
        obj = Student.objects.all()
        serializer = StudentSerializer(obj , many=True)
        return Response(serializer.data)
    
    def retrive(self,request,pk=None):
        id=pk 
        if id is not None:
            obj = Student.objects.get(id=id)
            serializer = StudentSerializer(obj)
            return Response(serializer.data)
        
    def update(self,request,pk):
        id=pk
        obj = Student.objects.get(pk=id)
        serializer = StudentSerializer(obj , data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'Data Updated'})
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def destroy(self,request,pk):
        id=pk
        obj = Student.objects.get(pk=id)
        obj.delete()
        return Response({'msg':'Deleted'})
    
    def create(self,request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'Data Created'})
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)



#................... .....Model View Set..........................

class Student_MVS(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
