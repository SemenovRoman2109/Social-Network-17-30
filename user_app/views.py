from django.views.generic import *
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login
from .models import VerifyCode
from django.conf import settings
from django.core.mail import send_mail
from .forms import *
from django.http import JsonResponse, HttpRequest
from .utils.get_friend_sections import *
from django.core.paginator import Paginator
from django.template.loader import render_to_string
# Create your views here.

class RegistrationView(CreateView):
    form_class = RegisterForm
    http_method_names = ["post"]
    
    def form_valid(self, form):
        user = form.save(commit=False)
        user.is_active = False
        user.save()
        
        verify_code = VerifyCode.objects.create(code = 0, user = user)
        verify_code.generate_code()
        print(user.email)
        send_mail(
            subject="Verify code", 
            message=f"Your code: {verify_code.code}",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[user.email],
            fail_silently=True
        )
        self.request.session["email"] = user.email
        
        return JsonResponse({"success": True, "email": user.email})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})
    
        # return JsonResponse({"success": True}) - на сервері повертає відповідь для js
        # імпортувати з django.http
    
class CustomLoginView(LoginView):
    form_class = LoginForm
    http_method_names = ["post"]
    
    def form_valid(self, form):
        user = form.get_user()
        
        if not user.is_active:
            form.add_error("general", "Користувач не активний, пiдтвердiть пошту")
            return self.form_invalid(form)
        login(request = self.request, user=user)
        return JsonResponse({"success": True})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})
    
class VerifyCodeView(FormView):
    form_class = VerifyCodeForm
    http_method_names = ["post"]

    def form_valid(self, form: VerifyCodeForm):
        code = form.cleaned_data.get("code")
        verify_code = VerifyCode.objects.filter(code = code).first()
        
        if verify_code and verify_code.is_valid():
            verify_code.user.is_active = True
            verify_code.user.save()
            self.request.session.pop("email")
            verify_code.delete()
            return JsonResponse({"success": True})
        else:
            form.add_error("code", "Такого коду не існує, або його час вичерапно.")
            return self.form_invalid(form)
        
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})

class AuthView(TemplateView):
    template_name = "user_app/auth.html"

    def get_context_data(self, **kwargs):
        email= self.request.session.get('email')
        current_form = 'register'
        if email:
            user = User.objects.filter(email = email).first()
            if user and not user.is_active:
                current_form = 'verify_code'
            else:
                self.request.session.pop("email")
        # В django для збереження даних у користувача використовується сесія (авторизація не обов'язкова) 
        # self.request.session - словник сесії (.get - щоб отримати .pop - щоб видалити)
        
        context = {
            "register_form": RegisterForm(),
            "login_form": LoginForm(),
            "verify_code_form": VerifyCodeForm(),
            "current_form": current_form,
            "email": email
        }
        return context
        
class FirstEntryView(LoginRequiredMixin, FormView):
    form_class = FirstEntryForm
    http_method_names = ["post"]
    
    def form_valid(self, form: FirstEntryForm):
        user : User = self.request.user
        user.username = form.cleaned_data.get("username")
        user.profile.pseudonym = form.cleaned_data.get("pseudonym")
        user.save()
        user.profile.save()
        return JsonResponse({"success": True})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})
    
# Щоб на сторінку могли увійти тільки авторизовані користувачі -> успадкувати LoginRequiredMixin
# В settings.py потрібно вказати посилання на сторінку login -> LOGIN_URL 
# from django.contrib.auth.mixins import LoginRequiredMixin

class FriendsView(LoginRequiredMixin, TemplateView):
    template_name = "user_app/friends.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["sections"] = {
            "requests": {"title": "Запити", "users": get_friend_requests(self.request.user)[:6]},
            'recommendations': {"title": "Рекомендації", "users": get_friend_recommendations(self.request.user)[:6]},
            "friends": {"title": "Друзі", "users": get_friends(self.request.user)[:6]},
            
        }
        return context

class GetFriendSectionView(View):
    paginate_by = 5

    def get(self, request: HttpRequest):
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            page_number = request.GET.get("page", 1)
            section_name = request.GET.get("section", 1)

            users = []
            if section_name == "requests":
                users = get_friend_requests(request.user)
            elif section_name == "recommendations":
                users = get_friend_recommendations(request.user)
            elif section_name == "friends":
                users = get_friends(request.user)
            else:
                return JsonResponse({"success": False, "has_next": False})

            paginator = Paginator(users, self.paginate_by)

            if int(page_number) > paginator.num_pages:
                return JsonResponse({"success": False, "has_next": False})

            friends_list = paginator.get_page(page_number)
            
            html = render_to_string(
                template_name = "user_app/particles/friends/card.html",
                context = {"users": friends_list, "section": section_name},
                request = request
            )

            return JsonResponse({"success": True, "html": html, "has_next": friends_list.has_next()})
        
        return JsonResponse({"success": False, "has_next": False})