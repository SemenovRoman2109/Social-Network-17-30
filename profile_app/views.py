from django.shortcuts import render
from django.views.generic import TemplateView, FormView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import MainInfoForm, ProfileImageForm, SignatureForm
from django.http import JsonResponse
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.views import PasswordChangeView
from .models import Profile
# Create your views here

class SettingsView(LoginRequiredMixin, TemplateView):
    template_name = "profile_app/settings.html"


class UpdateProfileImageView(LoginRequiredMixin, FormView):
    form_class = ProfileImageForm
    http_method_names = ["post"]
    
    def form_valid(self, form: ProfileImageForm):
        user = self.request.user
        user.username = form.cleaned_data["username"]
        user.save()
        avatar = form.cleaned_data["avatar"]
        if avatar:
            user.profile.avatar = avatar
            user.profile.save()
        return JsonResponse({"success": True})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})

class UpdateProfilePasswordView(LoginRequiredMixin, PasswordChangeView):
    template_name = "profile_app/particles/profile_password.html"
    http_method_names = ["post"]
    
    def form_valid(self, form):
        form.save()
        update_session_auth_hash(self.request, form.user)
        return JsonResponse({"success": True})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})
    
class UpdateProfileSignatureView(LoginRequiredMixin, FormView):
    form_class = SignatureForm
    http_method_names = ["post"]
    
    def form_valid(self, form: SignatureForm):
        profile : Profile = self.request.user.profile
        profile.signature = form.cleaned_data["signature"]
        profile.pseudonym = form.cleaned_data["pseudonym"]
        profile.is_image_signature = form.cleaned_data["is_image_signature"]
        profile.is_text_signature = form.cleaned_data["is_text_signature"]
        profile.save()
        
        return JsonResponse({"success": True})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})

class UpdateProfileMainInfoView(LoginRequiredMixin, FormView):
    form_class = MainInfoForm
    http_method_names = ["post"]
    
    def form_valid(self, form: MainInfoForm):
        user = self.request.user
        user.first_name = form.cleaned_data["first_name"]
        user.last_name = form.cleaned_data["last_name"]
        user.save()
        profile : Profile = user.profile
        profile.birth_date = form.cleaned_data["birth_date"]
        profile.save()
        
        return JsonResponse({"success": True})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})
