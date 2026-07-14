from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.generic import TemplateView

from .catalog import HOME_PAGE, PAGE_REGISTRY, get_page


class HomeView(TemplateView):
    template_name = "pages/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(HOME_PAGE)
        return context


class PageView(TemplateView):
    template_name = "pages/page.html"

    def get(self, request: HttpRequest, slug: str, *args, **kwargs) -> HttpResponse:
        page = get_page(slug)
        if not page:
            raise Http404("Page not found")
        template = page.get("template", self.template_name)
        return render(request, template, {"page": page, **page})


class SearchView(TemplateView):
    template_name = "pages/search.html"

    def get(self, request: HttpRequest, *args, **kwargs) -> HttpResponse:
        query = request.GET.get("q", "").strip()
        results = []

        if query:
            normalized_query = query.lower()
            for page in PAGE_REGISTRY.values():
                if page.get("kind") == "home":
                    continue
                title = str(page.get("title", ""))
                description = str(page.get("description", ""))
                slug = str(page.get("slug", ""))
                haystack = " ".join([title, description, slug]).lower()
                if normalized_query in haystack:
                    results.append(page)

        context = {
            "query": query,
            "results": results,
            "result_count": len(results),
        }
        return render(request, self.template_name, context)


def robots_txt(request: HttpRequest) -> HttpResponse:
    return HttpResponse("User-agent: *\nDisallow:\n", content_type="text/plain")
