from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse, FileResponse
from django.contrib.auth.models import User
from .models import Product
from django.template.response import TemplateResponse
import datetime

from rest_framework.response import Response
from rest_framework.decorators import api_view




def index(request):
    return HttpResponse ('<h1>Hi</h1>')


def user_details(request):
    user_data = User.objects.all().values()
    print(user_data)
    for user in user_data:
        return JsonResponse(user)
    print(user)
        
    # return HttpResponse(f"user data is : {user_data[0]}")
    

def Product_html(request):
    data = Product.objects.all().values()
    # return HttpResponse(data)
    return render(request, template_name='product.html', context={"products":data})


def status_code(request):
    response = HttpResponse('this message comes up with status code')
    response.status_code=401
    return response


def google(request):
    return redirect("https://www.google.com/")


def tempres(request):
    return TemplateResponse(request, template="tempres.html", context={"time":datetime.datetime.now()})



def serve_file(request):
    path = r"C:\Users\pvgre\Downloads\they-call-him-og-.webp"

    response = FileResponse(open(path, 'rb'))

    # response['Content-Type'] = 'application/webp'
    # response['Content-Disposition'] = 'attachment; filename="C:\Users\pvgre\Downloads\.jpeg" '

    return response



@api_view(['GET'])
def product_get(request):
    pro_data = Product.objects.all().values()
    return Response({'data': pro_data})