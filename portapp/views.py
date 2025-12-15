from unicodedata import category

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



def portfolio(request, pk=None):
    categories = PortfolioCategory.objects.all()  # barcha categorylar
    portfpgstart = PortfolioPageStart.objects.first()

    if pk:
        category = get_object_or_404(PortfolioCategory, pk=pk)
        items = Portfoliopage.objects.filter(category=category)
    else:
        category = None
        items = Portfoliopage.objects.all()

    context = {
        "categories": categories,
        "category": category,
        "items": items,
        "portfpgstart":portfpgstart,
    }
    return render(request, "portfolio.html", context)




# =================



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

# ===========
# Portfolio Page
# ===========




# # --- Admin sahifasi ---
# def portfolioPageStart(request):
#     portstart = PortfolioPageStart.objects.all()
#     context = {
#         "portstart":portstart,
#     }
#     return render(request, "admin_portfolio_list.html", context)

# def portfolioPageStart(request):
#     if request.method == "POST":
#         form = PortfolioPageStartForm(request.POST,)
#         if form.is_valid():
#             form.save()
#             return redirect('portfolio_admin_page')
#     else:
#         form = PortfoliopageForm()
#     return render(request, "portfoliopage_form.html", {"form": form, "name": "Yangi Portfolio malumot  qo‘shish"})


def portfolio_admin_page(request):
    categories = PortfolioCategory.objects.all()
    items = Portfoliopage.objects.all()
    context = {
        "categories":categories,
        "items":items
    }
    return render(request, "admin_portfolio_list.html", context)



# def contact_admin_page(request):
#     categories = ContactPage.objects.all()
#     context = {
#         "categories":categories,
#
#     }
#     return render(request, "admin_contact_list.html", context)



# --- Yangi category qo‘shish ---
def portfolio_category_add(request):
    if request.method == "POST":
        form = PortfolioCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('portfolio_admin_page')
    else:
        form = PortfolioCategoryForm()
    return render(request, "portfolio_category_form.html", {"form": form, "name": "Yangi category qo‘shish"})
# --- Yangi item qo‘shish ---

def portfoliopage_add(request):
    if request.method == "POST":
        form = PortfoliopageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('portfolio_admin_page')
    else:
        form = PortfoliopageForm()
    return render(request, "portfoliopage_form.html", {"form": form, "name": "Yangi Portfolio item qo‘shish"})

# --- Item update ---
def portfoliopage_update(request, pk):
    item = get_object_or_404(Portfoliopage, pk=pk)
    if request.method == "POST":
        form = PortfoliopageForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect('portfolio_admin_page')
    else:
        form = PortfoliopageForm(instance=item)
    return render(request, "portfoliopage_form.html", {"form": form, "name": "Portfolio itemni o‘zgartirish"})

# --- Item delete ---
def portfoliopage_delete(request, pk):
    item = get_object_or_404(Portfoliopage, pk=pk)
    if request.method == "POST":
        item.delete()
        return redirect('portfolio_admin_page')
    return render(request, "portfoliopage_confirm_delete.html", {"item": item})


# --- Categoryni o‘zgartirish ---
def portfolio_category_update(request, pk):
    category = get_object_or_404(PortfolioCategory, pk=pk)
    if request.method == "POST":
        form = PortfolioCategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('portfolio_admin_page')
    else:
        form = PortfolioCategoryForm(instance=category)
    return render(request, "portfolio_category_form.html", {"form": form, "name": "Categoryni o‘zgartirish"})

# --- Categoryni o‘chirish ---
def portfolio_category_delete(request, pk):
    category = get_object_or_404(PortfolioCategory, pk=pk)
    if request.method == "POST":
        category.delete()
        return redirect('portfolio_admin_page')
    return render(request, "portfolio_category_confirm_delete.html", {"category": category})



def create_services(request):
    if request.method == "POST":
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("service_admin_page")
    else:
        form = ServiceForm()
    return render(request, "service_form.html", {"form": form, "title": "Create New Service"})


def create_timelines(request):
    if request.method == "POST":
        form = TimelineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("timeline_admin_page")
    else:
        form = TimelineForm()
    return render(request, "timeline_form.html", {"form": form, "title": "Create New Timeline"})
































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



# Contact Page
def contact(request):
    contact_page = ContactPage.objects.first()
    # form = ContactMessageForm()

    # if request.method == "POST":
    #     form = ContactMessageForm(request.POST)
    #     if form.is_valid():
    #         form.save()
    #         return redirect("contact")

    context = {
        "contact_page": contact_page,
        # "form": form,
    }
    return render(request, "contact.html", context)

def update_contact_page(request):
    contact = ContactPage.objects.first()

    if request.method == "POST":
        form = ContactPageForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect("adminUser")  # admin dashboard
    else:
        form = ContactPageForm(instance=contact)

    return render(request, "update_contact_page.html", {
        "form": form,
        "contact": contact,
    })

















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


# def portfolio_page(request):
#     category = PortfolioCategory.objects.all()
#     items1 = Portfoliopage.objects.all()
#     print(f"Category count: {category.count()}")  # Konsolga chiqadi
#     for cat in category:
#         print(f"Category name: {cat.name}")
#
#     context = {
#         "category": category,
#         "items1": items1,
#     }
#     return render(request, "portfolio.html", context)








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

    # ===== reCAPTCHA TOKEN =====
    token = request.GET.get("token")
    if not token:
        return JsonResponse({"success": False, "error": "reCAPTCHA token topilmadi"})

    try:
        data = {
            "secret": settings.RECAPTCHA_SECRET_KEY,
            "response": token
        }
        response = requests.post(
            "https://www.google.com/recaptcha/api/siteverify",
            data=data,
            timeout=10
        )
        result = response.json()

        if not result.get("success"):
            return JsonResponse({"success": False, "error": "Robot tekshiruvi muvaffaqiyatsiz"})

    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)})

    # ===== PDF BOSHLASH =====
    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    y = height - 60

    # ================= HOME =================
    home = Home.objects.first()
    if home:
        p.setFont("Helvetica-Bold", 20)
        p.drawString(50, y, home.title)
        y -= 30

        p.setFont("Helvetica-Oblique", 14)
        p.drawString(50, y, f"{home.hellow} - {home.creative}")
        y -= 25

        p.setFont("Helvetica", 11)
        for line in wrap_text(home.description, 90):
            p.drawString(50, y, line)
            y -= 16

        if home.photo:
            try:
                p.drawImage(
                    home.photo.path,
                    width - 230,
                    y - 180,
                    width=180,
                    height=180
                )
                y -= 200
            except:
                pass

    # ================= ABOUT =================
    about = About.objects.first()
    if about:
        if y < 150:
            p.showPage()
            y = height - 60

        p.setFont("Helvetica-Bold", 16)
        p.drawString(50, y, "About Me")
        y -= 25

        p.setFont("Helvetica-Bold", 16)
        p.drawString(50, y, about.titlename)
        y -= 14

        p.setFont("Helvetica", 10)
        for line in wrap_text(about.description, 95):
            p.drawString(50, y, line)
            y -= 20

    # ================= SERVICES =================
    services = Service.objects.filter(is_active=True)
    if services.exists():
        if y < 150:
            p.showPage()
            y = height - 60

        p.setFont("Helvetica-Bold", 16)
        p.drawString(50, y, "Experience / Services")
        y -= 25

        for s in services:
            p.setFont("Helvetica-Bold", 12)
            p.drawString(70, y, s.title)
            y -= 18

            p.setFont("Helvetica", 9)
            for line in wrap_text(s.description, 90):
                p.drawString(70, y, line)
                y -= 14
            y -= 10

    # ================= TIMELINE =================
    timeline = Timeline.objects.filter(is_active=True)
    if timeline.exists():
        if y < 150:
            p.showPage()
            y = height - 60

        p.setFont("Helvetica-Bold", 16)
        p.drawString(50, y, "Timeline")
        y -= 25

        for t in timeline:
            p.setFont("Helvetica-Bold", 11)
            p.drawString(70, y, f"{t.year} - {t.title}")
            y -= 18

            p.setFont("Helvetica", 9)
            for line in wrap_text(t.description, 90):
                p.drawString(70, y, line)
                y -= 14
            y -= 10

    # ================= PORTFOLIO =================
    portfolio_start = PortfolioPageStart.objects.first()
    portfolio_items = Portfoliopage.objects.all()

    if portfolio_start and portfolio_items.exists():
        if y < 170:
            p.showPage()
            y = height - 60

        p.setFont("Helvetica-Bold", 16)
        p.drawString(50, y, portfolio_start.titleh2)
        y -= 25

        p.setFont("Helvetica", 10)
        for line in wrap_text(portfolio_start.portdescription, 95):
            p.drawString(50, y, line)
            y -= 14
        y -= 10

        for item in portfolio_items:
            if y < 160:
                p.showPage()
                y = height - 60

            p.setFont("Helvetica-Bold", 12)
            p.drawString(70, y, item.titlecard)
            y -= 18

            if item.link:
                p.setFont("Helvetica", 9)
                p.drawString(70, y, item.link)
                y -= 14

            if item.imagecard:
                try:
                    p.drawImage(
                        item.imagecard.path,
                        width - 230,
                        y - 120,
                        width=120,
                        height=120
                    )
                except:
                    pass

            y -= 130

    # ================= SKILLS =================
    skills = SkillsSection.objects.filter(is_active=True)
    if skills.exists():
        if y < 150:
            p.showPage()
            y = height - 60

        p.setFont("Helvetica-Bold", 16)
        p.drawString(50, y, "Skills")
        y -= 25

        for s in skills:
            p.setFont("Helvetica-Bold", 11)
            p.drawString(70, y, f"{s.title} - {s.skillsfoiz}%")
            y -= 18

            p.setFont("Helvetica", 9)
            for line in wrap_text(s.descriptionskills, 90):
                p.drawString(70, y, line)
                y -= 14
            y -= 10

    # ================= CONTACT =================
    contact = ContactPage.objects.first()
    if contact:
        if y < 170:
            p.showPage()
            y = height - 60

        p.setFont("Helvetica-Bold", 16)
        p.drawString(50, y, contact.title)
        y -= 25

        p.setFont("Helvetica", 11)
        for line in wrap_text(contact.description, 95):
            p.drawString(50, y, line)
            y -= 14
        y -= 10

        # Location
        p.setFont("Helvetica-Bold", 12)
        p.drawString(50, y, contact.location_title)
        y -= 16
        p.setFont("Helvetica", 10)
        for line in wrap_text(contact.location_text, 90):
            p.drawString(50, y, line)
            y -= 14
        y -= 10

        # Phone
        p.setFont("Helvetica-Bold", 12)
        p.drawString(50, y, contact.phone_title)
        y -= 16
        p.setFont("Helvetica", 10)
        p.drawString(50, y, contact.phone_1)
        y -= 14
        if contact.phone_2:
            p.drawString(50, y, contact.phone_2)
            y -= 14
        y -= 10

        # Email
        p.setFont("Helvetica-Bold", 12)
        p.drawString(50, y, contact.email_title)
        y -= 16
        p.setFont("Helvetica", 10)
        p.drawString(50, y, contact.email_1)
        y -= 14
        if contact.email_2:
            p.drawString(50, y, contact.email_2)
            y -= 14
        y -= 10

    # ===== PDF YAKUN =====
    p.showPage()
    p.save()
    buffer.seek(0)

    response = HttpResponse(buffer, content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="Resume.pdf"'
    return response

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

