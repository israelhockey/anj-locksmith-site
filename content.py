"""All page content for anjlocksmith.com. Edit the content_*.py files; build.py renders them."""
from pagedefs import PAGES
import content_core
import content_services  # noqa: F401
import content_areas  # noqa: F401
import content_pages  # noqa: F401
from content_core import SITUATIONS, HOME_FAQS, faq_block

for p in PAGES:
    if p.get("html"):
        p["html"] = p["html"].replace("HOME_FAQ", faq_block(HOME_FAQS))

# Order: home, emergency, services hub, services, areas..., then the rest. Move hubs before their children for the sitemap.
