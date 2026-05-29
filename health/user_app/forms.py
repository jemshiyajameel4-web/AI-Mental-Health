from django import forms
from sentio.models import TblLogin, TblPatient
import re

# =======================
# VALIDATORS
# =======================

def validate_name(value):
    if not re.match(r'^[A-Za-z ]+$', value):
        raise forms.ValidationError("Only alphabets and spaces are allowed")

def validate_phone(value):
    if not re.match(r'^[6-9]\d{9}$', value):
        raise forms.ValidationError("Enter a valid 10-digit Indian mobile number")

# =======================
# EDIT PROFILE FORM
# =======================

class EditProfileForm(forms.ModelForm):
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
        # Optional: Add Bootstrap classes for styling
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

# =======================
# CHANGE PASSWORD FORM
# =======================

class ChangePasswordForm(forms.Form):
    old_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    new_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        super().__init__(*args, **kwargs)

    def clean_old_password(self):
        old_password = self.cleaned_data.get('old_password')
        login_id = self.request.session.get('login_id')
        
        try:
            login_obj = TblLogin.objects.get(id=login_id)
            # Note: Using plain text comparison as per current project setup
            if login_obj.password != old_password:
                raise forms.ValidationError("Old password is incorrect.")
        except TblLogin.DoesNotExist:
            raise forms.ValidationError("User not found.")
        
        return old_password

    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get("new_password")
        confirm_password = cleaned_data.get("confirm_password")

        if new_password and confirm_password and new_password != confirm_password:
            raise forms.ValidationError("New passwords do not match.")