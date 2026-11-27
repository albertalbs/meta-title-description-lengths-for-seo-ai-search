"""
Tests for meta_check.py.
Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
License: Apache 2.0.

Run: py -m unittest discover -s src/tests
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skill" / "meta-title-description-sop" / "scripts"))
import meta_check as mc  # noqa: E402


def codes(result):
    return {i["code"] for i in result["issues"]}


class WidthTests(unittest.TestCase):
    def test_known_arial_widths(self):
        self.assertEqual(mc.px("i", 20), 4.4)
        self.assertEqual(mc.px("W", 20), 18.9)
        self.assertEqual(mc.px("a", 14), 7.8)
        self.assertEqual(mc.px(chr(0x2014), 20), 20.0)

    def test_emoji_and_wide_scripts(self):
        self.assertGreater(mc.px(chr(0x2705), 20), 20)
        self.assertEqual(mc.px(chr(0x65E5), 20), 20.0)


class TitleTests(unittest.TestCase):
    def test_good_title_has_no_fail(self):
        r = mc.check_title("Meta Title Length: Pixel Limits for SERP and AI Cards", "meta title length")
        self.assertNotIn("FAIL", {i["level"] for i in r["issues"]})
        self.assertEqual(r["chars"], 53)

    def test_long_title_fails(self):
        r = mc.check_title("This Is A Very Long Title That Goes On And On Past Sixty Characters Easily")
        self.assertIn("T_TOO_LONG", codes(r))

    def test_short_title_fails(self):
        self.assertIn("T_TOO_SHORT", codes(mc.check_title("Home page")))

    def test_brackets_pipes_period(self):
        c = codes(mc.check_title("[New] Guide | Tips | Tricks for Meta Tags and Titles."))
        self.assertTrue({"T_BRACKETS", "T_STACKED_PIPES", "T_TRAILING_PERIOD"} <= c)

    def test_end_brand_pipe_is_allowed(self):
        c = codes(mc.check_title("Project Tracking Software for Small Teams | BrandName"))
        self.assertNotIn("T_PIPE_INSIDE", c)
        self.assertNotIn("T_STACKED_PIPES", c)

    def test_keyword_late_and_repeat(self):
        c = codes(mc.check_title("A Practical and Simple Guide to Learn Meta Titles: Meta Titles Explained", "meta titles"))
        self.assertIn("T_KEYWORD_LATE", c)
        self.assertIn("T_KEYWORD_REPEAT", c)

    def test_video_aim(self):
        c = codes(mc.check_title("How to Write Meta Titles That Earn More Clicks in Google", video=True))
        self.assertIn("T_ABOVE_AIM", c)

    def test_emoji_fails(self):
        self.assertIn("T_EMOJI", codes(mc.check_title("Meta Title Length Guide " + chr(0x2705) + " Pixel Limits Explained")))


class DescriptionTests(unittest.TestCase):
    DESC = ("Meta description length: Google cuts most snippets near 155 chars, so put your keyword "
            "and proof first. See the pixel limits and a checklist.")

    def test_good_description(self):
        r = mc.check_description(self.DESC, "meta description length")
        self.assertNotIn("FAIL", {i["level"] for i in r["issues"]})

    def test_dated_limit(self):
        self.assertIn("D_TOO_LONG", codes(mc.check_description(self.DESC + " Extra words here.", dated=True)))

    def test_too_short_and_quotes(self):
        c = codes(mc.check_description('Too "short"'))
        self.assertIn("D_TOO_SHORT", c)
        self.assertIn("D_DOUBLE_QUOTES", c)

    def test_ai_core_is_80_or_less(self):
        self.assertLessEqual(len(mc.check_description(self.DESC)["ai_core"]), 80)


class DuplicateTests(unittest.TestCase):
    def test_duplicates_flagged(self):
        rows = [mc.check_row({"url": "a", "title": "Same Title for Two Different Pages on the Site", "description": "x" * 150}),
                mc.check_row({"url": "b", "title": "Same Title for Two Different Pages on the Site", "description": "y" * 150})]
        mc.add_duplicates(rows)
        self.assertTrue(all("T_DUPLICATE" in codes(r["title_check"]) for r in rows))


if __name__ == "__main__":
    unittest.main()
