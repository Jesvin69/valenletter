from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def goofy(request):
    return render(request, 'goofy.html')

def formal(request):
    return render(request, 'formal.html')

def message(request):
    return render(request, 'message.html')
