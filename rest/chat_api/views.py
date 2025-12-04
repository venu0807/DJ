from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Person
from .serializers import PersonSerializer,LoginSerializer
from rest_framework.views import APIView


@api_view(['GET','POST'])
def index(request):
   
    if request.method == 'GET':
        json_response = {
            'name' :'Scaler',
            'courses' : ['C','Python'],
            'method' : 'GET'
        }
    else:
        data = request.data
        print(data)
        json_response = {
            'name' :'Scaler',
            'courses' : ['C','Python'],
            'method' : 'POST'
        }

    return Response(json_response)

@api_view(['POST'])
def login(request):
    data = request.data
    serializer = LoginSerializer(data = data)

    if serializer.is_valid():
        data = serializer.validated_data
        print(data)
        return Response({'Message':'Success'})

    return Response(serializer.errors)


class PersonAPI(APIView):                                                          #..............................class based view......................

    def get(self, request):
        return Response({'message':'This is get request'})
    
    def post(self, request):
        return Response({'message':'This is post request'})
    
    def put(self, request):
        return Response({'message':'This is put request'})
    
    def patch(self, request):
        return Response({'message':'This is patch request'})
    
    def delete(self, request):
        return Response({'message':'This is delete request'})



@api_view(['GET','POSt','PUT','PATCH','DELETE'])
def person(request):
    if request.method == 'GET':
        objs = Person.objects.all()
        serializer = PersonSerializer(objs , many = True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        data = request.data
        serializer = PersonSerializer(data = data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    elif request.method == 'PUT':
        data = request.data
        obj = Person.objects.get(id = data['id'])
        serializer = PersonSerializer(obj,data = data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    elif request.method == 'PATCH':
        data = request.data
        obj = Person.objects.get(id = data['id'])
        serializer = PersonSerializer(obj,data = data , partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    else:
        data = request.data
        obj = Person.objects.get(id = data['id'])
        obj.delete()
        return Response({'Message':'Deleted Done'})










# ............................Without Rest Framework........................


# one Way...





import json
from django.http import HttpResponse,JsonResponse

def jsonFBV(request):
    emp = {
        'name':'Venu',
        'age' : 25 ,
        'city' : 'mrkp'
    }
    json_data = json.dumps(emp) 
    #return JsonResponse(emp)   .........same output in only few framworks ...
    return HttpResponse(json_data,content_type='application/json')


from django.views.generic import View # 1 & 2 returns 
from .mixins import * # 3 return
from django.shortcuts import render

class jsonCBV(HttpResponseMixin,View):
    def get(self,request,*args,**kwargs):
        json_data = json.dumps({'type':'get'})
        #return JsonResponse(json_data)
        # return HttpResponse(json_data,content_type ='application/json')
        return self.render_to_http_renponse(json_data)
    
    def post(self,request,*args,**kwargs):
        json_data = json.dumps({'type':'post'})
        #return JsonResponse(json_data)
        # return HttpResponse(json_data,content_type ='application/json')
        return self.render_to_http_renponse(json_data)
    
    def put(self,request,*args,**kwargs):
        json_data = json.dumps({'type':'put'})
        #return JsonResponse(json_data)
        # return HttpResponse(json_data,content_type ='application/json')
        return self.render_to_http_renponse(json_data)
    
    def delete(self,request,*args,**kwargs):
        json_data = json.dumps({'type':'delete'})
        #return JsonResponse(json_data)
        # return HttpResponse(json_data,content_type ='application/json')
        return self.render_to_http_renponse(json_data)
    

    #.......Retrive............


from.models import Employee

class EmployeeCBV(View):
    def get(self,request,id,*args,**kwargs):
        emp = Employee.objects.get(id=id) 
        emp_data = {
            'name' : emp.name,
            'age': emp.age,
            'city': emp.city,
        }
        json_data = json.dumps(emp_data)
        return HttpResponse (json_data,content_type='application/json')



# .........................Second Way............................


#....Serializers.............
    
 
# from django.core.serializers import serialize


class EmployeeCBV_Serialize(SerializeMixin,View):
    def get(self,request,id,*args,**kwargs):

        try:
            emp = Employee.objects.get(id=id) 
        except Employee.DoesNotExist:
            json_data = json.dumps({'msg':'Not Available'})

        else:
            json_data = self.serialize([emp,])   # mixin


        '''

        #json_data = serialize('json',[emp,],fields = ('name','age','city'))
        json_data = serialize('json',emp)


        pdict = json.loads(json_data)                 # remove the   model and id in the output.........
        for i in pdict:
            emp_data = i['fields']
        json_data = json.dumps(emp_data)

        '''



        return HttpResponse (json_data,content_type='application/json')
    

    

class EmployeeListCBV_Serialize(SerializeMixin,View):
    def get(self,request,*args,**kwargs):
        emp = Employee.objects.all() 
        json_data =self.serialize(emp)   # mixin


        '''

        #json_data = serialize('json',[emp,],fields = ('name','age','city'))
        json_data = serialize('json',emp)


        pdict = json.loads(json_data)                      # remove the   model and id in the output.........
        final_list = []
        for i in pdict:
            emp_data = i['fields']
            final_list.append(emp_data)
        json_data = json.dumps(final_list)

        '''



        return HttpResponse (json_data,content_type='application/json')
    





















#          Third Way Rest Framework.................



































































