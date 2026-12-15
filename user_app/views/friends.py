from django.views.generic import *
from django.contrib.auth.mixins import LoginRequiredMixin
from ..forms import *
from django.http import JsonResponse, HttpRequest
from ..utils.get_friend_sections import *
from django.core.paginator import Paginator
from django.template.loader import render_to_string
from django.urls import reverse_lazy 
from django.shortcuts import redirect
from ..utils.friend_actions import *
# Create your views here.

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

class GetFriendSectionView(LoginRequiredMixin, View):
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

class FriendActionView(LoginRequiredMixin, FormView):
    form_class = FriendActionForm
    http_method_names = ["post"]
    success_url = reverse_lazy('friends')

    def form_valid(self, form: FriendActionForm):
        user = form.cleaned_data.get("id")
        if user == self.request.user:
            return redirect(self.success_url)

        type = form.cleaned_data.get("type")
        if type == "add":
            add_friend_request(self.request.user, user)
        elif type == "accept":
            accept_friend_request(self.request.user, user)
        elif type in ["reject", "remove"]:
            delete_friendship(self.request.user, user)
        elif type == "ignore":
            ignore_recommendation(self.request.user, user)
        
        return redirect(self.success_url)
    