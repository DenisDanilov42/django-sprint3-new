from django.shortcuts import render, get_object_or_404, get_list_or_404
from django.utils import timezone
from blog.models import Post


def index(request):
    template = 'blog/index.html'
    post_list = Post.objects.select_related('category').filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True
    )[0:5]

    context = {
        'post_list': post_list,
    }
    return render(request, template, context)


def post_detail(request, id):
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
