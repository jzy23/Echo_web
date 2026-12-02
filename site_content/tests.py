from django.test import SimpleTestCase


class SiteConfigApiTests(SimpleTestCase):
    def test_site_config_contains_required_sections(self):
        response = self.client.get("/api/site-config/")

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertIn("brand", payload)
        self.assertIn("navigation", payload)
        self.assertIn("contact", payload)
        self.assertEqual(
            payload["contact"],
            {"email": "ruiyuzongheng@163.com", "phone": "13844222412"},
        )

    def test_expected_navigation_items_are_shown_in_footer(self):
        response = self.client.get("/api/site-config/")
        navigation = response.json()["navigation"]
        footer_labels = [
            item["label"] for item in navigation if item.get("showInFooter") is True
        ]

        self.assertEqual(
            footer_labels,
            ["EchoSim", "核心能力", "应用场景", "案例演示"],
        )

    def test_careers_link_follows_about_in_navigation(self):
        navigation = self.client.get("/api/site-config/").json()["navigation"]
        labels = [item["label"] for item in navigation]
        self.assertEqual(labels[-2:], ["关于我们", "加入我们"])
        self.assertEqual(navigation[-1]["href"], "/careers/")
