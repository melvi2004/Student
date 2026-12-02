from django.urls import path
from .views import EmployeeListCreateView, EmployeeRetrieveUpdateDestroyView
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

  

urlpatterns = [
    path('employees/',EmployeeListCreateView.as_view()), 
    path('employees/<int:pk>/',EmployeeRetrieveUpdateDestroyView.as_view()),
    path('get-token/',ObtainAuthToken.as_view()),
    path('login/',TokenObtainPairView.as_view()), 
    path('refresh/',TokenRefreshView.as_view(),),
]
