from django import forms
from user_app.models import User
from profile_app.models import Profile
from django.utils import timezone

class ProfileImageForm(forms.Form):
    avatar = forms.ImageField(required=False)
    username = forms.CharField(max_length=255, required=True)

        
class MainInfoForm(forms.ModelForm):
    birth_date = forms.DateField()
    
    class Meta:
        model = User
        fields = ["first_name", "last_name"]
        

    def clean_birth_date(self):
        birth_date = self.cleaned_data.get("birth_date")

        if birth_date >= timezone.now().date():
            raise forms.ValidationError("Пожалуйста, введите корректную дату рождения")
        
        return birth_date

# class PasswordsForm(forms.Form):
#     old_password = forms.CharField(max_length = 32)
#     new_password = forms.CharField(max_length = 32)
#     confirm_password = forms.CharField(max_length = 32)

#     def clean(self):
#         cleaned_data = super().clean()

#         old = cleaned_data.get("old_password")
#         new = cleaned_data.get("new_password")
#         confirm = cleaned_data.get("confirm_password")

#         if new != confirm:
#             raise forms.ValidationError("Пароли не совпадают")

#         # if User.check_password()

#         return cleaned_data
    
class SignatureForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["signature", "pseudonym", "is_image_signature", "is_text_signature"]