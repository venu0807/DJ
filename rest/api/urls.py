from chat_api.views import *
from django.urls import path

urlpatterns = [
    path('jsonf/', jsonFBV),
    path('jsonc/',jsonCBV.as_view()),
    path('retrive/<int:id>/',EmployeeCBV.as_view()), # or url(r'^r/(?P<id>\d+)/$ ,EmployeeCBV.as_view()
    path('serialize/<int:id>/',EmployeeCBV_Serialize.as_view()),
    path('list/',EmployeeListCBV_Serialize.as_view()),
















    path('index/', index),
    path('person/',person),
    path('login/',login),
    path('persons/',PersonAPI.as_view())
]