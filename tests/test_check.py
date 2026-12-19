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


def findings(text, profile="strict", forbidden_warm=()):
    found, _ = check.check_text(text, profile, forbidden_warm)
    return found


def checks(text, profile="strict", forbidden_warm=()):
    return [f["check"] for f in findings(text, profile, forbidden_warm)]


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
    # ASD-STE100 style limits, borrowed for technical writing only.
    # Every technical flag warns. None errors, because accuracy can
    # need a longer sentence and the checker cannot see the reason.
    ASD_CHECKS = {"technical-sentence-length", "technical-passive",
                  "technical-paragraph-length"}

    def test_long_instruction_warns_not_errors(self):
        text = ("Open the settings panel and select the network option "
                "that matches the name printed on the label beside the "
                "router in the hall today.")
        found = findings(text, "technical")
        length = [f for f in found
                  if f["check"] == "technical-sentence-length"]
        self.assertTrue(length)
        self.assertEqual(length[0]["severity"], "warning")
        self.assertIn("20", length[0]["message"])
        self.assertIn("instruction", length[0]["message"])

    def test_instruction_at_20_words_quiet_over_20_warns(self):
        words = ("Open the panel and select the network name that "
                 "matches the label beside the router in the hall "
                 "during setup").split()
        self.assertEqual(len(words), 20)
        self.assertNotIn("technical-sentence-length",
                         checks(" ".join(words) + ".", "technical"))
        self.assertIn("technical-sentence-length",
                      checks(" ".join(words + ["today"]) + ".",
                             "technical"))

    def test_description_limit_is_25(self):
        words = ("The panel shows the current network name and the "
                 "signal strength for every room in the building "
                 "during the whole working day for staff on site "
                 "today").split()
        self.assertEqual(len(words), 25)
        text = " ".join(words) + "."
        self.assertNotIn("technical-sentence-length",
                         checks(text, "technical"))
        over = " ".join(words + ["again"]) + "."
        found = [f for f in findings(over, "technical")
                 if f["check"] == "technical-sentence-length"]
        self.assertTrue(found)
        self.assertIn("25", found[0]["message"])
        self.assertIn("description", found[0]["message"])
        self.assertEqual(found[0]["severity"], "warning")

    def test_same_length_instruction_fails_where_description_passes(self):
        text = ("Open the panel and select the network name that matches "
                "the label printed beside the router in the hall during "
                "setup today now.")
        self.assertIn("technical-sentence-length",
                      checks(text, "technical"))

    def test_list_item_counts_as_instruction(self):
        text = ("- Attach the cable to the port marked with the blue dot "
                "on the back panel of the unit near the wall socket today.")
        self.assertIn("technical-sentence-length",
                      checks(text, "technical"))

    def test_passive_warns_in_technical_only(self):
        text = ("The file is saved by the tool after each edit. "
                "The result is shown on the panel.")
        found = [f for f in findings(text, "technical")
                 if f["check"] == "technical-passive"]
        self.assertEqual(len(found), 2)
        self.assertTrue(all(f["severity"] == "warning" for f in found))
        for profile in ("work", "voice", "strict"):
            self.assertNotIn("technical-passive",
                             checks(text, profile), profile)

    def test_active_and_plain_state_quiet_in_technical(self):
        text = ("Save the file after each edit. The panel is ready "
                "and the light is green. The tool shows the result.")
        self.assertNotIn("technical-passive", checks(text, "technical"))

    def test_paragraph_over_six_sentences_warns_in_technical(self):
        sent = "The panel shows one value."
        seven = " ".join([sent] * 7)
        six = " ".join([sent] * 6)
        found = [f for f in findings(seven, "technical")
                 if f["check"] == "technical-paragraph-length"]
        self.assertTrue(found)
        self.assertEqual(found[0]["severity"], "warning")
        self.assertIn("7 sentences", found[0]["message"])
        self.assertNotIn("technical-paragraph-length",
                         checks(six, "technical"))

    def test_asd_flags_never_fire_on_official_or_work_text(self):
        # An email about an outage is official writing, not technical
        # writing, even though the topic is technical. It runs under
        # the work profile, and no ASD flag may fire there. The same
        # text under technical does fire, which proves the scope.
        para = " ".join(
            ["The server was restarted by the team during the night "
             "and the service is checked by the tool every hour "
             "until the fault clears for every office in the region "
             "today."] * 7)
        official = ("Subject: Server outage and next update time\n\n"
                    "Dear Ms Patel,\n\n" + para +
                    "\n\nKind regards,\nAna")
        for profile in ("work", "voice", "strict"):
            present = self.ASD_CHECKS & set(checks(official, profile))
            self.assertEqual(present, set(), profile)
        present = self.ASD_CHECKS & set(checks(official, "technical"))
        self.assertEqual(present, self.ASD_CHECKS)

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
                     "Exit codes", "ASD-STE100", "not official",
                     "synonym"):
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


class GenreRound2Tests(unittest.TestCase):
    """Official, email, and resume flags. All warn only in work."""

    def assert_warns(self, text, name):
        found = [f for f in findings(text, "work") if f["check"] == name]
        self.assertTrue(found, name)
        self.assertTrue(all(f["severity"] == "warning" for f in found))

    def test_ceremonial_email_opener_flagged(self):
        self.assert_warns(
            "Subject: Roster for June\n\nHi Mateusz,\n\n"
            "I hope this email finds you well. The roster is attached.",
            "ceremonial-opener")

    def test_plain_email_opener_quiet(self):
        text = ("Subject: June roster, approval by Friday\n\n"
                "Hi Mateusz, the June roster is attached for approval.")
        self.assertNotIn("ceremonial-opener", checks(text, "work"))

    def test_vague_subject_flagged_only_when_subject_present(self):
        self.assert_warns("Subject: Quick question\n\nCan we move the call?",
                          "vague-subject")
        self.assert_warns("Subject: Official letter regarding important matter\n\nText.",
                          "vague-subject")
        self.assertNotIn("vague-subject",
                         checks("Quick question about the 40,000 yen invoice.", "work"))

    def test_specific_subject_quiet(self):
        text = "Subject: Invoice 184,000 yen, payment date needed\n\nPlease confirm."
        self.assertNotIn("vague-subject", checks(text, "work"))

    def test_repeated_sorry_flagged_over_two(self):
        text = ("Sorry the 1,840 rand refund is late. Sorry for the wait. "
                "We are sorry it took two calls. The refund lands Friday.")
        self.assert_warns(text, "repeated-sorry")

    def test_one_or_two_sorries_quiet(self):
        text = "Sorry the refund is late. We are sorry it took two calls."
        self.assertNotIn("repeated-sorry", checks(text, "work"))

    def test_responsible_for_bullet_flagged(self):
        text = "- Responsible for the weekly rota for 18 staff in Accra.\n- Trained 6 staff."
        self.assert_warns(text, "duty-bullet-opener")

    def test_verb_bullet_quiet(self):
        text = "- Built the weekly rota for 18 staff in Accra.\n- Trained 6 staff."
        self.assertNotIn("duty-bullet-opener", checks(text, "work"))

    def test_trait_stack_in_summary_flagged(self):
        text = ("Summary\n\nDedicated, passionate, hardworking and "
                "detail-oriented coordinator seeking a new challenge.")
        self.assert_warns(text, "summary-trait-stack")

    def test_summary_with_proof_quiet(self):
        text = ("Summary\n\nClinic coordinator, four years, rota for "
                "18 staff, missed appointments down from 14 to 9 percent.")
        self.assertNotIn("summary-trait-stack", checks(text, "work"))

    def test_repeated_bullet_opening_verbs_flagged(self):
        text = ("- Managed the front desk in Pune.\n"
                "- Managed bookings for 3 clinics.\n"
                "- Managed payments of 120,000 rupees a month.")
        self.assert_warns(text, "repeated-bullet-verbs")

    def test_varied_bullet_verbs_quiet(self):
        text = ("- Ran the front desk in Pune.\n"
                "- Booked visits for 3 clinics.\n"
                "- Reconciled payments of 120,000 rupees a month.")
        self.assertNotIn("repeated-bullet-verbs", checks(text, "work"))

    def test_ambiguous_numeric_date_flagged(self):
        self.assert_warns("Payment of 2,400 cedis is due on 03/04/2027.",
                          "ambiguous-numeric-date")

    def test_unambiguous_and_full_dates_quiet(self):
        for stamp in ("13/04/2027", "04/13/2027", "3 April 2027",
                      "April 3, 2027", "2027-04-03"):
            text = "Payment of 2,400 cedis is due on %s." % stamp
            self.assertNotIn("ambiguous-numeric-date", checks(text, "work"), stamp)

    def test_salutation_close_mismatch_flagged_both_ways(self):
        self.assert_warns(
            "Dear Sir or Madam,\n\nThe fee is 900 shillings.\n\nYours sincerely,\nAmina",
            "salutation-close-mismatch")
        self.assert_warns(
            "Dear Ms Okafor,\n\nThe fee is 900 shillings.\n\nYours faithfully,\nAmina",
            "salutation-close-mismatch")

    def test_matched_salutation_close_quiet(self):
        for text in (
                "Dear Sir or Madam,\n\nThe fee is due.\n\nYours faithfully,\nAmina",
                "Dear Ms Okafor,\n\nThe fee is due.\n\nYours sincerely,\nAmina",
                "Dear Kenji,\n\nThe fee is due.\n\nSincerely yours,\nMarta"):
            self.assertNotIn("salutation-close-mismatch", checks(text, "work"), text)

    def test_wind_up_official_opener_flagged(self):
        self.assert_warns(
            "Please be advised that the office in Wellington closes on 3 April 2027.",
            "wind-up-opener")
        self.assert_warns(
            "It is important to note that the fee is 450 dollars.",
            "wind-up-opener")

    def test_decision_first_official_quiet(self):
        text = "The Wellington office closes on 3 April 2027. Staff move to Hamilton."
        self.assertNotIn("wind-up-opener", checks(text, "work"))

    def test_genre_flags_never_error_in_work(self):
        text = ("Subject: Update\n\nDear Sir or Madam,\n\n"
                "I hope this email finds you well. Please be advised that "
                "payment is due on 03/04/2027. Sorry. Sorry. Sorry.\n\n"
                "Yours sincerely,\nAmina")
        found = findings(text, "work")
        self.assertTrue(found)
        self.assertTrue(all(f["severity"] == "warning" for f in found))

    def test_sorry_discussed_not_apologised_quiet(self):
        text = ("One sorry is enough. Repeated sorry is a signal. "
                "Sorry or thanks, counted, tells you about the thread.")
        self.assertNotIn("repeated-sorry", checks(text, "work"))

    def test_non_consecutive_bullets_quiet(self):
        text = ("- Protect: the dates.\nSome prose between lists.\n"
                "- Protect: the amounts.\nMore prose here.\n"
                "- Protect: the names.")
        self.assertNotIn("repeated-bullet-verbs", checks(text, "work"))

    def test_wrapped_bullets_still_one_list(self):
        text = ("- Managed the front desk in Pune and the\n"
                "  morning rota for 9 drivers.\n"
                "- Managed bookings for 3 clinics.\n"
                "- Managed payments of 120,000 rupees a month.")
        self.assert_warns(text, "repeated-bullet-verbs")


class EmailPackRound1Tests(unittest.TestCase):
    """Email shape flags. All warn only, scoped so other genres stay put."""

    def assert_warns(self, text, name):
        found = [f for f in findings(text, "work") if f["check"] == name]
        self.assertTrue(found, name)
        self.assertTrue(all(f["severity"] == "warning" for f in found))

    def test_subject_line_does_not_replace_word_count(self):
        text = ("Subject: June roster approval\n\n"
                "Hi Ana, the roster is ready for Friday.")
        _, stats = check.check_text(text, "work")
        self.assertEqual(stats["words"], 12)

    def test_stock_closer_triad_flagged(self):
        for closer in (
                "Thank you for your understanding, patience, and partnership.",
                "Thanks for your patience, understanding and continued partnership.",
                "Thank you for your partnership, patience, and understanding."):
            text = ("Subject: Hall booking moves to 21 March\n\n"
                    "Hi Ana, the class moves to 21 March. " + closer)
            self.assert_warns(text, "stock-closer-triad")

    def test_two_stock_thanks_nouns_quiet(self):
        text = ("Subject: Hall booking moves to 21 March\n\n"
                "Hi Ana, the class moves to 21 March. "
                "Thanks for your patience and understanding.")
        self.assertNotIn("stock-closer-triad", checks(text, "work"))

    def test_intensified_apology_opener_flagged(self):
        for opener in ("I'm really sorry, but the class moves to 21 March.",
                       "We are so sorry the refund is late.",
                       "I sincerely apologise for the delay."):
            text = ("Subject: Class moves to 21 March\n\nHi Ana,\n\n"
                    + opener + " The fee carries over.")
            self.assert_warns(text, "intensified-apology-opener")

    def test_plain_sorry_and_later_sorry_quiet(self):
        plain = ("Subject: Class moves to 21 March\n\nHi Ana,\n\n"
                 "Sorry, the class moves to 21 March. The fee carries over.")
        later = ("Subject: Class moves to 21 March\n\nHi Ana,\n\n"
                 "The class moves to 21 March. I'm really sorry about "
                 "the short notice.")
        for text in (plain, later):
            self.assertNotIn("intensified-apology-opener",
                             checks(text, "work"), text)

    def test_subject_over_nine_words_flagged(self):
        text = ("Subject: Please approve the June roster for the "
                "Accra clinic team today\n\nHi Ana, the roster is ready.")
        self.assert_warns(text, "long-subject")

    def test_subject_at_nine_words_quiet(self):
        text = ("Subject: June roster for Accra clinic, approval by "
                "Friday please\n\nHi Ana, the roster is ready.")
        self.assertNotIn("long-subject", checks(text, "work"))

    def test_long_sentence_flagged_only_in_email_shape(self):
        sentence = " ".join(["word%d" % n for n in range(29)]) + "."
        email = "Subject: Roster approval by Friday\n\nHi Ana, " + sentence
        self.assert_warns(email, "email-sentence-length")
        self.assertNotIn("email-sentence-length",
                         checks("Hi Ana, " + sentence, "work"))

    def test_sentence_at_thirty_words_quiet_in_email(self):
        sentence = " ".join(["word%d" % n for n in range(28)]) + "."
        text = "Subject: Roster approval by Friday\n\nHi Ana, " + sentence
        self.assertNotIn("email-sentence-length", checks(text, "work"))


class EmailEthosTests(unittest.TestCase):
    """Coldness, stock warmth, core-word overrun, register mismatch.

    All warn only in every profile. Subject length is already covered
    by EmailPackRound1Tests (over nine words flags, nine is quiet);
    here it is only rechecked for severity.
    """

    def assert_warns(self, text, name):
        found = [f for f in findings(text, "work") if f["check"] == name]
        self.assertTrue(found, name)
        self.assertTrue(all(f["severity"] == "warning" for f in found))
        return found

    @staticmethod
    def body_words(count):
        # Sentences of ten plain words, no warm move anywhere, so the
        # core word count is exact and only the flag under test moves.
        tokens = ("clinic rota payment friday confirmed team office "
                  "hall booking driver").split()
        words = [tokens[n % len(tokens)] for n in range(count)]
        sentences = [" ".join(words[n:n + 10]).capitalize() + "."
                     for n in range(0, count, 10)]
        return " ".join(sentences)

    def test_cold_email_over_fifty_core_words_flagged(self):
        text = ("Subject: Invoice 184,000 yen, payment date\n\n"
                "Hi Kenji,\n\n" + self.body_words(60) + "\n\nRegards,\nMarta")
        self.assert_warns(text, "email-coldness")

    def test_cold_official_letter_flagged_without_subject(self):
        sentence = ("The fee of 2,400 cedis is due on 3 April 2027 "
                    "for the hall booking. ")
        text = ("Dear Ms Okafor,\n\n" + sentence * 4
                + "\n\nYours sincerely,\nAmina")
        self.assert_warns(text, "email-coldness")

    def test_warm_move_or_please_quiets_coldness(self):
        for opener in ("Thanks for sending the signed form on Tuesday. ",
                       "Sorry the 1,840 rand refund landed two days late. ",
                       "Please confirm the loading bay opens at eight. ",
                       "Welcome to the Accra clinic team, starting Monday. "):
            text = ("Subject: Hall booking moves to 21 March\n\n"
                    "Hi Ana,\n\n" + opener + self.body_words(60)
                    + "\n\nRegards,\nSam")
            self.assertNotIn("email-coldness", checks(text, "work"), opener)

    def test_short_transactional_email_quiet(self):
        text = ("Subject: Roster for June\n\nHi Mateusz,\n\n"
                + self.body_words(20) + "\n\nRegards,\nEwa")
        self.assertNotIn("email-coldness", checks(text, "work"))

    def test_long_non_email_without_warmth_quiet(self):
        self.assertNotIn("email-coldness",
                         checks(self.body_words(80), "work"))

    def test_stock_warmth_phrases_flagged_in_email_shape(self):
        phrases = (
            "I hope you are doing well.",
            "I hope all is well with you.",
            "Wishing you all the best with the move to Hamilton.",
            "Thank you so much for your continued support.",
            "Your loyalty means the world to us.",
            "We truly value your business.",
            "Please do not hesitate to contact me.",
            "Please reply at your earliest convenience.",
        )
        for phrase in phrases:
            text = ("Subject: Invoice 18,400 rupees, payment date\n\n"
                    "Hi Priya,\n\nThe invoice total stands at 18,400 "
                    "rupees for June. " + phrase + "\n\nRegards,\nJonas")
            self.assert_warns(text, "stock-warmth")

    def test_specific_thanks_and_quoted_stock_warmth_quiet(self):
        specific = ("Subject: Hall booking moves to 21 March\n\n"
                    "Hi Ana,\n\nThanks for unlocking the hall at seven "
                    "on Saturday. The class moves to 21 March."
                    "\n\nRegards,\nSam")
        quoted = ("Subject: Draft wording for review\n\nHi Ana,\n\n"
                  'The draft says "wishing you all the best" again. '
                  "Cut it.\n\nRegards,\nSam")
        for text in (specific, quoted):
            self.assertNotIn("stock-warmth", checks(text, "work"), text)

    def test_hesitate_with_contact_detail_quiet(self):
        text = ("Subject: Clinic rota for June\n\nHi Priya,\n\n"
                "Please do not hesitate to contact me at "
                "priya@example.org or on the clinic desk line."
                "\n\nRegards,\nJonas")
        self.assertNotIn("stock-warmth", checks(text, "work"))

    def test_stock_warmth_outside_email_shape_quiet(self):
        text = ("Wishing you all the best on your birthday, Lucia. "
                "The garden party starts at four and the cake is "
                "already in the fridge at home.")
        self.assertNotIn("stock-warmth", checks(text, "work"))

    def test_core_words_over_band_flagged_at_126_quiet_at_125(self):
        warm = "Thanks for the signed form. "
        for count, flagged in ((120, False), (121, True)):
            # Five warm words plus the filler puts core at 125, then 126.
            text = ("Subject: June roster approval by Friday\n\n"
                    "Hi Ana,\n\n" + warm + self.body_words(count)
                    + "\n\nRegards,\nSam")
            if flagged:
                found = self.assert_warns(text, "email-length-overrun")
                self.assertIn("126", found[0]["message"])
                self.assertIn("125", found[0]["message"])
            else:
                self.assertNotIn("email-length-overrun",
                                 checks(text, "work"))

    def test_long_letter_without_subject_no_overrun_flag(self):
        text = ("Dear Ms Okafor,\n\nThanks for the signed form. "
                + self.body_words(140) + "\n\nYours sincerely,\nAmina")
        self.assertNotIn("email-length-overrun", checks(text, "work"))

    def test_register_mismatch_greeting_signoff_flagged(self):
        cases = (
            "Hi Priya,\n\nThe 900 shillings fee is due Friday."
            "\n\nWarm regards,\nJonas",
            "Hey Jonas,\n\nThe hall opens at seven on Saturday."
            "\n\nYours faithfully,\nPriya",
            "Dear Dr Haddad,\n\nThe clinic rota starts on Monday."
            "\n\nCheers,\nSam",
            "Dear Professor Tan,\n\nThe fee is 450 dollars for June."
            "\n\nThanks!\nMarta",
            "Dear Sir or Madam,\n\nThe fee is 2,400 cedis for June."
            "\n\nBest,\nAmina",
        )
        for text in cases:
            self.assert_warns(text, "register-mismatch")

    def test_matched_registers_quiet(self):
        cases = (
            "Hi Priya,\n\nThe fee is due Friday.\n\nBest,\nJonas",
            "Hi Mateusz,\n\nThe roster is attached.\n\nKind regards,\nEwa",
            "Hello Lucia,\n\nThe chairs arrive Tuesday.\n\nRegards,\nSam",
            "Dear Ana,\n\nThe class moves to 21 March."
            "\n\nWarm regards,\nSam",
            "Dear Ms Okafor,\n\nThe fee is due.\n\nYours sincerely,\nAmina",
        )
        for text in cases:
            self.assertNotIn("register-mismatch", checks(text, "work"), text)

    def test_email_ethos_flags_warn_only_in_every_profile(self):
        text = ("Subject: Please approve the June roster for the "
                "Accra clinic team today\n\nHi Priya,\n\n"
                "I hope you are doing well. " + self.body_words(130)
                + "\n\nWarm regards,\nJonas")
        names = {"email-coldness", "stock-warmth", "email-length-overrun",
                 "register-mismatch", "long-subject"}
        for profile in check.PROFILES:
            found = [f for f in findings(text, profile)
                     if f["check"] in names]
            present = {f["check"] for f in found}
            # Stock warmth counts as attempted warmth, so coldness may
            # stay quiet here; the rest must fire and only ever warn.
            self.assertTrue(
                {"stock-warmth", "email-length-overrun",
                 "register-mismatch", "long-subject"}.issubset(present),
                (profile, present))
            self.assertTrue(
                all(f["severity"] == "warning" for f in found), profile)

    def test_negated_warm_moves_error_when_lock_forbids_them(self):
        cases = (
            ("thanks", "Thanks for sorting the invoice payment."),
            ("apology", "Sorry the hall booking moved to Tuesday."),
            ("greeting", "Hi Ana,\n\nThe hall booking moved to Tuesday."),
            ("well-wish", "Hope you are well. The hall opens Tuesday."),
        )
        for kind, text in cases:
            for profile in check.PROFILES:
                found = [f for f in findings(text, profile, (kind,))
                         if f["check"] == "negated-warmth"]
                self.assertTrue(found, (kind, profile))
                self.assertTrue(all(f["severity"] == "error" for f in found))

    def test_negated_warmth_quiet_when_not_forbidden_or_quoted(self):
        self.assertNotIn("negated-warmth", checks(
            "Thanks for sorting the invoice payment.", "work"))
        self.assertNotIn("negated-warmth", checks(
            'The draft says "thanks for sorting this" again.',
            "work", ("thanks",)))

    def test_forbidden_warmth_does_not_trigger_coldness_pressure(self):
        text = ("Subject: Invoice payment date\n\n"
                + self.body_words(60) + "\n\nRegards,\nMarta")
        found = checks(text, "work",
                       ("thanks", "apology"))
        self.assertNotIn("email-coldness", found)

    def test_cli_forbid_warm_repeatable(self):
        result = run_cli(
            ["--forbid-warm", "thanks", "--forbid-warm", "apology", "-"],
            "Thanks for the form. Sorry it arrived late.")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("negated-warmth", result.stdout)


if __name__ == "__main__":
    unittest.main()
