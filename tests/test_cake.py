import json
import os
import re
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from cake_notebook.core import demo_request, plan_cake
from cake_notebook.grafico import grafico_svg
from cake_notebook.server import Handler, PORT
from cake_notebook.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CakeTests(unittest.TestCase):
    def test_demo_geometry(self):
        res = plan_cake(demo_request())
        self.assertEqual(res["servings"], 11)
        self.assertEqual(res["layer_count"], 4)
        self.assertEqual(res["total_height_cm"], 17.5)
        self.assertGreater(res["batter_g"], res["frosting_g"])
        self.assertEqual(res["decorating_min"], 55)

    def test_example_file_matches_demo(self):
        with open(os.path.join(ROOT, "exemplo", "bolo.json"), encoding="utf-8") as fh:
            res = plan_cake(json.load(fh))
        self.assertEqual(res["batter_g"], plan_cake(demo_request())["batter_g"])

    def test_bigger_pan_more_batter_and_servings(self):
        req = demo_request(); req["diameter_cm"] = 30
        big = plan_cake(req)
        self.assertGreater(big["batter_g"], plan_cake(demo_request())["batter_g"])
        self.assertGreater(big["servings"], 11)
        self.assertTrue(any("heating core" in w for w in big["warnings"]))

    def test_tall_cake_warns_dowels(self):
        req = demo_request()
        req["layers"] = req["layers"] * 2
        self.assertTrue(any("dowels" in w for w in plan_cake(req)["warnings"]))

    def test_invalid_inputs(self):
        for bad in ({"diameter_cm": 5}, {"diameter_cm": 20, "layer_height_cm": 1},
                    {"diameter_cm": 20, "layer_height_cm": 4, "layers": []},
                    {"diameter_cm": 20, "layer_height_cm": 4,
                     "layers": [{"flavor": "x", "filling": "nope"}]},
                    {"diameter_cm": 20, "layer_height_cm": 4,
                     "layers": [{"flavor": "x"}], "techniques": ["nope"]}):
            with self.assertRaises(ValueError):
                plan_cake(bad)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(plan_cake(demo_request())),
                         grafico_svg(plan_cake(demo_request())))


class I18nTests(unittest.TestCase):
    def test_page_trilingual_keys_equal(self):
        seg = PAGE.split("const I18N=")[1].split(";\nlet lang")[0]
        i18n = json.loads(seg)
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        keys = set(i18n["en"])
        self.assertEqual(keys, set(i18n["pt"]))
        self.assertEqual(keys, set(i18n["es"]))
        self.assertGreater(len(keys), 15)
        for frag in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                     "ara1930-lang", "localStorage"):
            self.assertIn(frag, PAGE)

    def test_readmes_exist_and_cross_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg"):
                self.assertIn(link, txt, name + " missing " + link)


class ServerTests(unittest.TestCase):
    def test_health_demo_and_post(self):
        self.assertEqual(PORT, 19300)
        srv = HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = "http://127.0.0.1:%d" % srv.server_address[1]
        try:
            health = json.load(urllib.request.urlopen(base + "/api/health"))
            self.assertEqual(health, {"ok": True, "agente": "ara1930", "porta": 19300})
            demo = json.load(urllib.request.urlopen(base + "/api/demo"))
            self.assertEqual(demo["servings"], 11)
            req = urllib.request.Request(base + "/api/cake", method="POST",
                                         data=json.dumps(demo_request()).encode(),
                                         headers={"Content-Type": "application/json"})
            posted = json.load(urllib.request.urlopen(req))
            self.assertEqual(posted["layer_count"], 4)
            page = urllib.request.urlopen(base + "/").read().decode()
            self.assertIn("ARA 1930", page)
        finally:
            srv.shutdown()


if __name__ == "__main__":
    unittest.main()
