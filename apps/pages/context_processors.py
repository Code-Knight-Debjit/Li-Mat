from .catalog import NAV_LINKS, PAGE_REGISTRY


def site_context(request):
    return {
        "nav_links": NAV_LINKS,
        "page_registry": PAGE_REGISTRY,
    }
