from django.urls import path
from .views import index, user_details, Product_html, status_code, google, tempres, serve_file, product_get

urlpatterns = [
    path('index/',index),
    path('user/', user_details),
    path('product/', Product_html, name='product'),
    path('status/', status_code),
    path('redirect/', google),
    path('tempres/', tempres),
    path('file/', serve_file),
    path('pro_get/', product_get),

]