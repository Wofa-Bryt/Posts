from django.shortcuts import render
from .models import posts
from django.views.generic import TemplateView,ListView

class Home(ListView):
    model = posts
    template_name = 'home.html'
    context_object_name = 'posts_list'
# Create your views here.
