from django.contrib import admin
from .models import Phon

@admin.register(Phon)
class PhonAdmin(admin.ModelAdmin):
    list_display = ('title', 'price')
