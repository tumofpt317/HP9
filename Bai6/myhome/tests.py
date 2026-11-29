from django.contrib.staticfiles import finders
from django.test import SimpleTestCase


class VietWanderTests(SimpleTestCase):
    def test_home_page_and_bootstrap_grid(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "VietWander")
        self.assertContains(response, "col-lg-8")
        self.assertContains(response, "Vịnh Hạ Long")

    def test_search_and_region_filter(self):
        response = self.client.get("/", {"q": "Hội An"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Phố cổ Hội An")
        self.assertContains(response, "(1 bài viết)")
        self.assertNotContains(response, "Thành phố Đà Lạt")

    def test_destination_detail_and_safe_comment(self):
        xss = '<script>alert("xss")</script>'
        response = self.client.get(
            "/diem-den/vinh-ha-long/",
            {"name": "Minh", "comment": xss},
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, xss)
        self.assertContains(response, "&lt;script&gt;")

    def test_region_pages_status_code(self):
        for slug in ["/mien-bac/", "/mien-trung/", "/mien-nam/"]:
            response = self.client.get(slug)
            self.assertEqual(response.status_code, 200)

    def test_static_files_configured_properly(self):
        self.assertIsNotNone(finders.find("css/bootstrap.css"))
        self.assertIsNotNone(finders.find("images/halong.svg"))
