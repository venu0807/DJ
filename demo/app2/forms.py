from django import forms
from .models import Employee



class YourForm(forms.Form):
    name = forms.CharField(max_length = 50)
    age = forms.IntegerField()
    email = forms.EmailField()



class YourModelForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'