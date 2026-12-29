from blog.models import Post
from django.shortcuts import get_list_or_404, get_object_or_404, render
from django.utils import timezone

POSTS_LIMIT = 5


def index(request):
    """Передает на главную страницу список из POSTS_LIMIT постов."""
    template = 'blog/index.html'
    post_list = Post.objects.select_related('category').filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True
    )[:POSTS_LIMIT]

    context = {
        'post_list': post_list,
    }
    return render(request, template, context)


def post_detail(request, id):
    """Передает на страницу поста выбранный пост."""
    template = 'blog/detail.html'
    post = get_object_or_404(
        Post.objects.select_related('category').filter(
            is_published=True,
            pub_date__lte=timezone.now(),
            category__is_published=True
        ),
        pk=id
    )
    context = {
        'post': post,
    }
    return render(request, template, context)


def category_posts(request, category_slug):
    """Передает на страницу список постов выбранной категории и категорию."""
    template = 'blog/category.html'
    post_list = get_list_or_404(
        Post.objects.select_related('category').filter(
            category__slug=category_slug,
            category__is_published=True,
            is_published=True,
            pub_date__lte=timezone.now()
        )
    )
    category = post_list[0].category
    context = {
        'post_list': post_list,
        'category': category,
    }
    return render(request, template, context)
