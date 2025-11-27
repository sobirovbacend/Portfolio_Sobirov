from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User

from .models import Home,About


# class HomeForm(forms.ModelForm):
#     class Meta:
#         model = Home
#         fields = ['hellow','title','creative','description','photo']
#         widgets = {
#         'hellow': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter hellow'}),
#         'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
#         'creative': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter creative'}),
#         'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description'}),
#         'photo' : forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
#         }


# class AboutForm(forms.ModelForm):
#     class Meta:
#         model = About
#         fields = ['titledescpteg','titlename','description','photo']
#         widgets = {
#         'titledescpteg': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'about bosh sahifa sharh p'}),
#         'titlename': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'about title h2'}),
#         'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'about Malumot'}),
#         'photo' : forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
#
#         }


class HomeForm(forms.ModelForm):
    class Meta:
        model = Home
        fields = [
            'hellow', 'hellow_uz', 'hellow_ru', 'hellow_en',
            'title', 'title_uz', 'title_ru', 'title_en',
            'creative', 'creative_uz', 'creative_ru', 'creative_en',
            'description', 'description_uz', 'description_ru', 'description_en',
            'photo'
        ]
        widgets = {
            'hellow': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter hellow'}),
            'hellow_uz': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter hellow [uz]'}),
            'hellow_ru': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter hellow [ru]'}),
            'hellow_en': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter hellow [en]'}),

            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
            'title_uz': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title [uz]'}),
            'title_ru': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title [ru]'}),
            'title_en': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title [en]'}),

            'creative': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter creative'}),
            'creative_uz': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter creative [uz]'}),
            'creative_ru': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter creative [ru]'}),
            'creative_en': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter creative [en]'}),

            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description'}),
            'description_uz': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description [uz]'}),
            'description_ru': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description [ru]'}),
            'description_en': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description [en]'}),

            'photo' : forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
        }








class AboutForm(forms.ModelForm):
    class Meta:
        model = About
        fields = [
            'titledescpteg', 'titledescpteg_uz', 'titledescpteg_ru', 'titledescpteg_en',
            'titlename', 'titlename_uz', 'titlename_ru', 'titlename_en',
            'description', 'description_uz', 'description_ru', 'description_en',
            'photo'
        ]

        widgets = {
            'titledescpteg': forms.Textarea(attrs={'class': 'form-control'}),
            'titledescpteg_uz': forms.Textarea(attrs={'class': 'form-control'}),
            'titledescpteg_ru': forms.Textarea(attrs={'class': 'form-control'}),
            'titledescpteg_en': forms.Textarea(attrs={'class': 'form-control'}),

            'titlename': forms.TextInput(attrs={'class': 'form-control'}),
            'titlename_uz': forms.TextInput(attrs={'class': 'form-control'}),
            'titlename_ru': forms.TextInput(attrs={'class': 'form-control'}),
            'titlename_en': forms.TextInput(attrs={'class': 'form-control'}),

            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'description_uz': forms.Textarea(attrs={'class': 'form-control'}),
            'description_ru': forms.Textarea(attrs={'class': 'form-control'}),
            'description_en': forms.Textarea(attrs={'class': 'form-control'}),

            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }



















class UserLoginForm(AuthenticationForm):
    username = forms.CharField(label='login',widget=forms.TextInput(attrs={'class':'form-control'}))
    password = forms.CharField(label='password', widget=forms.PasswordInput(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ('username', 'password',)