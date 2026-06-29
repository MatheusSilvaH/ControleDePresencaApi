from rest_framework.routers import DefaultRouter
from apps.salas.views import SalaAulaViewSet

router = DefaultRouter()
router.register(r"salas", SalaAulaViewSet, basename="salas")

urlpatterns = router.urls
