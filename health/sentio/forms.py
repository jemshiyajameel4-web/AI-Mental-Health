from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Submit
from .models import TblDoctor, TblPatient, TblLogin
import re


# =======================
# COMMON VALIDATORS
# =======================

def validate_name(value):
    if not re.match(r'^[A-Za-z ]+$', value):
        raise forms.ValidationError("Only alphabets and spaces are allowed")

def validate_phone(value):
    if not re.match(r'^[6-9]\d{9}$', value):
        raise forms.ValidationError("Enter a valid 10-digit Indian mobile number")


# =======================
# PATIENT REGISTRATION FORM
# =======================

class PatientRegistrationForm(forms.ModelForm):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    first_name = forms.CharField(validators=[validate_name])
    last_name = forms.CharField(validators=[validate_name])
    contact_no = forms.CharField(validators=[validate_phone])
    emergency_contact = forms.CharField(validators=[validate_phone])

    class Meta:
        model = TblPatient
        fields = [
            'first_name',
            'last_name',
            'contact_no',
            'emergency_contact',
            'age',
            'gender'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            'email',
            Row(
                Column('password', css_class='col-md-6'),
                Column('confirm_password', css_class='col-md-6'),
            ),
            Row(
                Column('first_name', css_class='col-md-6'),
                Column('last_name', css_class='col-md-6'),
            ),
            Row(
                Column('contact_no', css_class='col-md-6'),
                Column('emergency_contact', css_class='col-md-6'),
            ),
            Row(
                Column('age', css_class='col-md-6'),
                Column('gender', css_class='col-md-6'),
            ),
            Submit('submit', 'Register', css_class='btn btn-primary')
        )

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if TblLogin.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already exists")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match")


# =======================
# DOCTOR REGISTRATION FORM
# =======================

class DoctorRegistrationForm(forms.ModelForm):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    first_name = forms.CharField(validators=[validate_name])
    last_name = forms.CharField(validators=[validate_name])
    contact_no = forms.CharField(validators=[validate_phone])

    class Meta:
        model = TblDoctor
        fields = [
            'first_name',
            'last_name',
            'contact_no',
            'specialization',
            'experience'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            'email',
            Row(
                Column('password', css_class='col-md-6'),
                Column('confirm_password', css_class='col-md-6'),
            ),
            Row(
                Column('first_name', css_class='col-md-6'),
                Column('last_name', css_class='col-md-6'),
            ),
            'contact_no',
            'specialization',
            'experience',
            Submit('submit', 'Register as Doctor', css_class='btn btn-success')
        )

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if TblLogin.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already exists")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match")


# =======================
# LOGIN FORM
# =======================

class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            'email',
            'password',
            Submit('submit', 'Login', css_class='btn btn-dark')
        )
