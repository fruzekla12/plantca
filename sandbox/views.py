from django.shortcuts import render
from .models import Room

# Create your views here.


def home(request):
    rooms = Room.objects.all()
    return render(request, "home.html")


def room(request, pk):
    room = Room.objects.get(id=pk)
    return render(request, "room.html")
