from django.shortcuts import render,redirect

from django.views.generic import View

from myapp.forms import TodoForm,RegistrationForm,LogInform

from myapp.models import Todo

from django.contrib.auth import authenticate,login,logout

# Create your views here.

class TodoCreateView(View):

    def get(self,request,*args,**kwargs):

        form_instance=TodoForm()

        return render(request,"todocreate.html",{"form":form_instance})
    

    def post(self,request,*args,**kwargs):

        form_instance=TodoForm(request.POST)

        if form_instance.is_valid:


            form_instance.save()

            return redirect("todo-add")
        
        else:

            return render(request,"todocreate.html",{"form":form_instance})
        

class TodoListView(View):

    def get(self,request,*args,**kwargs):

        qs=Todo.objects.all()

        return render(request,"todo_list.html",{"works":qs})

class TodoEditView(View):

    def get(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        todo_obj=Todo.objects.get(id=id)

        form_instance=TodoForm(instance=todo_obj)

        return render(request,"todo_edit.html",{"form":form_instance})
    
    def post(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        todo_obj=Todo.objects.get(id=id)

        form_instance=TodoForm(request.POST,instance=todo_obj)

        if form_instance.is_valid:

            form_instance.save()

            return redirect("todo-add")
        
        else:

            return render(request,"todo_edit.html",{"form":form_instance})

    
class TodoDeleteView(View):

    def get(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        Todo.objects.get(id=id).delete()
        
        return redirect("todo-add")  
    
    
class RegisterationView(View):

    def get(self,request,*args,**kwargs):

        form_instance=RegistrationForm()

        return render(request,"register.html",{"form":form_instance})
    
    def post(self,request,*args,**kwargs):

        form_instance=RegistrationForm(request.POST)

        if form_instance.is_valid():

            form_instance.save()

            return redirect("sign-in")
        
        else:

            return render(request,"register.html",{"form":form_instance})

            
class LogInView(View):

    def get(self,request,*args,**kwargs):

        form_instance=LogInform()

        return render(request,"login.html",{"form":form_instance})
    
    def post(self,request,*args,**kwargs):

        fom_instance=LogInform(request.POST)

        if fom_instance.is_valid():

            data=fom_instance.cleaned_data

            user_obj=authenticate(request,**data)

            if user_obj:

                login(request,user_obj)

                return redirect("todo-add")
            
            return render(request,"login.html",{"form":fom_instance})

        
        
class SignOutView(View):

    def get(self,request,*args,**kwargs):

        logout(request)

        return redirect("sign-in")
