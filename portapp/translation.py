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
