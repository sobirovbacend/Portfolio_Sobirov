from modeltranslation.translator import translator, TranslationOptions
from .models import *


class HomeTranslationOption(TranslationOptions):
    fields = ('hellow','title','creative','description')

translator.register(Home, HomeTranslationOption)


class AboutTranslationOption(TranslationOptions):
    fields = ('titledescpteg','titlename','description')

translator.register(About, AboutTranslationOption)


class ServiceTranslationOption(TranslationOptions):
    fields = ('title', 'description')

translator.register(Service, ServiceTranslationOption)



class TimelineTranslationOption(TranslationOptions):
    fields = ('title', 'description')

translator.register(Timeline, TimelineTranslationOption)



class SkillsSectionTranslationOption(TranslationOptions):
    fields = ('title', 'descriptionskills')

translator.register(SkillsSection, SkillsSectionTranslationOption)


class PortfolioCategoryTranslationOptions(TranslationOptions):
    fields = ('name',)  # qaysi fieldlarni tarjima qilmoqchi bo'lsangiz

translator.register(PortfolioCategory, PortfolioCategoryTranslationOptions)


class PortfoliopageTranslationOptions(TranslationOptions):
    fields = ('titlecard',)  # tarjima qilinadigan fieldlar

translator.register(Portfoliopage, PortfoliopageTranslationOptions)

class PortfolioPageStartTranslationOptions(TranslationOptions):
    fields = ('titleh2','portdescription')

translator.register(PortfolioPageStart, PortfolioPageStartTranslationOptions)


class ContactPageTranslationOptions(TranslationOptions):
    fields = ('title','description','location_title','email_title','phone_title','location_text')

translator.register(ContactPage, ContactPageTranslationOptions)

