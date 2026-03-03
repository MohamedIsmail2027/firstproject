from django.shortcuts import render

# Create your views here.
def home(request):
    data={
        'name':'Ismail',
        'role':'Admin',
        'age':22,
        'gender':'Male',
        'list':[1,2,3,4,5]

    }
    return render(request,'home.html',data)

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

def services(request):
    return render(request,'services.html')