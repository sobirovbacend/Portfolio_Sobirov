from django.db import models
from django.contrib.auth.models import User

class Home(models.Model):
    hellow = models.CharField(max_length=30)
    title = models.CharField(max_length=50)
    creative = models.CharField(max_length=50)
    description = models.TextField()
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/')


    def __str__(self):
        return self.title


class About(models.Model):
    titledescpteg = models.TextField()
    titlename = models.CharField(max_length=100)
    description = models.TextField()
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/')


    def __str__(self):
        return self.titlename


class AboutTarix(models.Model):
    year = models.IntegerField()
    title = models.CharField(max_length=50)
    description = models.CharField(70)


    def __str__(self):
        return self.title


class AboutSkills(models.Model):
    description = models.TextField()
    sktitle = models.CharField(max_length=30)
    skdesc = models.CharField(max_length=60)
    skillfoiz = models.IntegerField()


    def __str__(self):
        return self.sktitle

