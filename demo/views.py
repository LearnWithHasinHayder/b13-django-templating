from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def say_hi(request):
    # return HttpResponse("Hello, Welcome to Django Templating!")
    person = "Saif"
    
    context = {
        "name":"Hasin",
        "email":"hasin@example.com"
    }
    return render(request, "hello.html", context) #context

def temperature(request):
    context = {
        "location":"Rajshahi",
        "temp":16
    }
    return render(request, "temperature.html", context) #context

def loop_demo(request):
    context = {
        "fruits": ["Banana", "Jackfruit", "Pineapple", "Mango", "Guava"],
        "countries":[
            { "name":"Bangladesh", "capital":"Dhaka" },
            { "name":"Nepal", "capital":"Kathmandu" },
            { "name":"Bhutan", "capital":"Thimpu" },
        ]
    }
    return render(request, "loop.html", context) #context

def home(request):
    context = {
        "name":"Tanzil",
        "year":5,
        "projects":25,
        "clients":30
        
    }
    return render(request, 'home.html', context)

def about(request):
    context = {
        "backend":['Python', 'Django', 'DRF', 'SQLite', 'MySQL', 'Postgres'],
        "frontend":["HTML", "CSS", "Tailwind", "JavaScript", "TypeScript", "React"]
    }
    return render(request, 'about.html', context)

def contact(request):
    return render(request, 'contact.html')

def projects(request):
    return render(request, 'projects.html')