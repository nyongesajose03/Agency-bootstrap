from django.urls import path
from assignapp import views

urlpatterns = [
    path('',views.home,name="home")    
    
    
]
