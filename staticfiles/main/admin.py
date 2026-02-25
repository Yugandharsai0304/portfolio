from django.contrib import admin
from .models import *
# Register your models here.

class projectAdmin(admin.ModelAdmin):
    list_display=['title','description','technologies','image','live_link','github_link']


admin.site.register(Project)