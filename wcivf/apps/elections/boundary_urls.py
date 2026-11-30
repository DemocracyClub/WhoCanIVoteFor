from django.urls import re_path

from .views import (
    PostcodeBoundaryReviewView,
)

urlpatterns = [
    re_path(
        r"^(?P<organisation_official_identifier>[^/]+)/(?P<review_id>[^/]+)/(?P<postcode>[^/]+)/$",
        PostcodeBoundaryReviewView.as_view(),
        name="postcode_boundary_review_view",
    ),
    re_path(
        r"^(?P<organisation_official_identifier>[^/]+)/(?P<review_id>[^/]+)/(?P<postcode>[^/]+)/(?P<uprn>[^/]+)/$",
        PostcodeBoundaryReviewView.as_view(),
        name="uprn_boundary_review_view",
    ),
]
