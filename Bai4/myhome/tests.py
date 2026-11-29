from django.test import SimpleTestCase


class VietWanderTests(SimpleTestCase):
    def test_home_page_renders_base_layout(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "VietWander")
        self.assertContains(response, "Vịnh Hạ Long")

    def test_region_pages_status_code(self):
        for slug in ["/mien-bac/", "/mien-trung/", "/mien-nam/"]:
            response = self.client.get(slug)
            self.assertEqual(response.status_code, 200)

    def test_contact_feedback_escapes_xss(self):
        xss = '<script>alert("xss")</script>'
        response = self.client.get("/lien-he/", {"author": "Tester", "message": xss})
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, xss)
        self.assertContains(response, "&lt;script&gt;")
