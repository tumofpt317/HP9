from django.http import Http404
from django.shortcuts import render
from .data import DESTINATIONS


def index(request):
    return render(request, "pages/home.html", {"destinations": DESTINATIONS})


def region_view(request, region_slug: str):
    names = {
        "mien-bac": "🏔️ Điểm Đến Nổi Bật Miền Bắc",
        "mien-trung": "🏮 Điểm Đến Nổi Bật Miền Trung & Cao Nguyên",
        "mien-nam": "🏝️ Điểm Đến Nổi Bật Miền Nam",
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
