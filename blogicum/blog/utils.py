from django.db.models import Count, Q
from django.utils import timezone

from .models import Post


def published_filter():
    """Условие, по которому публикация видна всем посетителям."""
    return Q(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now()
    )


def get_posts(posts=None, published_only=True, with_comments=True):
    """Вернуть публикации с нужными связями, фильтром и сортировкой."""
    if posts is None:
        posts = Post.objects.all()
    posts = posts.select_related('author', 'category', 'location')
    if published_only:
        posts = posts.filter(published_filter())
    if with_comments:
        posts = posts.annotate(comment_count=Count('comments'))
    return posts.order_by('-pub_date')


def get_visible_posts(user):
    """Вернуть публикации, доступные пользователю: свои и опубликованные."""
    posts = Post.objects.select_related('author', 'category', 'location')
    condition = published_filter()
    if user.is_authenticated:
        condition |= Q(author=user)
    return posts.filter(condition)
