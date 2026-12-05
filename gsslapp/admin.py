from django.contrib import admin
from .models import ContactInformation, Inquiry

admin.site.site_header = "Login"
admin.site.site_title = "Login"

@admin.register(ContactInformation)
class ContactInformationAdmin(admin.ModelAdmin):
    list_display = ("phone_display", "email", "website_display")


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "service", "created_at")
    list_filter = ("service", "created_at")
    search_fields = ("name", "phone", "email", "message")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)