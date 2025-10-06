from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    return render(request, "app/index.html")

def detail(request, topic_id):
    return HttpResponse("You're looking at topic %s" % topic_id)

def update(request, topic_id):
    return HttpResponse("You're updating %s" % topic_id)