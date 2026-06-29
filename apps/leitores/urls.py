from rest_framework.routers import DefaultRouter
from apps.leitores.views import LeitorPresencaViewSet

router = DefaultRouter()
router.register(r"leitores", LeitorPresencaViewSet, basename="leitores")

urlpatterns = router.urls
