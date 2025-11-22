from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.forms import ModelForm
from .models import AddClient,CreateL3VPN,EIGRP_Model,RIP_Model,OSPF_Model,BGP_Model,IP_Model,Hostname_PE_Model,Configuration_Results_Model

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']



class L3VPN_Form(ModelForm):
    VRF= forms.TextInput()
    Route_Distangushers= forms.TextInput()
    Route_Target=forms.TextInput()
    nbr_Routeur_Configured=forms.TextInput()
    OSPF_ID=forms.TextInput()
    class Meta:
        model=CreateL3VPN
        fields=['VRF','Route_Distangushers','Route_Target','nbr_Routeur_Configured','OSPF_ID']



class Client_Form(ModelForm):
    Router_PE=forms.TextInput()
    Interface_PE_CE=forms.TextInput()
    IP_Interface_PE_CE=forms.TextInput()
    Router_CE=forms.TextInput()
    Interface_CE_PE=forms.TextInput()
    Network_CE_PE=forms.TextInput()
    class Meta:
        model=AddClient
        fields=['Router_PE','Interface_PE_CE','IP_Interface_PE_CE','Router_CE','Interface_CE_PE','Network_CE_PE']

class EIGRP_Form (ModelForm):
    Router=forms.TextInput()
    Network=forms.TextInput()
    class Meta:
        model=EIGRP_Model
        fields=['Router','Network']

class RIP_Form (ModelForm):
    Router=forms.TextInput()
    Network=forms.TextInput()
    class Meta:
        model=RIP_Model
        fields=['Router','Network']
class OSPF_Form (ModelForm):
    Router=forms.TextInput()
    Network=forms.TextInput()
    class Meta:
        model=OSPF_Model
        fields=['Router','Network']
class BGP_Form (ModelForm):
    Router=forms.TextInput()
    Network=forms.TextInput()
    class Meta:
        model=BGP_Model
        fields=['Router','Network']
class IP_Form (ModelForm):
    Router=forms.TextInput()
    Interface=forms.TextInput()
    Decriptions=forms.TextInput()
    IP_Address=forms.TextInput()
    Mask=forms.TextInput()
    class Meta:
        model=IP_Model
        fields=['Router','Interface','Decriptions','IP_Address','Mask']
class Hostname_PE_Form (ModelForm):
    Router=forms.TextInput()
    New_Hostname=forms.TextInput()
    class Meta:
        model=Hostname_PE_Model
        fields=['Router','New_Hostname']
class Configuration_Results_Form (ModelForm):
    Router=forms.TextInput()
    Verication=forms.TextInput()
    class Meta:
        model=Configuration_Results_Model
        fields=['Router','Verication']
class routers(forms.Form):
    PE21='PE21'
    PE22='PE22'
    PE41='PE41'
    PE42='PE42'
    router=[
        (PE21,'PE21'),
        (PE22,'PE22'),
        (PE41,'PE41'),
        (PE42,'PE42'),
    ]