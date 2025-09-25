from django.shortcuts import render,HttpResponse
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
# Create your views here.
def Hello(request):
    return HttpResponse("Bonjour")
class CustomLoginView(LoginView):
    def get_success_url(self):
        return reverse_lazy('hello')