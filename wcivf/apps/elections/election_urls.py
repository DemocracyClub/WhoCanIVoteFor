from core.views import TranslatedTemplateView
from django.urls import re_path
from elections.views.postcode_view import (
    DummyPostcodeiCalView,
    DummyPostcodeView,
)

from .helpers import ElectionIDSwitcher
from .views import (
    ElectionsView,
    ElectionView,
    PartyListView,
    PostcodeBoundaryChangeRedirectView,
    PostcodeiCalView,
    PostcodeView,
    PostView,
    RedirectPostView,
)

urlpatterns = [
    re_path(r"^$", ElectionsView.as_view(), name="elections_view"),
    re_path(
        r"^(?P<election_id>[a-z0-9\.\-]+)/post-(?P<post_id>.*)/(?P<ignored_slug>[^/]+)$",
        RedirectPostView.as_view(),
        name="redirect_post_view",
    ),
    re_path(
        r"^(?P<election>[201[05]+)/(?P<ignored_slug>[^/]+)/$",
        ElectionView.as_view(),
        name="redirect_election_view",
    ),
    re_path(
        r"^(?P<election>[a-z\-]+\.[^/]+)/(?P<party_id>(joint-party|party|minor-party|ynmp-party):[0-9\-]+)/$",
        PartyListView.as_view(),
        name="party_list_view",
    ),
    #
    re_path(
        "^(?P<election>[a-z\-]+\.[^/]+)(?:/(?P<ignored_slug>[^/]+))?/$",
        ElectionIDSwitcher(election_view=ElectionView, ballot_view=PostView),
        name="election_view",
    ),
    re_path(
        r"^TE1 1ST/$",
        DummyPostcodeView.as_view(postcode="TE1 1ST"),
        name="dummy_postcode_view",
    ),
    re_path(
        r"^voting_system/fptp/",
        TranslatedTemplateView.as_view(
            template_name="elections/fptp.html",
            extra_context={"voting_system": "First-past-the-post"},
        ),
        name="fptp_voting_system_view",
    ),
    re_path(
        r"^voting_system/ams/",
        TranslatedTemplateView.as_view(
            template_name="elections/ams.html",
            extra_context={"voting_system": "Additional Member System"},
        ),
        name="ams_voting_system_view",
    ),
    re_path(
        r"^voting_system/sv/",
        TranslatedTemplateView.as_view(
            template_name="elections/sv.html",
            extra_context={"voting_system": "Supplementary Vote"},
        ),
        name="sv_voting_system_view",
    ),
    re_path(
        r"^voting_system/STV/",
        TranslatedTemplateView.as_view(
            template_name="elections/stv.html",
            extra_context={"voting_system": "Single Transferable Vote"},
        ),
        name="stv_voting_system_view",
    ),
    re_path(
        r"^voting_system/PR-CL/",
        TranslatedTemplateView.as_view(
            template_name="elections/pr-cl.html",
            extra_context={
                "voting_system": "Closed-List Proportional Representation"
            },
        ),
        name="pr_cl_voting_system_view",
    ),
    re_path(
        r"^TE1 1ST.ics$",
        DummyPostcodeiCalView.as_view(),
        name="dummy_postcode_ical_view",
    ),
    re_path(
        r"^(?P<organisation_gss>[^/]+)/(?P<postcode>[^/]+)/boundary_changes/$",
        PostcodeBoundaryChangeRedirectView.as_view(),
        name="postcode_boundary_change_redirect",
    ),
    re_path(
        r"^(?P<organisation_gss>[^/]+)/(?P<postcode>[^/]+)/(?P<uprn>[^/]+)/boundary_changes/$",
        PostcodeBoundaryChangeRedirectView.as_view(),
        name="uprn_boundary_change_redirect",
    ),
    re_path(
        r"^(?P<postcode>[^/]+)/(?P<uprn>[^/]+)/$",
        PostcodeView.as_view(),
        name="uprn_view",
    ),
    re_path(
        r"^(?P<postcode>[^/]+).ics$",
        PostcodeiCalView.as_view(),
        name="postcode_ical_view",
    ),
    re_path(
        r"^(?P<postcode>[^/]+)/(?P<uprn>[^/]+).ics$",
        PostcodeiCalView.as_view(),
        name="uprn_ical_view",
    ),
    re_path(
        r"^(?P<postcode>[^/]+)/$", PostcodeView.as_view(), name="postcode_view"
    ),
]
