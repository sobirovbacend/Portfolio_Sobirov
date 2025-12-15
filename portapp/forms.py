from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User

from .models import *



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



class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [
            'icon_class',
            'title', 'title_uz', 'title_ru', 'title_en',
            'description', 'description_uz', 'description_ru', 'description_en','is_active'
        ]

        widgets = {
            'icon_class': forms.TextInput(attrs={'class': 'form-control'}),

            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'title_uz': forms.TextInput(attrs={'class': 'form-control'}),
            'title_ru': forms.TextInput(attrs={'class': 'form-control'}),
            'title_en': forms.TextInput(attrs={'class': 'form-control'}),

            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'description_uz': forms.Textarea(attrs={'class': 'form-control'}),
            'description_ru': forms.Textarea(attrs={'class': 'form-control'}),
            'description_en': forms.Textarea(attrs={'class': 'form-control'}),

            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class TimelineForm(forms.ModelForm):
    class Meta:
        model = Timeline
        fields = [
            'year',
            'title', 'title_uz', 'title_ru', 'title_en',
            'description', 'description_uz', 'description_ru', 'description_en', 'is_active'
        ]

        widgets = {
            'year': forms.TextInput(attrs={'class': 'form-control'}),

            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'title_uz': forms.TextInput(attrs={'class': 'form-control'}),
            'title_ru': forms.TextInput(attrs={'class': 'form-control'}),
            'title_en': forms.TextInput(attrs={'class': 'form-control'}),

            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'description_uz': forms.Textarea(attrs={'class': 'form-control'}),
            'description_ru': forms.Textarea(attrs={'class': 'form-control'}),
            'description_en': forms.Textarea(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class SkillsSectionForm(forms.ModelForm):
    class Meta:
        model = SkillsSection
        fields = [
            'title', 'title_uz', 'title_ru', 'title_en',
            'descriptionskills', 'descriptionskills_uz', 'descriptionskills_ru', 'descriptionskills_en',
            'skillsfoiz', 'is_active'
        ]

        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'title_uz': forms.TextInput(attrs={'class': 'form-control'}),
            'title_ru': forms.TextInput(attrs={'class': 'form-control'}),
            'title_en': forms.TextInput(attrs={'class': 'form-control'}),

            'descriptionskills': forms.Textarea(attrs={'class': 'form-control'}),
            'descriptionskills_uz': forms.Textarea(attrs={'class': 'form-control'}),
            'descriptionskills_ru': forms.Textarea(attrs={'class': 'form-control'}),
            'descriptionskills_en': forms.Textarea(attrs={'class': 'form-control'}),

            'skillsfoiz': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }






class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    subject = forms.CharField(max_length=200)
    message = forms.CharField(widget=forms.Textarea)



class UserLoginForm(AuthenticationForm):
    username = forms.CharField(label='login',widget=forms.TextInput(attrs={'class':'form-control'}))
    password = forms.CharField(label='password', widget=forms.PasswordInput(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ('username', 'password',)




# portoflio page
# PortfolioCategory Form
class PortfolioCategoryForm(forms.ModelForm):
    class Meta:
        model = PortfolioCategory
        fields = ['name_uz', 'name_ru', 'name_en']
        widgets = {
            'name_uz': forms.TextInput(attrs={'class':'form-control'}),
            'name_ru': forms.TextInput(attrs={'class':'form-control'}),
            'name_en': forms.TextInput(attrs={'class':'form-control'}),
        }


#  portfolio start Page Form
class PortfolioPageStartForm(forms.ModelForm):
    class Meta:
        model = PortfolioPageStart
        fields = ['titleh2_uz','titleh2_ru','titleh2_en','portdescription_uz','portdescription_ru','portdescription_en']
        widgets = {
            'titleh2_uz': forms.TextInput(attrs={'class':'form-control'}),
            'titleh2_ru': forms.TextInput(attrs={'class': 'form-control'}),
            'titleh2_en': forms.TextInput(attrs={'class': 'form-control'}),
            'portdescription_uz':forms.Textarea(attrs={'class':'form-control'}),
            'portdescription_ru': forms.Textarea(attrs={'class': 'form-control'}),
            'portdescription_en': forms.Textarea(attrs={'class': 'form-control'}),
        }



# Portfoliopage Form
class PortfoliopageForm(forms.ModelForm):
    class Meta:
        model = Portfoliopage
        fields = ['category','imagecard','titlecard_uz', 'titlecard_ru', 'titlecard_en','link']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-control'}),
            'titlecard_uz': forms.TextInput(attrs={'class':'form-control'}),
            'titlecard_ru': forms.TextInput(attrs={'class':'form-control'}),
            'titlecard_en': forms.TextInput(attrs={'class':'form-control'}),
            'link': forms.URLInput(attrs={'class': 'form-control'}),
            'imagecard': forms.ClearableFileInput(attrs={'class': 'form-control'}),

        }





class ContactPageForm(forms.ModelForm):
    class Meta:
        model = ContactPage
        fields = [
            # TITLE
            'title', 'title_uz', 'title_ru', 'title_en',

            # DESCRIPTION
            'description', 'description_uz', 'description_ru', 'description_en',

            # LOCATION
            'location_title', 'location_title_uz', 'location_title_ru', 'location_title_en',
            'location_text', 'location_text_uz', 'location_text_ru', 'location_text_en',

            # PHONE
            'phone_title', 'phone_title_uz', 'phone_title_ru', 'phone_title_en',
            'phone_1', 'phone_2',

            # EMAIL
            'email_title', 'email_title_uz', 'email_title_ru', 'email_title_en',
            'email_1', 'email_2',
        ]

        widgets = {
            # TITLE
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
            'title_uz': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title [uz]'}),
            'title_ru': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title [ru]'}),
            'title_en': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title [en]'}),

            # DESCRIPTION
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description'}),
            'description_uz': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description [uz]'}),
            'description_ru': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description [ru]'}),
            'description_en': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description [en]'}),

            # LOCATION
            'location_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter location title'}),
            'location_title_uz': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter location title [uz]'}),
            'location_title_ru': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter location title [ru]'}),
            'location_title_en': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter location title [en]'}),

            'location_text': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter location text'}),
            'location_text_uz': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter location text [uz]'}),
            'location_text_ru': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter location text [ru]'}),
            'location_text_en': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter location text [en]'}),

            # PHONE
            'phone_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone title'}),
            'phone_title_uz': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone title [uz]'}),
            'phone_title_ru': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone title [ru]'}),
            'phone_title_en': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone title [en]'}),

            'phone_1': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+998 xx xxx xx xx'}),
            'phone_2': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+998 xx xxx xx xx'}),

            # EMAIL
            'email_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter email title'}),
            'email_title_uz': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter email title [uz]'}),
            'email_title_ru': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter email title [ru]'}),
            'email_title_en': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter email title [en]'}),

            'email_1': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.com'}),
            'email_2': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.com'}),
        }
