from django.urls import path
from .views import controleform1, controleform2, controleform3

urlpatterns = [
    path("form1/",view= controleform1, name="form1"),
    path("form2/", controleform2, name="form2"),
    path("form3/", controleform3, name="form3"), 

]
