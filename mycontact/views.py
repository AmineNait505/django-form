from django.shortcuts import render
from .models import Contact
from .forms import ContactForm2,ContactForm3

def controleform1(request):
    success = False
    if request.method == "POST":
        firstname = request.POST.get("firstname")
        lastname = request.POST.get("lastname")
        email = request.POST.get("email")
        message = request.POST.get("message")

        if firstname and lastname and email and message:
            Contact.objects.create(
                firstname=firstname,
                lastname=lastname,
                email=email,
                message=message
            )
            success = True

    return render(request, "myform1.html", {"success": success})
def controleform2(request):
    if request.method == "POST":
        form = ContactForm2(request.POST)
        if form.is_valid():
            Contact.objects.create(
                firstname=form.cleaned_data["firstname"],
                lastname=form.cleaned_data["lastname"],
                email=form.cleaned_data["email"],
                message=form.cleaned_data["message"],
            )
            return render(request, "myform2.html", {"form": ContactForm2(), "success": True})
    else:
        form = ContactForm2()

    return render(request, "myform2.html", {"form": form})

def controleform3(request):
    if request.method == "POST":
        form = ContactForm3(request.POST)
        if form.is_valid():
            form.save() 
            return render(request, "myform3.html", {"form": ContactForm3(), "success": True})
    else:
        form = ContactForm3()
    return render(request, "myform3.html", {"form": form})