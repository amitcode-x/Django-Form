from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.


def Getmethod(request):
    
    return render(request, 'Getmethod.html')


def Postmethod(request):
    
    if request.method == "POST":
        name = request.POST.get('name')
        password = request.POST.get('passw')
        return HttpResponse(f"Name: {name}, Password: {password}")
    
    return render(request, 'Postmethod.html')