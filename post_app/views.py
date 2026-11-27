from django.shortcuts import render
from django.views.generic import TemplateView, CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import PostForm
from django.http import JsonResponse
from .models import Tag, Post
from django.core.paginator import Paginator
from django.template.loader import render_to_string


# Create your views here.
class PostView(LoginRequiredMixin,TemplateView):
    template_name = 'post_app/posts.html'
    
    def get_context_data(self):
        return {
            "tags": Tag.objects.all()[:10]
        }
        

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

class PostListView(ListView):
    template_name = "post_app/post_list.html"
    model = Post
    context_object_name = "posts"
    paginate_by = 5
    
    def get(self, request, *args, **kwargs):
        page_number = request.GET.get("page_number", 1)
        posts = self.get_queryset()
        paginator = Paginator(posts, self.paginate_by)
        if int(page_number) > paginator.num_pages:
            return JsonResponse({"success": False})
        post_list = paginator.get_page(page_number)
        html = ""
        print(html)
        return JsonResponse({
            "success": True,
            "html": html
        })
        
        
# Властивість paginate_by в ListView вказує кількість елементів на сторнці (пагінація)
