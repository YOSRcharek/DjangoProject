from django.urls import path
from django.contrib.auth.views import LoginView,LogoutView
from .views import CustomLoginView
from . import views
urlpatterns = [
    path('Hello/',views.Hello,name='hello'),
    # path('loginn',LoginView.as_view(template_name='login.html')),
    # path('login',CustomLoginView.as_view(template_name='login.html')),
    path('login',CustomLoginView.as_view()),
    path('logout',LogoutView.as_view())
]