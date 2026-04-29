from rest_framework.routers import SimpleRouter, DefaultRouter

from .views import BookViewSet, CategoryViewSet, CommentViewSet, ReviewViewSet




router = DefaultRouter()
router.register('books', BookViewSet)
router.register('categorys', CategoryViewSet)
router.register('comments', CommentViewSet)
router.register('reviews', ReviewViewSet)



urlpatterns = router.urls