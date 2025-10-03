from django import forms
from myapp.models import Todo
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


from django import forms
from myapp.models import Todo

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title", "status"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}), 
            "status": forms.TextInput(attrs={"class": "form-control"})  
        }

 



class RegistrationForm(UserCreationForm):

    class Meta:

        model = User

        fields=["username","email","password1","password2"]


class LogInform(forms.Form):

        username=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control mb-3"})) 

        password=forms.CharField(widget=forms.PasswordInput(attrs={"class":"form-control mb-3"}))     

