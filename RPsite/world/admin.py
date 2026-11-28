from django.contrib import admin
from .models import Kingdom, KingdomStat

class KingdomStatInline(admin.TabularInline):
    model = KingdomStat
    extra = 3  # Сколько пустых строк для заполнения показывать сразу

@admin.register(Kingdom)
class KingdomAdmin(admin.ModelAdmin):
    list_display = ('name', 'ruler_title', 'owner')
    inlines = [KingdomStatInline]  # Встраиваем таблицу прямо в страницу государства
