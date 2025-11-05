from django import forms
from .models import Contact   # ✅ correct relative import

class ContactForm2(forms.Form):
    firstname = forms.CharField(max_length=100, label="Prénom")
    lastname  = forms.CharField(max_length=100, label="Nom")
    email     = forms.EmailField(label="Email")
    message   = forms.CharField(widget=forms.Textarea, label="Message")

class ContactForm3(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["firstname", "lastname", "email", "message"]
