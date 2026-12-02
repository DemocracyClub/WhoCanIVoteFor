import json
from contextlib import contextmanager
from datetime import datetime, timedelta
from urllib.parse import urlparse

from django.forms import ValidationError
from localflavor.gb.forms import GBPostcodeField


@contextmanager
def show_data_on_error(variable_name, data):
    """A context manager to output problematic data on any exception

    If there's an error when importing a particular person, say, it's
    useful to have in the error output that particular structure that
    caused problems. If you wrap the code that processes some data
    structure (a dictionary called 'my_data', say) with this:

        with show_data_on_error('my_data', my_data'):
            ...
            process(my_data)
            ...

    ... then if any exception is thrown in the 'with' block you'll see
    the data that was being processed when it was thrown."""

    try:
        yield
    except Exception:
        message = "An exception was thrown while processing {0}:"
        print(message.format(variable_name))
        print(json.dumps(data, indent=4, sort_keys=True))
        raise


def first_thursday_in_may_for_year(year):
    d = datetime.strptime("{}-05-01".format(year), "%Y-%m-%d")
    while d.weekday() != 3:
        d = d + timedelta(days=1)
    return d


def may_election_day_this_year():
    return first_thursday_in_may_for_year(datetime.now().year)


def clean_postcode(postcode):
    postcode = postcode.replace("+", "")
    return GBPostcodeField.space_regex.sub(r" \1", postcode.upper())


def validate_postcode(value):
    # Check if a value is a valid UK postcode using GBPostcodeField's handy regex.
    postcode = clean_postcode(value)
    if not GBPostcodeField.postcode_regex.search(postcode):
        raise ValidationError("Invalid postcode")
    return postcode


def twitter_username(url):
    """
    Returns username from a twitter url
    """
    return urlparse(url).path.strip("/")
