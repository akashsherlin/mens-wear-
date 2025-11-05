from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'main.html')

def go(request):
    return render(request, 'go.html')

def footwear(request):
    return render(request, 'footwear.html')

def professional(request):
    return render(request, 'Professional.html')

def casual(request):
    return render(request, 'casual.html')

def Accessories(request):
    return render(request, 'Accessories.html')

def register(request):
    return render(request, 'register.html')

def login(request):
    return render(request, 'login.html')

def buying1(request):
    return render(request, 'buying1.html')

def new(request):
    return render(request, 'new.html')

def newarrivals(request):
    return render(request, 'newarrivals.html')

def new_arrivals(request):
    return render(request, 'newarrivals.html')

def contact(request):
    return render(request, 'contact.html')

def shipping(request):
    return render(request, 'shipping.html')
def return_policy(request):
    return render(request, 'return.html')
def about(request):
    return render(request, 'about.html')

def collection(request):
    return render(request, 'collection.html')
def shop(request):
    return render(request, 'collection.html')







