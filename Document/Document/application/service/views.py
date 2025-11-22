from urllib import response
from django.shortcuts import render ,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from . forms import routers,UserRegisterForm,L3VPN_Form,Client_Form,EIGRP_Form,RIP_Form,OSPF_Form,BGP_Form,IP_Form,Configuration_Results_Form
from django.contrib.auth.decorators import login_required

routers_core =[('P1', 'P1'), ('P2', 'P2'), ('P3', 'P3'), ('P4', 'P4')]



def home(request):
    return render(request,'service/home.html',{})

def register(request):
    if request.method =='POST':
            form=UserRegisterForm(request.POST)
            if form.is_valid():
                form.save()
                username =form.cleaned_data.get('username')
                messages.success(request,f'{username} account was created successfully')
                return redirect('home')
    else:
        form=UserRegisterForm()

    return render(request,'service/register.html',{'form':form})
    
@login_required()
def profile(request):
    return render(request, 'service/profile.html')

def createL3VPN(request):
    if request.POST:
        form=L3VPN_Form(request.POST)
        if form.is_valid:
            form.save()
        return redirect(addClient)
    return render(request,'service/createL3VPN.html',{'form':L3VPN_Form})

def addClient(request):
    if request.POST:
        form=L3VPN_Form(request.POST)
        if form.is_valid:
            form.save()
        return redirect(home)
    return render(request,'service/addClient.html',{'form':Client_Form})
def EIGRP(request):
    if request.POST:
        form=EIGRP_Form(request.POST)
        if form.is_valid:
            form.save()
        return redirect(home)
    return render(request,'service/EIGRP.html',{'form':EIGRP_Form})

def RIP (request):
    if request.POST:
        form=RIP_Form(request.POST)
        if form.is_valid:
            form.save()
        return redirect(home)
    return render(request,'service/RIP.html',{'form':RIP_Form})
def OSPF(request):
    if request.POST:
        form=OSPF_Form(request.POST)
        if form.is_valid:
            form.save()
        return redirect(home)
    return render(request,'service/OSPF.html',{'form':OSPF_Form})
def BGP(request):
    if request.POST:
        form=BGP_Form(request.POST)
        if form.is_valid:
            form.save()
        return redirect(home)
    return render(request,'service/BGP.html',{'form':BGP_Form})
def IP(request):
    if request.POST:
        form=IP_Form(request.POST)
        if form.is_valid:
            form.save()
        return redirect(home)
    return render(request,'service/IP.html',{'form':IP_Form})
def Hostname_PE(request):
        
    return render (request, 'service/Hostname_PE.html', {'routers_core': routers_core})
def Configuration_Results(request):
    if request.POST:
        form=Configuration_Results_Form(request.POST)
        if form.is_valid:
            form.save()
        return redirect(home)
    return render(request,'service/Configuration_Results.html',{'form':Configuration_Results_Form})




