from urllib.parse import urljoin, urlparse

import requests
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured


def get(url, *args, **kwargs):
    """
    Make a GET request to the YNR API
    with the appropriate authorization header
    Always use this when we need to call YNR

    :param url: URL to request, either relative or absolute
    :param args: Positional arguments to pass to requests.get
    :param kwargs: Keyword arguments to pass to requests.get
    """

    parsed_url = urlparse(url)
    parsed_base = urlparse(settings.YNR_BASE)
    if parsed_url.scheme and (
        parsed_url.scheme != parsed_base.scheme
        or parsed_url.netloc != parsed_base.netloc
    ):
        raise ValueError(
            f"URL must be relative or use the base {settings.YNR_BASE}"
        )

    token = settings.YNR_API_KEY
    if not token:
        raise ImproperlyConfigured("You must set YNR_API_KEY to call YNR")

    headers = kwargs.get("headers", {})
    headers["Authorization"] = f"Token {token}"
    kwargs["headers"] = headers

    return requests.get(urljoin(settings.YNR_BASE, url), *args, **kwargs)
