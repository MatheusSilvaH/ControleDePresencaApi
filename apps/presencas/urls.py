from rest_framework.routers import DefaultRouter
from apps.presencas.views import PresencaViewSet

router = DefaultRouter()
router.register(r"presencas", PresencaViewSet, basename="presencas")

urlpatterns = router.urls
