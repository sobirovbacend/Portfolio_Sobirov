from modeltranslation.translator import translator, TranslationOptions
from .models import Home,About


class HomeTranslationOption(TranslationOptions):
    fields = ('hellow','title','creative','description')

translator.register(Home, HomeTranslationOption)


class AboutTranslationOption(TranslationOptions):
    fields = ('titledescpteg','titlename','description')

translator.register(About, AboutTranslationOption)

