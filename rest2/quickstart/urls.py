from django.urls import path,include
from .views import *
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('viewsets',Student_Viewset,basename='viewset')
router.register('mvs',Student_MVS,basename='modelviewset')


urlpatterns = [
    path('',index),

    #............MIXINS.................
    path('mixin/',StudentListCreateMixin.as_view()),
    path('mixin/<int:pk>/',StudentUpdateMixin.as_view()),

    #......CGV.................
    path('cgv/',Student_L_C.as_view()),
    path('cgv/<int:pk>/',Student_R_U_D.as_view()),

    #..........Combined CGV..................
    path('lc/',Student_LC.as_view()),
    path('ru/<int:pk>/',Student_RU.as_view()),
    path('rd/<int:pk>/',Student_RD.as_view()),
    path('rud/<int:pk>/',Student_RUD.as_view()),

    #...............View Sets........................MVS.............
    path('',include(router.urls)),
     
    #...........Session Authentication............
    path('auth/',include('rest_framework.urls',namespace='rest_framework'))
]