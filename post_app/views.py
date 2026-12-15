from django.shortcuts import render
from django.views.generic import TemplateView, CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import PostForm
from django.http import JsonResponse
from .models import Tag, Post
from django.core.paginator import Paginator
from django.template.loader import render_to_string
from user_app.models import User
from user_app.utils.get_friend_sections import get_friend_status

# Create your views here.

class CreatePostView(LoginRequiredMixin, CreateView):
    form_class = PostForm
    http_method_names = ["post"]
    template_name = "post_app/create_post.html"
    
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['author'] = self.request.user
        return kwargs
    
    def form_valid(self, form: PostForm):
        form.save()
        return JsonResponse({"success": True})
    
    def form_invalid(self, form: PostForm):
        return JsonResponse({"success": False, "errors": form.errors})

class PostView(LoginRequiredMixin, ListView):
    template_name = 'post_app/posts.html'
    model = Post
    context_object_name = "posts"
    paginate_by = 10
    
    def get_context_data(self):
        context = super().get_context_data()
        context['tags'] = Tag.objects.all()[:10]
        return context
    
    def get(self, request, *args, **kwargs):
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            page_number = request.GET.get("page", 1)
            posts = self.get_queryset()
            paginator = Paginator(posts, self.paginate_by)

            if int(page_number) > paginator.num_pages:
                return JsonResponse({"success": False})
            
            post_list = paginator.get_page(page_number)
            html = render_to_string(template_name = "post_app/post_list.html", context={"posts": post_list}, request = request)

            return JsonResponse({
                "success": True,
                "html": html
            })

        return super().get(request, *args, **kwargs)
        

class ProfileView(PostView):
    template_name = "post_app/profile.html"
    
    def get_queryset(self):
        author = User.objects.filter(id = self.kwargs.get('profile_id')).first()
        return Post.objects.filter(author=author).order_by("id")

    def get_context_data(self):
        context =  super().get_context_data()
        author = User.objects.filter(id = self.kwargs.get('profile_id')).first()
        context["profile"] = author
        context["friend_status"] = get_friend_status(self.request.user, author)
        return context

# Щоб створити пагінацію в django (розділити об'єкти на сторінки):
# paginator = Paginator(об'єкти, кількість_на_сторінці)
# from django.core.paginator import Paginator

# paginator.num_pages - загальна кількість сторінок
# paginator.get_page(номер) - отримує список об'єктів з вказаної сторінки 

# Щоб з серверу на кліент відправити html розмітку, її потрібно завантажити у вигляді рядка:
# html = render_to_string("шлях_до_html", context, request)
# from django.template.loader import render_to_string
