from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.http import JsonResponse
from django.template import loader
import json
import re
from django.contrib.auth import get_user_model, login, logout
from django.contrib import messages
from .models import User
from .forms import RegisterForm
from django.db.models import Q


def loadLoginPage(request):
    return render(request, "login.html")

def loadRegisterPage(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registered, please log in....')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, "register.html", {"form": form})

def login_user(request):

    if request.method == 'POST':
        try:
            password = ''

            data = json.loads(request.body.decode('utf-8'))

            password = data.get('Password', '').strip()
            user_input = data.get('Username', '').strip()

            user = User.objects.filter(Q(username = user_input) | Q(email = user_input)).first()

            if(user is None):
                return JsonResponse({'status' : 'ERROR', 'message' : 'User Not Found'})

            if user.check_password(password):
                login(request, user)
                return JsonResponse({'status' : 'Success', 'message' : 'User logged in'})
            else:
                return JsonResponse({'status' : 'ERROR', 'message' : 'Incorrect Password'})          

        except Exception as e:
            return JsonResponse({
                'status': 'ERROR',
                'message': str(e)
            }, status=400)

    return JsonResponse({
        'status': 'ERROR',
        'message': 'Only POST requests are allowed'
    }, status=405)

def logout_view(request):
    logout(request)
    return redirect('/')
    