from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import methods, BookCrud, ProductCrud, your_view, your_view_url_name, get_your_view, ProductView, ProductCreate


router = DefaultRouter()
router.register(r'pro', ProductView, basename='productview')
router.register(r'procreate', ProductCreate, basename='productcreate')





urlpatterns = [
    path('', include(router.urls)),
    path('method/', methods),
    path('book/', BookCrud),
    path('product/', ProductCrud),
    path('your_view', your_view, name="your_view"),
    path('get', get_your_view, name="get_your_view"),
    path('your_view_url_name', your_view_url_name, name="your_view_url_name"),
]