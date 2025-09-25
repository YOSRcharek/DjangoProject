from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Hello(request,classe):
    # return HttpResponse('Bonjour <b><i> '+classe+' </i></b>')
    contexte={'c':classe}
    return render(request,'App/Hello.html',contexte)