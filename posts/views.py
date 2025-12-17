from django.shortcuts import render
from .models import Post
from .forms import CommentForm
def post_list(request):
    posts = Post.objects.all()
    return render(request, 'posts/post_list.html', {
        'posts': posts
    })
from django.shortcuts import render, get_object_or_404

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
    else:
        form = CommentForm()

    comments = post.comments.all().order_by('-created_at')

    return render(request, 'posts/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })
from django.shortcuts import render

def about(request):
    return render(request, 'posts/about.html')