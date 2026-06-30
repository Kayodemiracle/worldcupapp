from django.urls import path 
from fifaapp import views


urlpatterns = [
    path("home", views.home ),
    path("about", views.about ),
    path("google", views.gotoGoogle),
    path("users", views.my_users)
]