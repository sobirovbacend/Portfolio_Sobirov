from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.conf import settings

from .forms import *
from .models import *
from django.contrib.auth.models import User

# from django.template.loader import render_to_string

#
# from django.template.loader import get_template
# from xhtml2pdf import pisa


def index(request):
    hom = Home.objects.first()
    return render(request, "index.html", {"hom": hom})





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


# =============================

# Services

def service_admin_page(request):
    services = Service.objects.all()
    return render(request, "admin_service_list.html", {"services": services})
# --- Create service ---
def create_service(request):
    if request.method == "POST":
        form = ServiceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("service_admin_page")
    else:
        form = ServiceForm()
    return render(request, "service_form.html", {"form": form, "title": "Create New Service"})

# --- Update service ---
def update_service(request, id):
    service = get_object_or_404(Service, id=id)
    if request.method == "POST":
        form = ServiceForm(request.POST, request.FILES, instance=service)
        if form.is_valid():
            form.save()
            return redirect("service_admin_page")
    else:
        form = ServiceForm(instance=service)
    return render(request, "service_form.html", {"form": form, "title": "Update Service"})

# --- Delete service ---
def delete_service(request, id):
    service = get_object_or_404(Service, id=id)
    service.delete()
    return redirect("service_admin_page")


# =============================

# Services_Timeline


def timeline_admin_page(request):
    timelines = Timeline.objects.all()
    return render(request, "admin_timeline_list.html", {"timelines": timelines})

# --- Create ---
def create_timeline(request):
    if request.method == "POST":
        form = TimelineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("timeline_admin_page")
    else:
        form = TimelineForm()
    return render(request, "timeline_form.html", {"form": form, "title": "Create New Timeline"})

# --- Update ---
def update_timeline(request, id):
    timeline = get_object_or_404(Timeline, id=id)
    if request.method == "POST":
        form = TimelineForm(request.POST, instance=timeline)
        if form.is_valid():
            form.save()
            return redirect("timeline_admin_page")
    else:
        form = TimelineForm(instance=timeline)
    return render(request, "timeline_form.html", {"form": form, "title": "Update Timeline"})

# --- Delete ---
def delete_timeline(request, id):
    timeline = get_object_or_404(Timeline, id=id)
    timeline.delete()
    return redirect("timeline_admin_page")



# ==================
#  skils
# ==============
def skills_admin_page(request):
    skills = SkillsSection.objects.all()
    return render(request, "admin_skills_list.html", {"skills": skills})

# --- Create ---
def create_skills(request):
    if request.method == "POST":
        form = SkillsSectionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("skills_admin_page")
    else:
        form = SkillsSectionForm()
    return render(request, "skills_form.html", {"form": form, "title": "Create New Skill"})


# --- Update ---
# --- Update ---

def update_skills(request, id):
    skill = get_object_or_404(SkillsSection, id=id)
    if request.method == "POST":
        form = SkillsSectionForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            return redirect("skills_admin_page")
    else:
        form = SkillsSectionForm(instance=skill)
    return render(request, "skills_form.html", {"form": form, "title": "Update Skill"})


# --- Delete ---
def delete_skills(request, id):
    skill = get_object_or_404(SkillsSection, id=id)
    skill.delete()
    return redirect("skills_admin_page")






















def about_page(request):
    about = About.objects.first()
    services = Service.objects.filter(is_active=True)
    timeline = Timeline.objects.filter(is_active=True)
    skillsabout = SkillsSection.objects.filter(is_active=True)

    context = {
        'about': about,
        'services': services,  # MUHIM!
        'timeline': timeline,
        'skillsabout': skillsabout,
    }

    return render(request, "about.html", context)


def portfolio_page(request):
    categories = PortfolioCategory.objects.all()
    items = Portfoliopage.objects.all()

    context = {
        "categories": categories,
        "items": items,
    }
    return render(request, "portfolio.html", context)








# RECAPTCHA
# views.py - reCAPTCHA v2 UCHUN (SCORE TEKSHIRMASDAN)
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from django.conf import settings
from io import BytesIO
import requests
from .models import Home, About, Service, Timeline, SkillsSection


def about(request):
    """About page view"""
    about = About.objects.first()
    services = Service.objects.filter(is_active=True)
    timeline = Timeline.objects.filter(is_active=True)
    skillsabout = SkillsSection.objects.filter(is_active=True)

    context = {
        'about': about,
        'services': services,
        'timeline': timeline,
        'skillsabout': skillsabout,
    }

    return render(request, 'about.html', context)


def download_resume(request):
    """Resume PDF yuklash - reCAPTCHA v2 bilan"""

    # Token olish (GET parametr)
    token = request.GET.get('token')

    if not token:
        return JsonResponse({
            'success': False,
            'error': 'reCAPTCHA token topilmadi'
        })

    # reCAPTCHA v2 tekshirish (SCORE YO'Q!)
    try:
        data = {
            'secret': settings.RECAPTCHA_SECRET_KEY,
            'response': token
        }

        verify_response = requests.post(
            'https://www.google.com/recaptcha/api/siteverify',
            data=data,
            timeout=10
        )
        result = verify_response.json()

        # Debug log
        print(f"reCAPTCHA javob: {result}")

        # reCAPTCHA v2 - faqat success tekshirish (SCORE YO'Q!)
        if not result.get('success'):
            error_codes = result.get('error-codes', [])
            print(f"reCAPTCHA xatolik kodlari: {error_codes}")

            return JsonResponse({
                'success': False,
                'error': 'Robot tekshiruvi muvaffaqiyatsiz. Iltimos, qaytadan urinib ko\'ring.',
                'error_codes': error_codes
            })

        # reCAPTCHA muvaffaqiyatli!
        print("reCAPTCHA muvaffaqiyatli!")

    except requests.exceptions.Timeout:
        print("reCAPTCHA timeout xatolik")
        return JsonResponse({
            'success': False,
            'error': 'Tarmoq xatolik: timeout'
        })

    except Exception as e:
        print(f"reCAPTCHA xatolik: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': f'Xatolik: {str(e)}'
        })

    # PDF yaratish
    try:
        buffer = BytesIO()
        p = canvas.Canvas(buffer, pagesize=A4)

        width, height = A4
        y = height - 60  # Yuqoridan boshlash

        # ===== HOME SECTION =====
        home = Home.objects.first()
        if home:
            # Title
            p.setFont("Helvetica-Bold", 20)
            p.drawString(50, y, home.title)
            y -= 30

            # Hello + Creative
            p.setFont("Helvetica-BoldOblique", 14)
            p.drawString(50, y, f"{home.hellow} - {home.creative}")
            y -= 30

            # Description
            p.setFont("Helvetica", 11)
            lines = wrap_text(home.description, 85)
            for line in lines:
                if y < 60:
                    p.showPage()
                    y = height - 60
                p.drawString(50, y, line)
                y -= 16

            y -= 25

        # Separator line
        if y < 100:
            p.showPage()
            y = height - 60
        p.setStrokeColorRGB(0.7, 0.7, 0.7)
        p.line(50, y, width - 50, y)
        y -= 30

        # ===== ABOUT SECTION =====
        about = About.objects.first()
        if about:
            if y < 120:
                p.showPage()
                y = height - 60

            # Section title
            p.setFont("Helvetica-Bold", 16)
            p.setFillColorRGB(0.2, 0.4, 0.6)
            p.drawString(50, y, "About Me")
            p.setFillColorRGB(0, 0, 0)
            y -= 28

            # Name/Title
            p.setFont("Helvetica-Bold", 13)
            p.drawString(50, y, about.titlename)
            y -= 22

            # Description
            p.setFont("Helvetica", 10)
            lines = wrap_text(about.description, 90)
            for line in lines:
                if y < 60:
                    p.showPage()
                    y = height - 60
                p.drawString(50, y, line)
                y -= 15

            y -= 25

        # Separator
        if y < 100:
            p.showPage()
            y = height - 60
        p.setStrokeColorRGB(0.7, 0.7, 0.7)
        p.line(50, y, width - 50, y)
        y -= 30

        # ===== SERVICES/EXPERIENCE SECTION =====
        services = Service.objects.filter(is_active=True)
        if services.exists():
            if y < 150:
                p.showPage()
                y = height - 60

            # Section title
            p.setFont("Helvetica-Bold", 16)
            p.setFillColorRGB(0.2, 0.4, 0.6)
            p.drawString(50, y, "Experience / Services")
            p.setFillColorRGB(0, 0, 0)
            y -= 28

            for service in services:
                if y < 110:
                    p.showPage()
                    y = height - 60

                # Service title
                p.setFont("Helvetica-Bold", 12)
                p.drawString(70, y, service.title)
                y -= 20

                # Service description
                p.setFont("Helvetica", 9)
                lines = wrap_text(service.description, 85)
                for line in lines:
                    if y < 60:
                        p.showPage()
                        y = height - 60
                    p.drawString(70, y, line)
                    y -= 14

                y -= 12

        y -= 10

        # Separator
        if y < 100:
            p.showPage()
            y = height - 60
        p.setStrokeColorRGB(0.7, 0.7, 0.7)
        p.line(50, y, width - 50, y)
        y -= 30

        # ===== TIMELINE SECTION =====
        timeline = Timeline.objects.filter(is_active=True)
        if timeline.exists():
            if y < 150:
                p.showPage()
                y = height - 60

            # Section title
            p.setFont("Helvetica-Bold", 16)
            p.setFillColorRGB(0.2, 0.4, 0.6)
            p.drawString(50, y, "Timeline")
            p.setFillColorRGB(0, 0, 0)
            y -= 28

            for item in timeline:
                if y < 110:
                    p.showPage()
                    y = height - 60

                # Year + Title
                p.setFont("Helvetica-Bold", 11)
                p.drawString(70, y, f"{item.year} - {item.title}")
                y -= 18

                # Description
                p.setFont("Helvetica", 9)
                lines = wrap_text(item.description, 85)
                for line in lines:
                    if y < 60:
                        p.showPage()
                        y = height - 60
                    p.drawString(70, y, line)
                    y -= 14

                y -= 12

        y -= 10

        # Separator
        if y < 100:
            p.showPage()
            y = height - 60
        p.setStrokeColorRGB(0.7, 0.7, 0.7)
        p.line(50, y, width - 50, y)
        y -= 30

        # ===== SKILLS SECTION =====
        skills = SkillsSection.objects.filter(is_active=True)
        if skills.exists():
            if y < 200:
                p.showPage()
                y = height - 60

            # Section title
            p.setFont("Helvetica-Bold", 16)
            p.setFillColorRGB(0.2, 0.4, 0.6)
            p.drawString(50, y, "Skills")
            p.setFillColorRGB(0, 0, 0)
            y -= 28

            for skill in skills:
                if y < 80:
                    p.showPage()
                    y = height - 60

                # Skill name + percentage
                p.setFont("Helvetica-Bold", 11)
                p.drawString(70, y, f"{skill.title} - {skill.skillsfoiz}%")
                y -= 18

                # Skill description
                p.setFont("Helvetica", 9)
                lines = wrap_text(skill.descriptionskills, 85)
                for line in lines:
                    if y < 60:
                        p.showPage()
                        y = height - 60
                    p.drawString(70, y, line)
                    y -= 14

                y -= 5

                # Progress bar
                bar_max_width = 250
                bar_width = (skill.skillsfoiz / 100) * bar_max_width

                # Background bar
                p.setFillColorRGB(0.85, 0.85, 0.85)
                p.rect(70, y - 8, bar_max_width, 10, fill=1, stroke=0)

                # Progress bar
                p.setFillColorRGB(0.2, 0.6, 0.3)
                p.rect(70, y - 8, bar_width, 10, fill=1, stroke=0)

                # Reset color
                p.setFillColorRGB(0, 0, 0)

                y -= 25

        # PDF tugadi
        p.showPage()
        p.save()
        buffer.seek(0)

        # Response qaytarish
        response = HttpResponse(buffer, content_type="application/pdf")
        response['Content-Disposition'] = 'attachment; filename="Resume.pdf"'

        print("✅ PDF muvaffaqiyatli yaratildi va yuborildi!")
        return response

    except Exception as e:
        print(f"❌ PDF yaratishda xatolik: {str(e)}")
        import traceback
        traceback.print_exc()

        return JsonResponse({
            'success': False,
            'error': f'PDF yaratishda xatolik: {str(e)}'
        })


def wrap_text(text, max_chars):
    """Matnni qatorlarga bo'lish"""
    if not text:
        return []

    # Stringga aylantirish (agar boshqa tip bo'lsa)
    text = str(text)

    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + word + " "
        if len(test_line) <= max_chars:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line.strip())
            current_line = word + " "

    if current_line:
        lines.append(current_line.strip())

    return lines if lines else [""]











#  Chat Ai qoshilyapti jigar

# import json
# from django.http import JsonResponse
# from gpt4all import GPT4All
#
# # Model fayli yo'lini to'liq ko'rsating
# model = GPT4All("/home/sobirov/Downloads/ggml-gpt4all-l13b-snoozy.bin")
#
# def chat(request):
#     if request.method == "POST":
#         data = json.loads(request.body)
#         user_message = data.get("message")
#
#         about_me = """
#         Ismim Sobirov Salohiddin.
#         Men Django bilan portfolio saytlar yarataman.
#         Loyihalarim: Blog sayti, Portfolio sayt, ToDo App.
#         """
#
#         prompt = f"{about_me}\nFoydalanuvchi so‘radi: {user_message}\nJavob qisqa va do‘stona bo‘lsin."
#
#         ai_reply = model.generate(prompt)
#         return JsonResponse({"reply": ai_reply})
#
#
# model = GPT4All("/home/sobirov/Downloads/ggml-gpt4all-l13b-snoozy.bin", allow_download=False)
