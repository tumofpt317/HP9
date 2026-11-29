from django.http import HttpResponse
from django.urls import path


def hello_vietwander(request):
    html = """<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>VietWander - Xin chào Django</title>
    <style>
        body { font-family: 'Segoe UI', sans-serif; background: #f0fdfa; color: #134e4a;
               display: flex; justify-content: center; align-items: center; min-height: 92vh; margin: 0; }
        .card { background: #fff; max-width: 560px; padding: 34px; border-radius: 16px;
                box-shadow: 0 10px 28px rgba(15, 76, 92, 0.1); border-top: 5px solid #0d9488; }
        h1 { margin-top: 0; color: #0f4c5c; }
    </style>
</head>
<body>
    <div class="card">
        <h1>Xin chào Python Django – VietWander</h1>
        <p>Website Du lịch &amp; Khám phá Việt Nam xây dựng bằng Python Django.</p>
    </div>
</body>
</html>"""
    return HttpResponse(html)


urlpatterns = [
    path("", hello_vietwander, name="hello_vietwander"),
]
