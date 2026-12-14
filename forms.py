from django import forms
from .models import ContactMessage
class ContactForm(forms.ModelForm):
    class Meta:
        model=ContactMessage
        fields=["name","email","subject","message"]
        widgets={"name":forms.TextInput(attrs={"class":"field","placeholder":"आपका नाम"}),"email":forms.EmailInput(attrs={"class":"field","placeholder":"ईमेल"}),"subject":forms.TextInput(attrs={"class":"field","placeholder":"विषय"}),"message":forms.Textarea(attrs={"class":"field","rows":5,"placeholder":"अपना संदेश लिखें"})}
