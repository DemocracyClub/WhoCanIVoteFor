from unittest.mock import patch

from django.core.management import call_command
from django.test import TestCase
from people.models import Person

WIKI_EXTRACT = (
    "people.management.commands.import_wikipedia_bios.get_wikipedia_extract"
)


class ImportWikipediaBiosTests(TestCase):
    def test_clears_bio_when_wikipedia_url_removed(self):
        person = Person.objects.create(
            ynr_id=1,
            name="Ada Lovelace",
            wikipedia_url="https://en.wikipedia.org/wiki/Ada_Lovelace",
            wikipedia_bio="A bio from Wikipedia.",
        )
        # QuerySet.update bypasses Person.save(), which is how a removed
        # YNR URL can leave the imported biography in place.
        Person.objects.filter(pk=person.pk).update(wikipedia_url=None)

        with patch(WIKI_EXTRACT) as get_extract:
            call_command("import_wikipedia_bios")

        person.refresh_from_db()
        self.assertIsNone(person.wikipedia_url)
        self.assertIsNone(person.wikipedia_bio)
        get_extract.assert_not_called()

    def test_clears_bio_when_wikipedia_url_is_blank(self):
        person = Person.objects.create(
            ynr_id=2,
            name="Blank URL",
            wikipedia_url="https://en.wikipedia.org/wiki/Example",
            wikipedia_bio="A bio from Wikipedia.",
        )
        Person.objects.filter(pk=person.pk).update(wikipedia_url="")

        with patch(WIKI_EXTRACT) as get_extract:
            call_command("import_wikipedia_bios")

        person.refresh_from_db()
        self.assertEqual(person.wikipedia_url, "")
        self.assertIsNone(person.wikipedia_bio)
        get_extract.assert_not_called()

    def test_updates_bio_when_wikipedia_url_remains(self):
        person = Person.objects.create(
            ynr_id=3,
            name="Charles Babbage",
            wikipedia_url="https://en.wikipedia.org/wiki/Charles_Babbage",
            wikipedia_bio="Old bio",
        )

        with patch(WIKI_EXTRACT, return_value="New bio"):
            call_command("import_wikipedia_bios")

        person.refresh_from_db()
        self.assertEqual(
            person.wikipedia_url,
            "https://en.wikipedia.org/wiki/Charles_Babbage",
        )
        self.assertEqual(person.wikipedia_bio, "New bio")
