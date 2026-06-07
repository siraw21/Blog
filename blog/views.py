from django.views.generic import ListView
from django.views.generic.detail import DetailView
from .models import Post

# Create your views here.
class BlogListView(ListView):
    template_name = "index.html"
    model = Post


class BlogDetailView(DetailView):
     template_name = "post_detail.html"
     model = Post




# def add_post(request):
#      if request.method == "POST":
#           title = request.POST.get("title")
#           name = request.POST.get("name")
#           body = request.POST.get("body")
          
#           author = Author.objects.get(name = name)
#           if author is not None:
#                post = Post(title = title, body = body, author = author  )
#                post.save()
#                return HttpResponseRedirect(reverse("home"))
#           else:
#                return HttpResponse("Author doesn't exit")
#      else:
#           return render(request, 'add.html')

# def add_author(request):
#      if request.method == "POST":
#           name = request.POST.get("name")

#           author = Author(name = name)
#           author.save()
#           return HttpResponseRedirect(reverse("home"))
#      else:
#           return render(request, 'add_author.html')
