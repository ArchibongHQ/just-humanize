"""Tests for the Just-Humanize checker. Run from the build root:

    python3 -m unittest discover -s tests -v
"""

import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "skills" / "just-humanize" / "check.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"

spec = importlib.util.spec_from_file_location("check", CHECK)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

EM = "\u2014"
EN = "\u2013"
ROCKET = "\U0001F680"


def findings(text, profile="strict"):
    found, _ = check.check_text(text, profile)
    return found


def checks(text, profile="strict"):
    return [f["check"] for f in findings(text, profile)]


def run_cli(args, stdin=""):
    return subprocess.run(
        [sys.executable, str(CHECK)] + args,
        input=stdin, capture_output=True, text=True, timeout=30)


class DashTests(unittest.TestCase):
    def test_em_dash_is_error_in_strict(self):
        found = findings("The plan %s which we agreed %s starts Monday." % (EM, EM))
        dash = [f for f in found if f["check"] == "banned-dash"]
        self.assertEqual(len(dash), 1)
        self.assertEqual(dash[0]["severity"], "error")

    def test_single_dash_pair_quiet_outside_strict(self):
        # The dash ban is opt-in through strict. Other profiles only
        # warn when dashes carry clause after clause.
        for profile in ("work", "voice", "technical"):
            self.assertNotIn(
                "banned-dash",
                checks("The plan %s agreed last week %s starts Monday."
                       % (EM, EM), profile), profile)

    def test_dash_density_warns_outside_strict(self):
        text = " ".join(
            "Clause %d %s joined by a dash %s keeps going." % (n, EM, EM)
            for n in range(4))
        for profile in ("work", "voice", "technical"):
            found = findings(text, profile)
            dash = [f for f in found if f["check"] == "banned-dash"]
            self.assertTrue(dash, profile)
            self.assertTrue(all(f["severity"] == "warning" for f in dash))

    def test_en_dash_prose_flagged_but_number_range_allowed(self):
        self.assertIn("banned-dash",
                      checks("The result %s a surprise %s held." % (EN, EN)))
        self.assertIn("banned-dash", checks("Pages 10%s20 cover setup." % EN))
        self.assertNotIn("banned-dash",
                         checks("Pages 10%s20 cover setup." % EN, "work"))

    def test_double_hyphen_flagged(self):
        self.assertIn("banned-dash", checks("The plan -- agreed last week -- starts Monday."))

    def test_dash_in_code_block_ignored(self):
        text = "Run the tool now.\n\n```\necho a %s b\n```\n" % EM
        self.assertNotIn("banned-dash", checks(text))

    def test_dash_in_inline_code_ignored(self):
        self.assertNotIn("banned-dash", checks("Use `a %s b` in the sample." % EM))

    def test_dash_line_number(self):
        found = findings("First line is fine.\nSecond line %s is not.\n" % EM)
        dash = [f for f in found if f["check"] == "banned-dash"]
        self.assertEqual(dash[0]["line"], 2)


class DensityTests(unittest.TestCase):
    def test_semicolon_density_flagged(self):
        text = ("The train was late; the platform was cold; the coffee "
                "was weak; nobody complained.")
        self.assertIn("semicolon-density", checks(text))

    def test_single_semicolon_quiet(self):
        text = ("The train was late; we waited on the platform and watched "
                "the rain run down the windows of the small station cafe.")
        self.assertNotIn("semicolon-density", checks(text))

    def test_triad_density_flagged(self):
        text = ("It is fast, simple, and clear. It feels calm, bright, and "
                "human. Teams want speed, trust, and focus every day.")
        self.assertIn("triad-density", checks(text))

    def test_single_triad_quiet(self):
        text = ("Breakfast was eggs, toast, and tea, eaten standing up in "
                "the kitchen while the radio gave the weather for the day.")
        self.assertNotIn("triad-density", checks(text))

    def test_exclamation_overuse_flagged(self):
        self.assertIn("exclamation-overuse",
                      checks("Great news! We won! Tell everyone!"))

    def test_single_exclamation_quiet(self):
        text = ("We won the contract! The team had worked on the bid for "
                "six weeks, through two rounds of questions from the buyer.")
        self.assertNotIn("exclamation-overuse", checks(text))


class VocabularyTests(unittest.TestCase):
    def test_stock_word_flagged(self):
        self.assertIn("stock-vocabulary",
                      checks("We will delve into the report tomorrow."))

    def test_stock_phrase_flagged(self):
        self.assertIn("stock-vocabulary",
                      checks("This stands as a testament to the team."))

    def test_stock_word_in_quotes_ignored(self):
        text = 'She mocked the phrase "delve into the tapestry" in class.'
        self.assertNotIn("stock-vocabulary", checks(text))

    def test_stock_word_in_url_ignored(self):
        text = "See https://example.com/delve-tapestry for the raw data."
        self.assertNotIn("stock-vocabulary", checks(text))

    def test_filler_transition_flagged_strict(self):
        self.assertIn("filler-transition",
                      checks("Additionally, the shop opens at nine."))

    def test_single_transition_quiet_in_work(self):
        text = "Additionally, we will deliver on Tuesday as agreed."
        self.assertNotIn("filler-transition", checks(text, "work"))

    def test_two_transitions_flagged_in_work(self):
        text = ("Additionally, we will deliver on Tuesday. Furthermore, "
                "the price stays fixed until June.")
        self.assertIn("filler-transition", checks(text, "work"))


class StagingTests(unittest.TestCase):
    def test_pause_and_point_flagged(self):
        self.assertIn("pause-and-point",
                      checks("Here's the thing: the bus never came."))

    def test_contrast_staging_flagged(self):
        self.assertIn("contrast-staging",
                      checks("It is not just a shop but a meeting place."))

    def test_restating_closer_flagged(self):
        text = "Sales rose in May. In conclusion, sales rose in May."
        self.assertIn("restating-closer", checks(text))

    def test_chat_residue_is_error_in_every_profile(self):
        for profile in check.PROFILES:
            with self.subTest(profile=profile):
                found = findings("As an AI, I cannot browse the web.", profile)
                residue = [f for f in found if f["check"] == "chat-residue"]
                self.assertTrue(residue)
                self.assertEqual(residue[0]["severity"], "error")

    def test_stock_closer_phrase_flagged(self):
        text = "Thank you for your continued partnership with us."
        self.assertIn("stock-closer", checks(text))

    def test_stock_closer_journey_flagged(self):
        text = "Thank you for being part of our journey so far."
        self.assertIn("stock-closer", checks(text))

    def test_stock_closer_thanks_noun_list_flagged(self):
        text = ("Thank you for your understanding, patience, and "
                "support during the move.")
        self.assertIn("stock-closer", checks(text))

    def test_plain_thanks_quiet(self):
        text = "Thanks for sending the invoice on Tuesday."
        self.assertNotIn("stock-closer", checks(text))

    def test_stock_closer_in_quotes_ignored(self):
        text = 'The draft ended with "continued partnership" again.'
        self.assertNotIn("stock-closer", checks(text))

    def test_meta_opening_flagged(self):
        text = "I am writing with an update about the report."
        self.assertIn("meta-opening", checks(text))

    def test_lead_with_decision_quiet(self):
        text = "The report will not be ready on Friday."
        self.assertNotIn("meta-opening", checks(text))

    def test_bold_label_start_flagged(self):
        self.assertIn("bold-label-start",
                      checks("**Speed:** The team ships weekly."))

    def test_emoji_heading_flagged(self):
        self.assertIn("emoji-heading",
                      checks("# %s Launch day\n\nWe ship on Monday." % ROCKET))

    def test_emoji_in_body_sentence_quiet(self):
        text = ("The children drew a rocket %s on the classroom wall and "
                "argued about where it should fly first." % ROCKET)
        self.assertNotIn("emoji-heading", checks(text))


class RhythmTests(unittest.TestCase):
    def test_uniform_sentence_band_flagged(self):
        text = ("The cat sat on the warm mat all afternoon long. "
                "Dogs barked at the gate when strangers walked past slowly. "
                "Rain tapped against the kitchen window during the whole evening. "
                "She folded the letter and placed it inside her bag. "
                "Buses rolled through town carrying workers home after long shifts. "
                "Night settled over fields while owls called from dark trees.")
        self.assertIn("sentence-uniformity", checks(text))

    def test_varied_sentences_quiet(self):
        text = (FIXTURES / "clean-human.txt").read_text(encoding="utf-8")
        self.assertNotIn("sentence-uniformity", checks(text))

    def test_repeated_openers_flagged(self):
        text = ("The shop opened early. The owner swept the step and put "
                "out crates of oranges for the morning crowd passing by. "
                "The till was empty. The first customer bought bread and "
                "eggs before walking home through the rain. Birds sang "
                "outside. The sign creaked in the wind.")
        self.assertIn("repeated-openers", checks(text))

    def test_stacked_hedges_flagged(self):
        text = "The change might possibly, perhaps, improve things somewhat."
        self.assertIn("stacked-hedges", checks(text))

    def test_single_hedge_quiet(self):
        text = "We may deliver on Friday if the road stays open."
        self.assertNotIn("stacked-hedges", checks(text, "work"))


class ResearchFlagTests(unittest.TestCase):
    def test_stock_enthusiasm_opener_flagged(self):
        text = ("Dear Hiring Manager,\n\nI am thrilled to apply for the "
                "coordinator role at your company.")
        self.assertIn("stock-enthusiasm-opener", checks(text, "work"))

    def test_plain_application_opener_quiet(self):
        text = ("Dear Hiring Manager,\n\nI am applying for the "
                "coordinator role because I run the rota for 18 staff.")
        self.assertNotIn("stock-enthusiasm-opener", checks(text, "work"))

    def test_trait_cluster_without_evidence_flagged(self):
        text = ("I am a dedicated, passionate, hardworking and "
                "detail-oriented team player who thrives under pressure.")
        self.assertIn("trait-without-evidence", checks(text, "work"))

    def test_trait_cluster_with_number_nearby_quiet(self):
        text = ("I am dedicated, organised and calm under pressure, and "
                "I trained 6 new reception staff last year.")
        self.assertNotIn("trait-without-evidence", checks(text, "work"))

    def test_single_trait_quiet(self):
        text = "I am organised and I keep the rota where everyone can see it."
        self.assertNotIn("trait-without-evidence", checks(text, "work"))

    def test_uniform_paragraphs_flagged(self):
        para = ("The team met on Monday to review the rota for the week "
                "ahead and agree who would cover the front desk each day.")
        text = "\n\n".join([para] * 4)
        self.assertIn("paragraph-uniformity", checks(text))

    def test_varied_paragraphs_quiet(self):
        text = (FIXTURES / "clean-human.txt").read_text(encoding="utf-8")
        self.assertNotIn("paragraph-uniformity", checks(text))

    def test_short_text_paragraphs_quiet(self):
        text = "One short note.\n\nAnother short note here."
        self.assertNotIn("paragraph-uniformity", checks(text))


class TechnicalTests(unittest.TestCase):
    def test_long_instruction_is_error(self):
        text = ("Open the settings panel and select the network option "
                "that matches the name printed on the label beside the "
                "router in the hall today.")
        found = findings(text, "technical")
        length = [f for f in found if f["check"] == "sentence-length"]
        self.assertTrue(length)
        self.assertEqual(length[0]["severity"], "error")
        self.assertIn("20", length[0]["message"])

    def test_description_limit_is_25(self):
        text = ("The panel shows the current network name and the signal "
                "strength for every room in the building during the whole "
                "working day today.")
        self.assertNotIn("sentence-length", checks(text, "technical"))

    def test_same_length_instruction_fails_where_description_passes(self):
        text = ("Open the panel and select the network name that matches "
                "the label printed beside the router in the hall during "
                "setup today now.")
        self.assertIn("sentence-length", checks(text, "technical"))

    def test_list_item_counts_as_instruction(self):
        text = ("- Attach the cable to the port marked with the blue dot "
                "on the back panel of the unit near the wall socket today.")
        self.assertIn("sentence-length", checks(text, "technical"))

    def test_long_sentence_only_warning_outside_technical(self):
        text = " ".join(["word"] * 55) + "."
        found = findings(text, "strict")
        length = [f for f in found if f["check"] == "sentence-length"]
        self.assertTrue(length)
        self.assertEqual(length[0]["severity"], "warning")


class FixtureTests(unittest.TestCase):
    def test_clean_human_passes_strict_untouched(self):
        text = (FIXTURES / "clean-human.txt").read_text(encoding="utf-8")
        found, stats = check.check_text(text, "strict")
        self.assertEqual(found, [])
        self.assertEqual(stats["banned_dashes"], 0)

    def test_tell_heavy_fails_strict_with_many_checks(self):
        text = (FIXTURES / "tell-heavy.md").read_text(encoding="utf-8")
        found, stats = check.check_text(text, "strict")
        self.assertGreater(stats["errors"], 0)
        present = {f["check"] for f in found}
        expected = {
            "banned-dash", "semicolon-density", "stock-vocabulary",
            "filler-transition", "pause-and-point", "contrast-staging",
            "restating-closer", "chat-residue", "bold-label-start",
            "emoji-heading", "triad-density", "stacked-hedges",
            "exclamation-overuse",
        }
        self.assertTrue(expected.issubset(present),
                        "missing: %s" % (expected - present))

    def test_work_email_clean_under_work_profile(self):
        text = (FIXTURES / "work-email.txt").read_text(encoding="utf-8")
        found, stats = check.check_text(text, "work")
        self.assertEqual(found, [])
        self.assertEqual(stats["errors"], 0)

    def test_unknown_profile_rejected(self):
        with self.assertRaises(ValueError):
            check.check_text("Hello there.", "nope")


class CliTests(unittest.TestCase):
    def test_exit_zero_clean_file(self):
        result = run_cli([str(FIXTURES / "clean-human.txt")])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("clean", result.stdout)

    def test_exit_one_warnings_only(self):
        result = run_cli(["--profile", "strict", "-"],
                         stdin="We will delve into the report tomorrow.")
        self.assertEqual(result.returncode, 1, result.stdout)

    def test_exit_two_errors(self):
        result = run_cli([str(FIXTURES / "tell-heavy.md")])
        self.assertEqual(result.returncode, 2, result.stdout)

    def test_stdin_without_dash_argument(self):
        result = run_cli([], stdin="As an AI, I cannot browse.")
        self.assertEqual(result.returncode, 2)
        self.assertIn("chat-residue", result.stdout)

    def test_json_mode_structure(self):
        result = run_cli(["--json", str(FIXTURES / "tell-heavy.md")])
        self.assertEqual(result.returncode, 2)
        report = json.loads(result.stdout)
        self.assertEqual(report["profile"], "work")
        self.assertEqual(report["summary"]["files"], 1)
        self.assertGreater(report["summary"]["errors"], 0)
        first = report["files"][0]["findings"][0]
        for key in ("check", "severity", "line", "message", "excerpt"):
            self.assertIn(key, first)

    def test_json_clean_exit_zero(self):
        result = run_cli(["--json", "-"], stdin="The bus came late today.")
        self.assertEqual(result.returncode, 0)
        report = json.loads(result.stdout)
        self.assertEqual(report["summary"]["errors"], 0)
        self.assertEqual(report["summary"]["warnings"], 0)

    def test_multiple_files(self):
        result = run_cli([str(FIXTURES / "clean-human.txt"),
                          str(FIXTURES / "work-email.txt")])
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_missing_file_exit_two(self):
        result = run_cli([str(FIXTURES / "does-not-exist.txt")])
        self.assertEqual(result.returncode, 2)

    def test_help_documents_profiles_and_limits(self):
        result = run_cli(["--help"])
        self.assertEqual(result.returncode, 0)
        for word in ("strict", "work", "voice", "technical", "Limits",
                     "Exit codes"):
            self.assertIn(word, result.stdout)

    def test_bad_profile_rejected_by_cli(self):
        result = run_cli(["--profile", "nope", "-"], stdin="Hello.")
        self.assertNotEqual(result.returncode, 0)


class UserAgnosticTests(unittest.TestCase):
    def test_default_profile_is_work_not_strict(self):
        self.assertEqual(check.DEFAULT_PROFILE, "work")
        found, _ = check.check_text(
            "The plan %s agreed last week %s starts Monday." % (EM, EM))
        self.assertNotIn("banned-dash", [f["check"] for f in found])

    def test_varied_currencies_pass_unflagged_equally(self):
        amounts = ["$1,840", "\u20ac1.840", "\u00a31,840", "\u00a5184,000",
                   "\u20b918,400", "\u20a6184,000", "R 1,840",
                   "1,840 dollars", "1,840 euros", "1,840 pounds",
                   "184,000 yen", "18,400 rupees", "1,840 rand",
                   "1,840 cedis", "1,840 shillings"]
        for amount in amounts:
            text = "The total is %s, payable on delivery on Tuesday." % amount
            self.assertEqual(findings(text, "work"), [], amount)

    def test_varied_date_and_time_formats_pass_unflagged(self):
        # The checker does no date parsing, so no format is guessed at
        # or charged. Ambiguous numeric dates pass through untouched.
        stamps = ["2026-01-13", "13/01/2026", "01/13/2026", "13.01.2026",
                  "13 January 2026", "January 13, 2026", "13 Jan 2026",
                  "17:00 UTC", "17:00 CET", "5pm EST", "17:00 JST",
                  "17:00 IST", "5.00 pm"]
        for stamp in stamps:
            text = "We will send the draft by %s on Tuesday." % stamp
            self.assertEqual(findings(text, "work"), [], stamp)

    def test_formulaic_writing_never_errors_in_default(self):
        # Fairness guard in code: correct, formulaic patterns that
        # writers in a second language often use are warnings at most
        # in the default profile, never errors.
        text = ("Additionally, I am writing to express my keen interest "
                "in the role. Furthermore, I would be grateful for the "
                "opportunity to discuss my application. Moreover, I "
                "remain available at your convenience.")
        found = findings(text, "work")
        self.assertTrue(found)
        self.assertTrue(all(f["severity"] == "warning" for f in found))

    def test_both_spelling_variants_flagged_equally(self):
        for word in ("revolutionize", "revolutionise", "utilize",
                     "utilise"):
            self.assertIn("stock-vocabulary",
                          checks("We will %s the process." % word, "work"),
                          word)


if __name__ == "__main__":
    unittest.main()
