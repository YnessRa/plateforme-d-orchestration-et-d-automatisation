from django.forms import ModelForm
from .models import client
from django import forms

class ClientForm(ModelForm):
    post = forms.CharField (widget=forms.TextInput(
          attrs={
              'class' : 'form-control',
              'placeholder': 'write here...'
          
          
          }
    ))

    class Meta: 
        model = client
        fields = ['nom' , 'prenom']