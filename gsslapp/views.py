import logging
import smtplib

from django.conf import settings
from django.contrib import messages
from django.core.mail import BadHeaderError, send_mail
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST
from .models import Inquiry
from .forms import InquiryForm
from .models import ContactInformation

logger = logging.getLogger(__name__)


def home(request):    
    contact = ContactInformation.objects.first()
    return render(request, "home/index.html", {"contact": contact})


def gallery(request):
    return render(request, "gallery/gallery.html")


@require_POST
def send_inquiry(request):
    name = request.POST.get("name")
    phone = request.POST.get("phone")
    email = request.POST.get("email")
    service = request.POST.get("service")
    message = request.POST.get("message")
    
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        service = request.POST.get("service")
        message_text = request.POST.get("message")

    # Basic server-side validation
    if not all([name, phone, email, service, message_text]):
        messages.error(request, "Please fill in all required fields.")
        return redirect(request.META.get("HTTP_REFERER", "/"))

    # 1. Save to Database
    inquiry = Inquiry.objects.create(
        name=name,
        phone=phone,
        email=email,
        service=service,
        message=message_text,
    )
    print(f"send_inquiry called with name: {name}, phone: {phone}, email: {email}, service: {service}, message: {message}")
    subject = f"New Inquiry: {inquiry.get_service_display()} from {name}"
    try:
        sent_count = send_mail(
            subject= subject,
            message= name + "\n" + phone + "\n" + email + "\n" + service + "\n" + message,
            from_email="monirul89@gmail.com",
            recipient_list=["mo7rul@gmail.com", "monir7team@gmail.com",],
            fail_silently=False,
        )
        sent_count = send_mail(
            subject=f"Thank you, {name}!",
            message= f'Thank you, {name}! Your registration for {service} has been' + ' successfully submitted. We will contact you soon.',
            from_email="monirul89@gmail.com",
            recipient_list=[email],
            fail_silently=False,
        )
    except Exception as e:
        logger.exception("Failed to send GSSL website inquiry email.")
        messages.error(request, f"Error: {e}")
    else:
        if sent_count:
            messages.success(request, "Thank you. Your inquiry has been sent.")
        else:
            messages.error(request, "Email backend did not send the message.")

    return redirect(f"{reverse('home')}#contact")


# def send_inquiry(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         phone = request.POST.get("phone")
#         email = request.POST.get("email")
#         service = request.POST.get("service")
#         message_text = request.POST.get("message")

#     # Basic server-side validation
#     if not all([name, phone, email, service, message_text]):
#         messages.error(request, "Please fill in all required fields.")
#         return redirect(request.META.get("HTTP_REFERER", "/"))

#     # 1. Save to Database
#     inquiry = Inquiry.objects.create(
#         name=name,
#         phone=phone,
#         email=email,
#         service=service,
#         message=message_text,
#     )

#     # 2. Send Email Notification to Team
#     subject = f"New Inquiry: {inquiry.get_service_display()} from {name}"
#     email_body = (
#         f"You have received a new inquiry.\n\n"
#         f"Name: {name}\n"
#         f"Phone: {phone}\n"
#         f"Email: {email}\n"
#         f"Service: {inquiry.get_service_display()}\n\n"
#         f"Message:\n{message_text}"
#     )
#     try:
#         send_mail(
#             subject=subject,
#             message=email_body,
#             from_email=settings.DEFAULT_FROM_EMAIL,
#             recipient_list=[settings.ADMIN_EMAIL],  # Define this in settings.py
#             fail_silently=False,
#         )
#     except Exception:
#         # The inquiry was saved, so inform the user even if email delivery fails.
#         messages.success(
#             request,
#             "Your inquiry has been recorded. We will get back to you shortly.",
#         )
#     else:
#         messages.success(
#             request,
#             "Your inquiry has been successfully sent. We will contact you soon.",
#         )

#     return redirect(
#         request.META.get("HTTP_REFERER", "/")
#     )  # Redirect back to the form page

#     return redirect("/")