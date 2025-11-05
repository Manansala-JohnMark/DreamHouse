from django.shortcuts import render
from django.views.generic import TemplateView

class HomePageView(TemplateView):
    template_name='tahanan/pintuan.html'

class BintanaPageView(TemplateView):
    template_name='tahanan/bintana.html'
