from django.shortcuts import render, HttpResponse , redirect
from django.template import loader
from django.contrib.auth.forms import authenticate, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.generic import TemplateView
from pathlib import Path
import os
from os import path
from ansible import playbook
import json
import sys , yaml
import jinja2
import shutil
from pathlib import Path
from jinja2 import Environment, FileSystemLoader , Template

routers =[('PE21', 'PE21'), ('PE22', 'PE22'), ('PE41', 'PE41'), ('PE42', 'PE42')]
routers_core =[('P1', 'P1'), ('P2', 'P2'), ('P3', 'P3'), ('P4', 'P4')]
Clients =[('ClientB1', 'ClientB1'), ('ClientB2', 'ClientB2')]


interfaces_core =[('ethernet 1/0', 'ETH 1/0'), ('ethernet 1/1', 'ETH 1/1'), ('ethernet 1/2', 'ETH 1/2'), ('ethernet 1/3', 'ETH 1/3'), ('ethernet 1/4', 'ETH 1/4'), ('ethernet 1/5', 'ETH 1/5'), ('ethernet 1/6', 'ETH 1/6'), ('ethernet 1/7', 'ETH 1/7'),
                  ('ethernet 2/0', 'ETH 2/0'), ('ethernet 2/1', 'ETH 2/1'), ('ethernet 2/2', 'ETH 2/2'), ('ethernet 2/3', 'ETH 2/3'), ('ethernet 2/4', 'ETH 2/4'), ('ethernet 2/5', 'ETH 2/5'), ('ethernet 2/6', 'ETH 2/6'), ('ethernet 2/7', 'ETH 2/7'), 
                  ('ethernet 3/0', 'ETH 3/0'), ('ethernet 3/1', 'ETH 3/1'), ('ethernet 3/2', 'ETH 3/2'), ('ethernet 3/3', 'ETH 3/3'), ('ethernet 3/4', 'ETH 3/4'), ('ethernet 3/5', 'ETH 3/5'), ('ethernet 3/6', 'ETH 3/6'), ('ethernet 3/7', 'ETH 3/7'), 
                  ('ethernet 4/0', 'ETH 4/0'), ('ethernet 4/1', 'ETH 4/1'), ('ethernet 4/2', 'ETH 4/2'), ('ethernet 4/3', 'ETH 4/3'), ('ethernet 4/4', 'ETH 4/4'), ('ethernet 4/5', 'ETH 4/5'), ('ethernet 4/6', 'ETH 4/6'), ('ethernet 4/7', 'ETH 4/7'), 
                 ]
interfaces_pe =[('ethernet 1/0', 'ETH 1/0'), ('ethernet 1/1', 'ETH 1/1'), ('ethernet 1/2', 'ETH 1/2'), ('ethernet 1/3', 'ETH 1/3'), 
                  ('ethernet 2/0', 'ETH 2/0'), ('ethernet 2/1', 'ETH 2/1'), ('ethernet 2/2', 'ETH 2/2'), ('ethernet 2/3', 'ETH 2/3'), 
                  ('ethernet 3/0', 'ETH 3/0'), ('ethernet 3/1', 'ETH 3/1'), ('ethernet 3/2', 'ETH 3/2'), ('ethernet 3/3', 'ETH 3/3'), 
                  ('ethernet 4/0', 'ETH 4/0'), ('ethernet 4/1', 'ETH 4/1'), ('ethernet 4/2', 'ETH 4/2'), ('ethernet 4/3', 'ETH 4/3'), 
                 ]
interfaces_ce =[('ethernet 1/0', 'ETH 1/0'), ('ethernet 1/1', 'ETH 1/1'), ('ethernet 1/2', 'ETH 1/2'), ('ethernet 1/3', 'ETH 1/3'), 
                  ('ethernet 2/0', 'ETH 2/0'), ('ethernet 2/1', 'ETH 2/1'), ('ethernet 2/2', 'ETH 2/2'), ('ethernet 2/3', 'ETH 2/3'), 
                  ('ethernet 3/0', 'ETH 3/0'), ('ethernet 3/1', 'ETH 3/1'), ('ethernet 3/2', 'ETH 3/2'), ('ethernet 3/3', 'ETH 3/3'), 
                  ('ethernet 4/0', 'ETH 4/0'), ('ethernet 4/1', 'ETH 4/1'), ('ethernet 4/2', 'ETH 4/2'), ('ethernet 4/3', 'ETH 4/3'), 
                 ]




def login(request): 
    if request.method =='POST':
        form= AuthenticationForm(data=request.POST)
        if form.is_valid():
            return redirect('home.html')
    else:
        form=AuthenticationForm()
    return render(request, 'login.html')
def home(request):
    return render(request, 'home.html')

def test(request):
    if request.method == 'POST':
        
        x=request.POST['router']
        f1= open('/etc/ansible/config_data/'+x+'.yml', 'w')
        f1.write('hostname '+request.POST['hostname'])
        return render(request, 'test.html', {'routers': routers})
    else:
        return render(request, 'test.html', {'routers': routers} )
    return render(request, 'test.html', {'routers': routers} )

#---------------------------------------------------------------------------------------------------
 


#---------------------------------------------------------------------------------------------    
def make_file_pe(item, file_name_pe,vrf_data):
    
    f= open(file_name_pe,'w')
    f.write('---\n')
    f.write('vrfs: \n')
    f.write('  - name: '+ vrf_data['vrf']+"\n")
    f.write('    rd: '+ vrf_data['rd'] +"\n")
    f.write('    rt: '+ vrf_data['rt']+"\n")
    f.write('interface_fors:\n')
    f.write('  - name: '+item['int_pe']+"\n")
    f.write('    forwording: '+vrf_data['vrf']+"\n")
    f.write('    ip: '+item['ip']+"\n")
   
    f.write('ospfs: \n')
    f.write('  - id: '+vrf_data['areaid']+"\n")
    f.write('    network: '+item['network']+"\n")

    f.close
    

def make_file_ce(item, file_name_ce,vrf_data):
    f= open(file_name_ce,'w')
    f.write('---\n')
    f.write('ospfs: \n')
    f.write('  - id: '+vrf_data['areaid']+"\n")

    f.write('    network: '+item['network']+"\n")

    f.close

def make_config_pe(file_name_pe,item):
    ENV = Environment(loader=FileSystemLoader('/etc/ansible/templatesJ2/'))
    Template = ENV.get_template("templatePEl3vpn.j2")
    config_name_pe=('/etc/ansible/config_txt/l3vpn/datatxtpe.txt')
    with open(file_name_pe) as y:
        data2 = yaml.load(y)
        f = open(config_name_pe,'w')
        config = Template.render(data2)
        f.write(config)
        f.close
    return(config_name_pe)

def make_config_ce(file_name_ce,item):
    ENV = Environment(loader=FileSystemLoader('/etc/ansible/templatesJ2/'))
    Template = ENV.get_template("templateCEl3vpn.j2")
    config_name_ce=('/etc/ansible/config_txt/l3vpn/datatxtce.txt')
    with open(file_name_ce) as y:
        data2 = yaml.load(y)
        f = open(config_name_ce,'w')
        config = Template.render(data2)
        f.write(config)
        f.close
    return(config_name_ce)

def l3vpn(request):

    if request.method =='POST':
       # return HttpResponse(request.POST['json_data'])
        data = json.loads(request.POST['json_data'])
        router_data = data['router_data']
        vrf_data = data['vrf_data']
        
        for item in router_data:
            file_name_pe= '/etc/ansible/config_data/l3vpn/datartrpe.yml'
            file_name_ce= '/etc/ansible/config_data/l3vpn/datace.yml'
            make_file_pe(item, file_name_pe,vrf_data)
            make_file_ce(item, file_name_ce,vrf_data)
            config_name_pe= make_config_pe(file_name_pe, item)
            config_name_ce=make_config_ce(file_name_ce,item)

            path = '/etc/ansible/playbook/'
            f=open(config_name_ce,'r')         
            os.system('ansible-playbook '+path+'l3vpnce.yml --extra-vars host='+item['router_ce'])
            
            f2=open(config_name_pe,'r')
            os.system('ansible-playbook '+path+'l3vpnpe.yml --extra-vars host='+item['router_pe'])
            f2.close
            f.close


        return render(request, 'l3vpn.html', {'routers': routers,'interfaces_pe': interfaces_pe, 'Clients': Clients,'interfaces_ce': interfaces_ce } )


    return render(request, 'l3vpn.html', {'routers': routers,'interfaces_pe': interfaces_pe, 'Clients': Clients,'interfaces_ce': interfaces_ce} )

#----------------------------------------------------------------------------------------------------------
#{"router":"PE41","int":"Eth 1/1","desc":"","ip":"","mask":"","addip":"","rd":"","import":"","export":""}
#


def l2vpn(request):
    if request.method=='POST':
        x1=request.POST['router1']
        x2=request.POST['router2']

        f1 = open('/etc/ansible/config_data/l2vpn/datar1.yml', 'w')
        f1.write('---\n')
        f1.write('interfacesl2vpns:\n')
        f1.write('  - name: '+ request.POST['int1']+'\n')
        f1.write('    description: '+ request.POST['desc1']+'\n')
        f1.write('    ipotherside: '+ request.POST['ip1']+'\n')
        f1.write('    vc: '+ request.POST['vc']+'\n')
        f1.close

        f2 = open('/etc/ansible/config_data/l2vpn/datar2.yml', 'w')
        f2.write('---\n')
        f2.write('interfacesl2vpns:\n')
        f2.write('  - name: '+ request.POST['int2']+'\n')
        f2.write('    description: '+ request.POST['desc2']+'\n')
        f2.write('    ipotherside: '+ request.POST['ip2']+'\n')
        f2.write('    vc: '+ request.POST['vc']+'\n')
        f2.close

        ENV = Environment(loader=FileSystemLoader('/etc/ansible/templatesJ2/'))
        Template = ENV.get_template("template_config.j2")
        f1= open('/etc/ansible/config_data/l2vpn/datar1.yml', 'r') 
        txt_rtr1=('/etc/ansible/config_txt/l2vpn/l2vpnrtr1.txt')
        datar1 = yaml.full_load(f1)
        f11 = open(txt_rtr1, 'w')
        config1 = Template.render(datar1)
        f11.write(config1)  
        f11.close      

        f2= open('/etc/ansible/config_data/l2vpn/datar2.yml','r')
        txt_rtr2=('/etc/ansible/config_txt/l2vpn/l2vpnrtr2.txt')        
        datart2 = yaml.full_load(f2)
        f22 = open(txt_rtr2,'w')
        config2 = Template.render(datart2)
        f22.write(config2)
        f22.close
        
        f11=open(txt_rtr1,'r')
        f22=open(txt_rtr2,'r')

        path = '/etc/ansible/playbook/'
        os.system('ansible-playbook '+path+'addl2vpnr1.yml --extra-vars host='+x1)
        os.system('ansible-playbook '+path+'addl2vpnr2.yml --extra-vars host='+x2)

        f11.close
        f22.close
        return render (request, 'l2vpn.html', {'routers': routers , 'interfaces_pe': interfaces_pe})
    return render (request, 'l2vpn.html', {'routers': routers , 'interfaces_pe': interfaces_pe})

#---------------------------------------------------------------------------------------------------------

def addpseudowire(request):
    if request.method=='POST':
        rtrpseudo=request.POST['router']
        
        
        f = open('/etc/ansible/config_data/pseudowire/pseudo.yml', 'w')
        f.write('---\n')
        f.write('pseudowires:\n')
        f.write('  - pseudowire_class: '+request.POST['pseudowire']+'\n')
        f.write('    encapsulation: mpls')
        f.close

        f= open('/etc/ansible/config_data/pseudowire/pseudo.yml', 'r')
        #return HttpResponse(f)
        ENV = Environment(loader=FileSystemLoader('/etc/ansible/templatesJ2/'))
        Template = ENV.get_template("template_config.j2")
        txt_pseudo=('/etc/ansible/config_txt/pseudowire/pseudo.txt')
        
        data1 = yaml.full_load(f)
        f1 = open(txt_pseudo,'w')
        config = Template.render(data1)
        f1.write(config)
        f1.close
        f1=open(txt_pseudo,'r')
        path2 = '/etc/ansible/playbook/'
        os.system('ansible-playbook '+path2+'addpseudowire.yml --extra-vars host='+rtrpseudo)
        f.close
        return render (request, 'addpseudowire.html', {'routers': routers})
    return render (request, 'addpseudowire.html', {'routers': routers})

#---------------------------------------------------------------------------------------------------

def deletevpn(request):
    if request.method=='POST':
        x=request.POST['router']
        f = open('/etc/ansible/config_txt/deletevpn/deletevpn.txt', 'w')
        f.write('no ip vrf '+request.POST['vrf'])
        f.close

        f = open('/etc/ansible/config_txt/deletevpn/deletevpn.txt', 'r')
        path = '/etc/ansible/playbook/'
        os.system('ansible-playbook '+path+'deletevpn.yml --extra-vars host='+x)
        f.close
        return render (request, 'deletevpn.html', {'routers': routers})
    return render (request, 'deletevpn.html', {'routers': routers})


#---------------------------------------------------------------------------------------------------



def rapport(request):
    result=''
    if request.method=='POST':
        router=request.POST['router']
        choix=request.POST['choix']
        path = '/etc/ansible/playbook/'
        os.system('ansible-playbook '+path+choix+'.yml --extra-vars host='+router)
        f = open('/etc/ansible/config_txt/report.txt', 'r')
        result= f.read()
        
        f.close
    return render (request, 'rapport.html', {'routers': routers,'result':result})

#---------------------------------------------------------------------------------------------------


def changehostname(request):
    if request.method=='POST':
        x=request.POST['router']
        f = open('/etc/ansible/config_data/changehostname/hostname.yml', 'w')
        f.write('---\n')
        f.write('hostname: '+request.POST['hostname'])
        f.close
        

        f= open('/etc/ansible/config_data/changehostname/hostname.yml', 'r')
        #return HttpResponse(f)
        ENV = Environment(loader=FileSystemLoader('/etc/ansible/templatesJ2/'))
        Template = ENV.get_template("template.j2")
        txt_hostname=('/etc/ansible/config_txt/changehostname/hostname.txt')
        datax = yaml.full_load(f)
        f.close
        f1 = open(txt_hostname,'w')
        config = Template.render(datax)
        f1.write(config)
        f1.close
        f1 = open(txt_hostname,'r')
        path = '/etc/ansible/playbook/'
        os.system('ansible-playbook '+path+'changehostname.yml --extra-vars host='+x)
        f1.close
        return render (request, 'changehostname.html', {'routers_core': routers_core})

    return render (request, 'changehostname.html', {'routers_core': routers_core})

#---------------------------------------------------------------------------------------------------


def setinterface(request):
    if request.method=='POST':
        x=request.POST['router']
        f = open('/etc/ansible/config_data/setinterface/interface.yml', 'w')
        f.write('---\n')
        f.write('interfaces: \n')
        f.write('  - name: '+request.POST['int']+'\n')
        f.write('    description: '+request.POST['desc']+'\n')
        f.write('    ip: '+request.POST['ip']+'\n')
        f.write('    mask: '+request.POST['mask']+'\n')
        f.close
        
        f= open('/etc/ansible/config_data/setinterface/interface.yml', 'r')
        #return HttpResponse(f)
        ENV = Environment(loader=FileSystemLoader('/etc/ansible/templatesJ2/'))
        Template = ENV.get_template("template_config.j2")
        txt_interface=('/etc/ansible/config_txt/setinterface/interface.txt')
        datax = yaml.full_load(f)
        f.close
        f1 = open(txt_interface,'w')
        config = Template.render(datax)
        f1.write(config)
        f1.close
        f1 = open(txt_interface,'r')
        path = '/etc/ansible/playbook/'
        os.system('ansible-playbook '+path+'setinterface.yml --extra-vars host='+x)
        f1.close

        return render (request, 'setinterface.html', {'routers': routers,'interfaces_pe': interfaces_pe})
    return render (request, 'setinterface.html', {'routers': routers,'interfaces_pe': interfaces_pe})

def eigrp(request):
    if request.method=='POST':
        x=request.POST['router']
        f = open('/etc/ansible/config_txt/eigrp/eigrp.txt', 'w')
        f.write('router eigrp 1 \n')
        f.write('   network '+request.POST['network']+' 0.0.0.3')
        f.close

        f = open('/etc/ansible/config_txt/eigrp/eigrp.txt', 'r')
        path = '/etc/ansible/playbook/'
        os.system('ansible-playbook '+path+'eigrp.yml --extra-vars host='+x)
        f.close
        return render (request, 'eigrp.html', {'routers': routers})
    return render (request, 'eigrp.html', {'routers': routers})
