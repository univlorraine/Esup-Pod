"""Esup-Pod - Create a video extraction report.

*  run with 'python manage.py create_video_extraction_report'
"""

from django.conf import settings
from django.core.management.base import BaseCommand

"""CUSTOM PARAMETERS."""
ARCHIVE_ROOT = getattr(settings, "ARCHIVE_ROOT", "/video_archiving")


class Command(BaseCommand):
    """Create a report of videos to extract from ARCHIVE_ROOT."""

    help = "Create a video extraction report."

    def handle(self, *args, **options) -> None:
        """Handle a command call."""
        print("ARCHIVE_ROOT: %s" % ARCHIVE_ROOT)
