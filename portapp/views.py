from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.http import HttpResponse

from .forms import *
from .models import Home,About,AboutTarix,AboutSkills
from django.contrib.auth.models import User

from django.template.loader import render_to_string
from .models import Home


def index(request):
    hom = Home.objects.first()
    return render(request, "index.html", {"hom": hom})

def about(request):
    about = About.objects.first()
    return render(request, "about.html", {"about": about})






def resume(request):
    return render(request, "resume.html")

def services(request):
    return render(request,"services.html")

def portfolio(request):
    return render(request,"portfolio.html")

def contact(request):
    return render(request,"contact.html")

def loginPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                messages.success(request, 'Admin sifatida tizimga kirdingiz!')
                return redirect('adminUser')
            else:
                messages.success(request, 'Xush kelibsiz!')
                return redirect('userPage')
        else:
            messages.error(request, 'Username yoki parol xato!')

    form = UserLoginForm()
    return render(request, 'loginpage.html', {'form': form})


def adminUserPage(request):
    return render(request, 'adminpage.html')






def logoutUser(request):
    logout(request)
    messages.info(request, 'Tizimdan chiqdingiz.')
    return redirect('index')

def update_home_m1(request):


    hom = Home.objects.first()

    if request.method == "POST":
        form = HomeForm(request.POST, request.FILES, instance=hom)
        if form.is_valid():
            form.save()
            return redirect("adminUser")
    else:
        form = HomeForm(instance=hom)

    return render(request, "updatehome_main1.html", {"form": form})


def update_about_m1(request):


    about = About.objects.first()

    if request.method == "POST":
        form = AboutForm(request.POST, request.FILES, instance=about)
        if form.is_valid():
            form.save()
            return redirect("adminUser")
    else:
        form = AboutForm(instance=about)

    return render(request, "updateabout_main1.html", {"form": form})