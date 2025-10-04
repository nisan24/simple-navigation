from django import forms
from django.core import validators

CHOICES = [
    ("S", "Small"),
    ("M", "Medium"),
    ("L", "Large")
]
MEAL = [
    ("P", "Pepperoni"),
    ("M", "Mashroom"),
    ("B", "Beef"), 
]

def len_check(value):
    if len(value) < 10:
        raise forms.ValidationError("Enter a value at least 10 characters.")

class Contact_form(forms.Form):
    name = forms.CharField(label="User Name", help_text="Total length must be within 70 characters.", required=False, disabled=False, widget=forms.Textarea(attrs={'id': 'text_aria', 'class': 'class1', "placeholder":"Enter your name. "}), validators=[validators.MinLengthValidator(8, message= "Enter a name with at least 8 character."), validators.MaxLengthValidator(70, message="Enter a name with maximum 70 character.")])
    email = forms.EmailField(label="User Email ", validators=[validators.EmailValidator(message="Enter a valid Email")])
    # age = forms.IntegerField()
    age = forms.IntegerField(widget=forms.NumberInput, validators=[validators.MaxValueValidator(55, message="age must be maximum 55"), validators.MinValueValidator(18, message="age must be at least 18")])
    weight = forms.FloatField()
    balance = forms.DecimalField()
    birthdate = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    time = forms.DateTimeField(widget=forms.DateInput(attrs={'type': 'datetime-local'}))
    check = forms.BooleanField()
    size = forms.ChoiceField(choices=CHOICES, widget=forms.RadioSelect)
    pizza = forms.MultipleChoiceField(choices=MEAL, widget=forms.CheckboxSelectMultiple)
    text_aria = forms.CharField(widget=forms.Textarea)
    file = forms.FileField(validators=[validators.FileExtensionValidator(allowed_extensions=['pdf'], message="File extension must be ended with .pdf")])
    
    # def clean_name(self):
    #     data = self.cleaned_data["name"]
    #     if len(data) < 7:
    #         raise forms.ValidationError("Enter a name with at least 7 character")
        
    #     return data
    
    # def clean_email(self):
    #     val_email = self.clean_email['email']
    #     if '.com' not in val_email:
    #         raise forms.ValidationError("Your email must contain .com")
        
    #     return val_email
    
    
    # def clean(self):
    #     clean_data = super().clean()
        
    #     Val_name = clean_data['name']
    #     val_email = clean_data['email']
        
    #     if len(Val_name) < 7:
    #         raise forms.ValidationError("Enter a name with at least 7 character")
    
        
    #     if '.com' not in val_email:
    #         raise forms.ValidationError("Your email must contain .com")
        

        
    

class PasswordValidationProject(forms.Form):
    name = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_pass = forms.CharField(widget=forms.PasswordInput)
    