from django import forms

class UserForms(forms.Form):
    num1=forms.CharField(label="Value 1")
    num2=forms.CharField(label="Value 2")
    num3=forms.CharField(label="Value 3",required=False,widget=forms.Textarea(attrs={'class':"form-control"}))