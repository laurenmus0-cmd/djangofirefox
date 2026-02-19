from django.shortcuts import render,redirect
from .models import Contact

# Create your views here.
def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')
def contact(request):
    if request.method == 'POST':
        fullname=request.POST.get('fullname')
        email=request.POST.get('email')
        phonenumber=request.POST.get('phonenumber')
        message=request.POST.get('message')
        #save to db
        Contact.objects.create(fullname=fullname,email=email,phonenumber=phonenumber,message=message)
        return redirect('index')
    return render(request,'contact.html')
def services(request):
    return render(request,'services.html')

