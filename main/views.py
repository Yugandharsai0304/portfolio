from django.shortcuts import render
from .models import *
# Create your views here.
def home(request):
    return render(request,'main/home.html')
def about(request):
    return render(request,'main/about.html')
def skills(request):
    return render(request,'main/skills.html')
def projects(request):
    details = Project.objects.all()
    for project in details:
        if project.technologies:
            project.tech_list = project.technologies.split(',')
    return render(request,'main/projects.html',{'details': details})
def contact(request):
    return render(request,'main/contact.html')