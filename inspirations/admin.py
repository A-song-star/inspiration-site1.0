
# Register your models here.
from django.contrib import admin
from .models import Inspiration

@admin.register(Inspiration)
class InspirationAdmin(admin.ModelAdmin):
    list_display = ('title', 'source', 'created_at')
    search_fields = ('title', 'source')
    list_filter = ('source',)