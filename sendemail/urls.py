from django.urls import path
from .views import email_view

urlpatterns = [
    path("email/", email_view, name="send_email"),
]
