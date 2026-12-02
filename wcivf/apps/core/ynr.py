from urllib.parse import urljoin

import requests
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured


def get(url, *args, **kwargs):
    # thin wrapper over requests.get for calling YNR with auth
    # always use this when we need to call YNR
    token = settings.YNR_API_KEY
    if not token:
        raise ImproperlyConfigured("You must set YNR_API_KEY to call YNR")
    headers = kwargs.get("headers", {})
    headers["Authorization"] = f"Token {token}"
    kwargs["headers"] = headers
    return requests.get(urljoin(settings.YNR_BASE, url), *args, **kwargs)
