from django.shortcuts import render, redirect
from .forms import YourForm, YourModelForm
from .models import Book, Product, Order, Object, Employee



def get_your_view(request):
    emp = Employee.objects.all()
    return render(request, template_name='normalform.html', context={'data' : emp})

def your_view(request):
    form = YourForm()

    return render(request, template_name='your_form.html' , context={'form' : form})


def your_view_url_name(request):
    if request.method == 'POST':
        form = YourModelForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data['name']
            age = form.cleaned_data['age']
            email = form.cleaned_data['email']

            print(name, age)

            form.save()
    return get_your_view(request)





from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Book, Product

import json




@csrf_exempt
def methods(request):
    if request.method == 'GET':
        return HttpResponse('get method')
    elif request.method == 'POST':
        return HttpResponse('post method')
    elif request.method == 'PUT':
        return HttpResponse('put method')
    elif request.method == 'DELETE':
        return HttpResponse('delete method')
    

#................................................ Book

@csrf_exempt
def BookCrud(request):
    if request.method == 'GET':
        book_data = Book.objects.all().values()
        details = []
        for book in book_data:
            details.append(book)
        return JsonResponse({'result':details})
        
    elif request.method == 'POST':
        data = json.loads(request.body)
        Book.objects.create(
            name = data.get('name'),
            price = data.get('price')
        )
        return HttpResponse('success')
    
    elif request.method == 'PUT':
        data = json.loads(request.body)
        book_instance = Book.objects.get(id=data['id'])
        book_instance.name = data.get('name', book_instance.name)
        book_instance.price = data.get('price', book_instance.price)
        book_instance.save()
        return HttpResponse('update successfully')
    
    elif request.method == 'DELETE':
        data = json.loads(request.body)
        book_instance = Book.objects.get(id=data['id'])
        book_instance.delete()
        return HttpResponse('Deleted')



#................................................ Product
    
from django.shortcuts import get_list_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET','POST','PUT','DELETE'])
def ProductCrud(request):
    if request.method == 'GET':
        data = Product.objects.all().values()
        return Response({'product':data})
    
    elif request.method == 'POST':
        data = request.data
        print(data)
        name = request.data.get('name')
        desc = data.get('desc')
        price = data.get('price')
        offer = data.get('offer', False)
        rating = data.get('rating', 5)
        email = data.get('email')
        image = data.get('image')


        if name and price and email:
            product = Product.objects.create(
                name=name,
                desc=desc,
                price=price,
                offer=offer,
                rating=rating,
                email=email,
                image=image
            )
            return Response({'id': product.id, 'name': product.name, 'price': product.price}, status=201)
        
        return Response({'error': 'Invalid data provided'}, status=400)
    

    elif request.method == 'PUT':
        data = request.data
        pro_instance = Product.objects.get(id=data['id'])
        pro_instance.name = data.get('name',pro_instance.name)
        pro_instance.desc = data.get('desc',pro_instance.desc)
        pro_instance.price = data.get('price',pro_instance.price)
        pro_instance.offer = data.get('offer',pro_instance.offer)
        pro_instance.rating = data.get('rating',pro_instance.rating)
        pro_instance.email = data.get('email',pro_instance.email)
        pro_instance.image = data.get('image',pro_instance.image)
        
        pro_instance.save()
        return Response({'status':'update successfully'})
    

    elif request.method == 'DELETE':
        data = request.data
        pro_instance = Product.objects.get(id=data['id'])
        pro_instance.delete()
        return Response({'status':'deleted successfully'})
    

    


from.serializers import ProductSerializer, ProductCreateSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action


class ProductCreate(ModelViewSet):
    serializer_class = ProductCreateSerializer
    queryset = Product.objects.all()




class ProductView(ModelViewSet):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()

    @action(detail = True, methods=['get'],url_path='top-rated',)

    @csrf_exempt
    def top_rated(self,request, *args, **kwargs):
        print(self.get_object())
        top_rated = Product.objects.filter(rating__gte=4).values()
        return Response({'top_rated':top_rated})
    




# from rest_framework.decorators import api_view, authentication_classes, permission_classes
# from rest_framework import status
# from rest_framework.authtoken.models import Token
# from rest_framework.authentication import TokenAuthentication
# from rest_framework.permissions import IsAuthenticated
# from rest_framework.views import APIView
# from django.views.decorators.csrf import csrf_exempt
# from django.contrib.auth import authenticate, login, logout


# @api_view(['GET', 'POST'])
# def user_create(request):
#     if request.method == 'POST':
#         serializer = UserSerializer(data=request.data)
#         if serializer.is_valid():
#             user = serializer.save()
#             return Response({'email': user.email}, status=status.HTTP_201_CREATED)
#         else:
#             return Response({'message':'Invalid data'}, status=status.HTTP_400_BAD_REQUEST)
        
# @csrf_exempt
# @api_view(['GET','POST'])
# def login_view(request):
#     if request.method == 'POST':
#         data= request.data
#         user = authenticate(request, email =data['email'], password=data['password'])
#         user_data = {}
#         if user is not None:
#             login(request, user)
#             user=CustomUser.objects.get(email=data['email'])
#             user_data = Token.objects.filter(user=user).values()
#             return Response(user_data)
        
#         else:
#             user_data['message'] = 'login failed'
#             return Response(user_data, status=status.HTTP_401_UNAUTHORIZED)
        


# @api_view(['GET'])
# @authentication_classes([TokenAuthentication])
# @permission_classes([IsAuthenticated])
# def authenticated_message(request):
#     return Response({'message':'this is the authenticated msg from tokenauthentication'})

# class ProtectrdView(APIView):
#     authentication_classes = [TokenAuthentication]
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         return Response({'message':'Ypu are Authenticated'})