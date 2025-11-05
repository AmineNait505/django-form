# sendemail/views.py
from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm

def email_view(request):
    sent = False
    error = None

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name    = form.cleaned_data["name"]
            email   = form.cleaned_data["email"]      # recipient (entered by user)
            subject = form.cleaned_data["subject"]
            message = form.cleaned_data["message"]

            full_message = f"De: {name} <{email}>\n\n{message}"

            try:
                send_mail(
                    subject=subject,
                    message=full_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,  # your Brevo verified sender
                    recipient_list=[email],                  # <-- MUST be a list
                    fail_silently=False,
                )
                sent = True
                form = ContactForm() 
            except Exception as e:

                error = e.__str__()
    else:
        form = ContactForm()

    return render(request, "email.html", {"form": form, "sent": sent, "error": error})
