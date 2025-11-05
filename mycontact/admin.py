from django.contrib import admin


from .models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("firstname", "lastname", "email")
    search_fields = ("firstname", "lastname", "email")
