from django.http import Http404
from django.shortcuts import render
from .data import DESTINATIONS


def index(request):
    query = request.GET.get("q", "").strip()
    region = request.GET.get("region", "").strip()

    filtered = DESTINATIONS
    if region:
        filtered = [d for d in filtered if d["region_slug"] == region]
    if query:
        q_low = query.lower()
        filtered = [
            d for d in filtered
            if q_low in d["name"].lower()
            or q_low in d["province"].lower()
            or q_low in d["title"].lower()
        ]

    return render(
        request,
        "pages/home.html",
        {
            "destinations": filtered,
            "featured": DESTINATIONS[0],
            "top_picks": DESTINATIONS[:4],
            "query": query,
            "current_region": region,
        },
    )


def destination_detail(request, slug: str):
    dest = next((d for d in DESTINATIONS if d["slug"] == slug), None)
    if not dest:
        raise Http404("Không tìm thấy bài viết này")
    related = [d for d in DESTINATIONS if d["slug"] != slug][:3]
    comment_author = request.GET.get("name", "").strip()
    comment_body = request.GET.get("comment", "").strip()
    return render(
        request,
        "pages/detail.html",
        {
            "dest": dest,
            "related": related,
            "comment_author": comment_author,
            "comment_body": comment_body,
        },
    )


def region_view(request, region_slug: str):
    names = {
        "mien-bac": "🏔️ Hành Trình Khám Phá Miền Bắc",
        "mien-trung": "🏮 Con Đường Di Sản Miền Trung & Tây Nguyên",
        "mien-nam": "🏝️ Thiên Đường Biển Đảo & Sông Nước Miền Nam",
    }
    if region_slug not in names:
        raise Http404("Không tìm thấy khu vực này")
    filtered = [d for d in DESTINATIONS if d["region_slug"] == region_slug]
    return render(
        request,
        "pages/region.html",
        {
            "region_title": names[region_slug],
            "region_slug": region_slug,
            "destinations": filtered,
        },
    )


def contact(request):
    author = request.GET.get("author", "").strip()
    email = request.GET.get("email", "").strip()
    message = request.GET.get("message", "").strip()
    return render(
        request,
        "pages/contact.html",
        {"author": author, "email": email, "message": message},
    )
