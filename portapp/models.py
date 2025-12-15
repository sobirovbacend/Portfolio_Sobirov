from django.db import models
from django.contrib.auth.models import User

class Home(models.Model):
    hellow = models.CharField(max_length=30)
    title = models.CharField(max_length=50)
    creative = models.CharField(max_length=50)
    description = models.TextField()
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/')
    updated_at = models.DateTimeField(auto_now=True, verbose_name="O'zgartirilgan")

    def __str__(self):
        return self.title


class About(models.Model):
    titledescpteg = models.TextField()
    titlename = models.CharField(max_length=100)
    description = models.TextField()
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/')


    def __str__(self):
        return self.titlename

    class Meta:
        verbose_name = "Home"
        verbose_name_plural = "Home"



class Service(models.Model):
    """Xizmatlar/Tajriba - Telemaster, Sarkor Telecom, Najot Ta'lim"""
    icon_class = models.CharField(max_length=100, blank=True, verbose_name="Icon class", help_text="fas fa-wrench")
    title = models.CharField(max_length=100, verbose_name="Nomi", help_text="Telemaster...")
    description = models.TextField(verbose_name="Tavsif", help_text="Maishiy texnika...")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Xizmat"
        verbose_name_plural = "Xizmatlar"

    def __str__(self):
        return self.title


class Timeline(models.Model):
    """Timeline hodisalari - 2022, 2025-07, 2025-06, 2025-10"""
    year = models.CharField(max_length=20, verbose_name="Yil", help_text="2022, 2025-07...")
    title = models.CharField(max_length=200, verbose_name="Sarlavha", help_text="Hunarni Boshlaganman...")
    description = models.TextField(verbose_name="Tavsif")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Timeline"
        verbose_name_plural = "Timeline"

    def __str__(self):
        return self.title



class SkillsSection(models.Model):
    """Skills section - "Skills" va tavsif"""
    title = models.CharField(max_length=100, default="Skills", verbose_name="Sarlavha")
    descriptionskills = models.TextField(verbose_name="Tavsif", help_text="Ko'nikma haqida qisqacha")
    skillsfoiz  = models.IntegerField(verbose_name="0 dan 100 gacha necha foiz bilish skilsni")
    is_active = models.BooleanField(default=True, verbose_name="Faol")


    class Meta:
        verbose_name = "Skills Bo'limi"
        verbose_name_plural = "Skills Bo'limi"

    def __str__(self):
        return self.title

class PortfolioPageStart(models.Model):
    titleh2 = models.CharField(max_length=50, default="Portfolio", verbose_name="Portfolio page h2 title")
    portdescription = models.TextField(verbose_name="bu p teg malumot uchun portfolio page boshi")


    def __str__(self):
        return self.titleh2

class PortfolioCategory(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Portfoliopage(models.Model):
    category = models.ForeignKey(PortfolioCategory, on_delete=models.CASCADE)
    imagecard = models.ImageField(upload_to='cardportfolio/')
    titlecard = models.CharField(max_length=30, default=    'cardtitle', verbose_name='card title description')
    link = models.URLField(max_length=300, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titlecard


# Contact Page
class ContactPage(models.Model):
    title = models.CharField(max_length=100, default="Contact")
    description = models.TextField()

    location_title = models.CharField(max_length=100, default="Our Location")
    location_text = models.CharField(max_length=200)

    phone_title = models.CharField(max_length=100, default="Phone Number")
    phone_1 = models.CharField(max_length=50)
    phone_2 = models.CharField(max_length=50, blank=True)

    email_title = models.CharField(max_length=100, default="Email Address")
    email_1 = models.EmailField()
    email_2 = models.EmailField(blank=True)

    def __str__(self):
        return self.title


