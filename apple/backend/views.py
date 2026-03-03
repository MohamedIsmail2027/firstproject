from django.shortcuts import redirect, render
from backend.models import *
# Create your views here.
# def display(request):
#     return render(request,'index.html')

# def show(request):
#     data={
#         'name':'ismail',
#         'email':'ismail@gmail.com',
#         'phone':[1,2,3,4,5,5,6,6,7,4],
#         'role':'admin'
#     }
#     return render(request,'index.html',data)
def show(request):
    data_value= Car.objects.all()
    return render(request,"base.html",{'data_key': data_value})


def add(request):
    if request.method =="POST":
        view_name=request.POST.get("input_car")
        view_model=request.POST.get("input_model")
        view_price=request.POST.get("input_price")

        Car.objects.create(car_name=view_name,car_model=view_model,car_price=view_price)
        return redirect('show')
    return render(request,"index.html")

def delete_fun(request,id):
    data=Car.objects.get(id=id)
    data.delete()
    return redirect('insert')

def employee_display(request):
    data=Employee.objects.all()
    return render(request,'employee_display.html',{'data_key': data})

def employee_details(request):
    if request.method =="POST":
        view_employee_name=request.POST.get("employee_name")
        view_employee_age=request.POST.get("employee_age")
        view_employee_designation=request.POST.get("employee_designation")
        view_employee_salary=request.POST.get("employee_salary")

        Employee.objects.create(employee_name=view_employee_name,employee_age=view_employee_age,employee_designation=view_employee_designation,employee_salary=view_employee_salary)
        return redirect('employee_url_name')
    return render(request,"employee_index.html")

def update_fun(request,id):

   data=Car.objects.get(id=id)
   name=request.POST.get("input_car")
   model=request.POST.get("input_model")
   price=request.POST.get("input_price")

   if request.method=="POST":
       data.car_name=name
       data.car_model=model
       data.car_price=price
       data.save()
       return redirect("show")
   return render(request,"update.html",{"data_key":data})


        