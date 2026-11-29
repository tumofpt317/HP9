from django.http import HttpResponse
from .data import DESTINATIONS


def _page_shell(title: str, body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>{title} | VietWander</title>
    <style>
        body {{ font-family: 'Segoe UI', sans-serif; margin: 0; background: #f8fafc; color: #1e293b; }}
        nav {{ background: #0f4c5c; padding: 15px 24px; display: flex; gap: 18px; flex-wrap: wrap; }}
        nav a {{ color: #fff; text-decoration: none; font-weight: 600; font-size: 14.5px; }}
        nav a:hover {{ text-decoration: underline; }}
        .wrap {{ max-width: 860px; margin: 30px auto; background: #fff; padding: 32px; border-radius: 14px; box-shadow: 0 8px 24px rgba(0,0,0,0.06); }}
        .item {{ border-bottom: 1px solid #e2e8f0; padding: 14px 0; }}
        .item:last-child {{ border-bottom: none; }}
        h3 {{ margin: 0 0 6px; color: #0f766e; }}
    </style>
</head>
<body>
    <nav>
        <a href="/">🌏 Trang chủ VietWander</a>
        <a href="/mien-bac/">🏔️ Miền Bắc</a>
        <a href="/mien-trung/">🏮 Miền Trung</a>
        <a href="/mien-nam/">🏝️ Miền Nam</a>
        <a href="/lien-he/">📬 Liên hệ</a>
    </nav>
    <div class="wrap">{body_html}</div>
</body>
</html>"""


def index(request):
    items = "".join(
        f'<div class="item"><h3>📍 {d["name"]} ({d["province"]})</h3><p>{d["summary"]}</p></div>'
        for d in DESTINATIONS
    )
    response = HttpResponse()
    response.writelines([_page_shell("Trang chủ Giới thiệu", f"<h1>Khám Phá Du Lịch Ba Miền Cùng VietWander</h1>{items}")])
    return response


def region_view(request, region_slug: str):
    names = {
        "mien-bac": "🏔️ Điểm Đến Nổi Bật Miền Bắc",
        "mien-trung": "🏮 Điểm Đến Nổi Bật Miền Trung & Cao Nguyên",
        "mien-nam": "🏝️ Điểm Đến Nổi Bật Miền Nam",
    }
    if region_slug not in names:
        return HttpResponse("<h1>404 - Không tìm thấy trang</h1>", status=404)
    filtered = [d for d in DESTINATIONS if d["region_slug"] == region_slug]
    items = "".join(
        f'<div class="item"><h3>{d["name"]} – {d["province"]} ({d["duration"]})</h3><p>{d["summary"]}</p></div>'
        for d in filtered
    )
    return HttpResponse(_page_shell(names[region_slug], f"<h1>{names[region_slug]}</h1>{items}"))


def contact(request):
    return HttpResponse(_page_shell(
        "Liên hệ VietWander",
        "<h1>📬 Liên Hệ Tư Vấn Hành Trình</h1><p>Email: hello@vietwander.vn | Hotline: 1900 6868 | Địa chỉ: Hà Nội &amp; TP. Hồ Chí Minh</p>"
    ))
