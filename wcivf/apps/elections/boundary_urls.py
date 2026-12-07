from django.urls import re_path

from .views import (
    PostcodeBoundaryChangeView,
)

urlpatterns = [
    re_path(
        r"^divisions/(?P<review_id>[^/]+)/(?P<postcode>[^/]+)/$",
        PostcodeBoundaryChangeView.as_view(),
        name="postcode_boundary_change_view",
    ),
    re_path(
        r"^divisions/(?P<review_id>[^/]+)/(?P<postcode>[^/]+)/(?P<uprn>[^/]+)/$",
        PostcodeBoundaryChangeView.as_view(),
        name="uprn_boundary_change_view",
    ),
]
