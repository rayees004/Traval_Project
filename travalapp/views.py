from django.shortcuts import render
from django.http import HttpResponse
from .models import places,Latest_Place

def home(request):
    value = places.objects.all()
    latest = Latest_Place.objects.all()



    return render(request,'index.html',{'value':value,'latest':latest})




