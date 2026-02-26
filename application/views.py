from django.utils import timezone
from django.contrib.auth.forms import UserCreationForm
from urllib import request
from django.http import HttpResponseRedirect, JsonResponse
from django.shortcuts import redirect, render
from django.contrib.sessions.models import Session  # ✅ Correct model

from application.models import *
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import enquiry_tableSerializer
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm

# Create your views here.
def home(request):
    if request.method=='POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        info = enquiry_table(name=name,email=email,phone=phone,message=message)
        info.save()

        messages.success(request,'Enquiry form submitted successfully...') 

    return render(request, 'index.html')

def Game_1(request):
    return render(request, 'Games/Counter_Strike.html')

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                return redirect('dashboard')  # Redirect to your home/dashboard page
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid credentials.")
    else:
        form = AuthenticationForm()

    return render(request, 'user_login.html', {'form': form})

def user_signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f"Welcome to GameZone, {username}! You can now log in.")
            return redirect('login')  # redirect to login page on successful signup
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserCreationForm()
        
    return render(request, 'user_signup.html', {'form': form})  # always render form with context

def Game_2(request):
    return render(request, 'Games/Amenti.html')

def Game_3(request):
    return render(request, 'Games/RDR2.html')

def Game_4(request):
    return render(request, 'Games/Assassin_Creed_Od.html')

def Game_5(request):
    return render(request, 'Games/COD_MW.html')

def Game_6(request):
    return render(request, 'Games/NFS_Payback.html')

def Game_7(request):
    return render(request, 'Games/BM_Wukong.html')

def Game_8(request):
    return render(request, 'Games/Uncharted_4.html')

def Game_9(request):
    return render(request, 'Games/Kamala.html')

def reg_form(request):
    return render(request, 'forms/contact.php')

# def register_user(request):

#     if request.method == 'POST':
#         username = request.POST.get('username')
#         email = request.POST.get('email')
#         password1 = request.POST.get('password')
#         password2 = request.POST.get('password2')

#         myuser = User.objects.create_user(username, email, password1)
        
#         # Import below module in views.py to access User() function
#         # User is a default table name where all users are stored, which admin user we create that also stored in User table

#         # from django.contrib.auth.models import User

#         myuser.save()

#         messages.success(request, 'Congratulations, You are sign-up successfully, Now you can sign-in.. ')


#     return render(request, 'Register.html')


# def login_user(request):
    if request.method == "POST":
        a = request.POST['username']
        b = request.POST['password']
        
        user = authenticate(request, username = a, password = b)

        if user is not None:
            # is not None is keyword None 'N' is capital which check above user (username and password) is available in database or not

            login(request, user)
            # Redirect to a success page.
            return redirect('dashboard')
            # redirect('dashboard') - dashboard is a technical name not a path name, give technical name of that function from where dashboard.html page will render
            
            # from django.shortcuts import redirect, render - this module we need to import in same file, to access redirect() where only path name should be call
        else:
            # display 'invalid login' error message
            messages.error(request, 'In-correct username or password!..')    
        
    return render(request, 'Login.html')



def news1(request):
    return render(request, 'news.html')

def Fantasy_news(request):
    
    return render(request, 'HomeP_News/Fantasy_news.html')

def Legacy_news(request):
    
    return render(request, 'HomeP_News/Legacy_news.html')

def MarvelR_news(request):
    
    return render(request, 'HomeP_News/Marvel_rivals.html')

def Gta6_news(request):
    
    return render(request, 'HomeP_News/Gta6.html')


def Xbox_news(request):
    
    return render(request, 'HomeP_News/Xbox.html')

def dashboard(request):
    # info = enquiry_table.objects.all() # type: ignore
    # # contact is table name which we create in models.py
    # data = {'information':info}
    return render(request, 'dashboard/dashboard.html')

@login_required(login_url=('/login/'))
def enq_tables(request):
    info = enquiry_table.objects.all()
    data = {'information':info}
    return render(request,'dashboard/tables.html',data)

def delete_record(request, id):
    if request.method=='POST':
        data = enquiry_table.objects.get(pk=id)
        data.delete()
    return HttpResponseRedirect('/table/')

def edit_record(request, id):
    info = enquiry_table.objects.filter(pk=id)
    # Use filter() for fetching number of records same time, get() fetch only one record but we want same time all records which is available in table, therefore use filter(pk=id)

    data = {'information': info}
    return render(request, 'dashboard/editrecord.html', data)

def update_record(request, id):
    info = enquiry_table.objects.get(pk=id)
    
    info.name = request.POST.get('name')
    info.email = request.POST.get('email')
    info.phone = request.POST.get('phone')
    info.message = request.POST.get('message')
    info.save()
    
  # info.name, info.email because that particular records we want to update not all column data.

    return HttpResponseRedirect('/table/')

def logout_user(request):
    logout(request)
    return redirect('/')

class student_data(APIView):
    def get(self, request, format=None):
        data = enquiry_table.objects.all()
        serializer = enquiry_tableSerializer(data, many=True)
        return Response(serializer.data)


def get_online_users(request):
    now = timezone.now()
    active_sessions = Session.objects.filter(expire_date__gte=now)

    user_ids = []
    for session in active_sessions:
        data = session.get_decoded()
        if '_auth_user_id' in data:
            user_ids.append(data['_auth_user_id'])

    online_users = User.objects.filter(id__in=user_ids).count()
    total_users = User.objects.count()

    percentage = round((online_users / total_users) * 100, 2) if total_users else 0

    return JsonResponse({
        "count": online_users,
        "percentage": percentage
    })

@login_required
def change_password(request):
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_new_password = request.POST.get('confirm_password')  # Make sure name matches the form field

        user = request.user  # safer than querying with username

        if not user.check_password(current_password):
            messages.error(request, "Current password is incorrect.")
            return redirect('/change_password/')
        
        if new_password != confirm_new_password:
            messages.error(request, "New passwords do not match.")
            return redirect('/change_password/')

        user.set_password(new_password)
        user.save()

        messages.success(request, 'Your password was successfully updated! Please log in again.')
        return redirect('/login/')  # Redirect to login after password change

    return render(request, 'dashboard/change_password.html')