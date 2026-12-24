#!/usr/bin/env python3
"""
Unit tests for audit_healthcare_markup.py (v2).
Covers:
  1. Bounded fetch truncation detection (under cap, exact cap, over cap by 1 byte)
     and exclusion of truncated observations from complete-parse denominators.
  2. RFC 9309 robots.txt group reset when User-agent follows directives WITHOUT
     a blank line.
  3. Multi-agent shared groups (consecutive User-agent lines before directives).
  4. Exact named group status vs. effective "/" crawl permission with wildcard "*"
     fallback and RFC 9309 longest-match / Allow-wins-ties precedence.
"""

import io
import unittest

import audit_healthcare_markup as mod


class TestTruncationAndDenominators(unittest.TestCase):
    def test_under_cap_not_truncated(self):
        data, n, trunc = mod.read_bounded(io.BytesIO(b"123456789"), max_bytes=10)
        self.assertEqual(data, b"123456789")
        self.assertEqual(n, 9)
        self.assertFalse(trunc)

    def test_exact_cap_not_truncated(self):
        data, n, trunc = mod.read_bounded(io.BytesIO(b"0123456789"), max_bytes=10)
        self.assertEqual(data, b"0123456789")
        self.assertEqual(n, 10)
        self.assertFalse(trunc)

    def test_over_cap_by_one_byte_is_truncated(self):
        data, n, trunc = mod.read_bounded(io.BytesIO(b"0123456789X"), max_bytes=10)
        self.assertEqual(data, b"0123456789")
        self.assertEqual(n, 10)
        self.assertTrue(trunc)

    def test_denominator_excludes_truncated_rows(self):
        rows = [
            {"provider_name": "A", "homepage_fetch_state": "ok", "homepage_truncated": False},
            {"provider_name": "B", "homepage_fetch_state": "truncated_incomplete", "homepage_truncated": True},
            {"provider_name": "C", "homepage_fetch_state": "ok", "homepage_truncated": True},
            {"provider_name": "D", "homepage_fetch_state": "blocked_403", "homepage_truncated": False},
        ]
        complete = mod.filter_complete_homepages(rows)
        self.assertEqual([r["provider_name"] for r in complete], ["A"])


class TestRobotsParserRFC9309(unittest.TestCase):
    def test_group_reset_without_blank_line(self):
        robots = "\n".join([
            "User-agent: GPTBot",
            "Disallow: /",
            "User-agent: ClaudeBot",
            "Allow: /",
        ])
        res = mod.parse_robots(robots, bots=["GPTBot", "ClaudeBot"])
        self.assertEqual(res["GPTBot"]["exact"], "explicit_disallow_root")
        self.assertEqual(res["GPTBot"]["effective_root"], "effective_disallow_root")
        self.assertEqual(res["ClaudeBot"]["exact"], "explicit_allow")
        self.assertEqual(res["ClaudeBot"]["effective_root"], "effective_allow_root")

    def test_multi_agent_shared_group(self):
        robots = "\n".join([
            "User-agent: GPTBot",
            "User-agent: PerplexityBot",
            "Disallow: /",
        ])
        res = mod.parse_robots(robots, bots=["GPTBot", "PerplexityBot", "ClaudeBot"])
        self.assertEqual(res["GPTBot"]["exact"], "explicit_disallow_root")
        self.assertEqual(res["PerplexityBot"]["exact"], "explicit_disallow_root")
        self.assertEqual(res["ClaudeBot"]["exact"], "not_named")
        self.assertEqual(res["ClaudeBot"]["effective_root"], "effective_allow_root")

    def test_wildcard_blocks_unnamed_bot_but_exact_overrides(self):
        robots = "\n".join([
            "User-agent: *",
            "Disallow: /",
            "User-agent: GPTBot",
            "Allow: /",
        ])
        res = mod.parse_robots(robots, bots=["GPTBot", "ClaudeBot"])
        # Unnamed ClaudeBot inherits wildcard Disallow: /
        self.assertEqual(res["ClaudeBot"]["exact"], "not_named")
        self.assertEqual(res["ClaudeBot"]["effective_root"], "effective_disallow_root")
        self.assertEqual(res["ClaudeBot"]["effective_source"], "wildcard_group")
        # Explicitly named GPTBot overrides wildcard
        self.assertEqual(res["GPTBot"]["exact"], "explicit_allow")
        self.assertEqual(res["GPTBot"]["effective_root"], "effective_allow_root")
        self.assertEqual(res["GPTBot"]["effective_source"], "exact_group")

    def test_allow_wins_equal_length_tie_and_partial_disallow(self):
        robots = "\n".join([
            "User-agent: GPTBot",
            "Disallow: /",
            "Allow: /",
            "",
            "User-agent: ClaudeBot",
            "Disallow: /wp-admin/",
        ])
        res = mod.parse_robots(robots, bots=["GPTBot", "ClaudeBot"])
        self.assertEqual(res["GPTBot"]["effective_root"], "effective_allow_root")
        self.assertEqual(res["ClaudeBot"]["exact"], "explicit_partial_disallow")
        self.assertEqual(res["ClaudeBot"]["effective_root"], "effective_allow_root")


if __name__ == "__main__":
    unittest.main()
