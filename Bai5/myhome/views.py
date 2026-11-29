from django.http import Http404
from django.shortcuts import render
from .data import DESTINATIONS


def index(request):
    return render(request, "pages/home.html", {"destinations": DESTINATIONS})


def destination_detail(request, slug: str):
    dest = next((d for d in DESTINATIONS if d["slug"] == slug), None)
    if not dest:
        raise Http404("Không tìm thấy điểm đến này")
    return render(request, "pages/detail.html", {"dest": dest})


def region_view(request, region_slug: str):
    names = {
        "mien-bac": "Điểm Đến Miền Bắc",
        "mien-trung": "Điểm Đến Miền Trung & Cao Nguyên",
        "mien-nam": "Điểm Đến Miền Nam",
    }
    if region_slug not in names:
        raise Http404("Không tìm thấy khu vực này")
    filtered = [d for d in DESTINATIONS if d["region_slug"] == region_slug]
    return render(
        request,
        "pages/region.html",
        {"region_title": names[region_slug], "destinations": filtered},
    )


def contact(request):
    author = request.GET.get("author", "").strip()
    message = request.GET.get("message", "").strip()
    return render(
        request,
        "pages/contact.html",
        {"author": author, "message": message},
    )
