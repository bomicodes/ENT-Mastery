"""Versioned entrypoint retaining all reviewed ENT Mastery v40.2 startup layers."""
import runtime_entry_pasha as production
from daily_path_integrity_v403 import install

# v50.1: new canonical topic (Eagle Syndrome). Installed first so the v40.3 text
# cleanup, the v47 textbook/OR-map validation, v49 bank indexing and the Daily Path
# index all see it as an ordinary topic.
from new_topic_eagle_v501 import install_eagle_topic_v501, install_eagle_refs_v501
EAGLE_TOPIC_V501 = install_eagle_topic_v501(production.runtime_entry.data,
                                            production.runtime_entry.app_mod)
# v99: new topics from the textbook gap review (same install pattern as Eagle).
from new_topics_v990 import install_new_topics_v990, install_new_topics_refs_v990
NEW_TOPICS_V990 = install_new_topics_v990(production.runtime_entry.data,
                                          production.runtime_entry.app_mod)

DAILY_PATH_INTEGRITY_V403 = install(production.runtime_entry.data,
                                    production.runtime_entry.app_mod)
app = production.app

# v47.0: textbook-style Deep Curriculum (physiology/pathophysiology sections, curated
# OR/case links) and the rebuilt foundation-to-mastery Daily Path.  Installed last so
# nothing later in the chain can override the new routes.
from textbook_curriculum_v470 import install_textbook_curriculum_v470
from learning_path_v470 import install_learning_path_v470
from concept_checks_v471 import install_concept_checks_v471
from textbook_refs_v472 import install_textbook_refs_v472
from guideline_currency_v480 import install_guideline_currency_v480
from clinical_challenge_vignettes_v490 import install_clinical_challenge_vignettes_v490
from clinical_challenge_rewrites_v491 import install_clinical_challenge_rewrites_v491
from concept_check_curveballs_v492 import install_concept_check_curveballs_v492
from staging_section_v500 import install_staging_v500
from progress_reset_v521 import install_progress_reset_v521
from interpretation_atlas_v530 import install_interpretation_atlas_v530
from exam_mode_v531 import install_exam_mode_v531
from interpretation_labs_v532 import install_interpretation_labs_v532
from quality_v540 import install_quality_v540
from offline_v541 import install_offline_v541
from accounts_admin_v550 import install_accounts_admin_v550
from welcome_v551 import install_welcome_v551
from srs_v560 import install_srs_v560
from anatomy_section_v510 import install_anatomy_cases_v510
from or_card_fixes_v511 import install_or_card_fixes_v511
from anatomy_atlas_xref_v512 import install_anatomy_atlas_fixes_v512, install_or_atlas_fixes_v512
from anatomy_atlas_plates_v544 import install_anatomy_atlas_plates_v544

TEXTBOOK_CURRICULUM_V470 = install_textbook_curriculum_v470(
    production.runtime_entry.data, production.runtime_entry.app_mod, app)
# v47.1: replace the 309 templated Concept Checks before the Daily Path indexes them.
CONCEPT_CHECKS_V471 = install_concept_checks_v471(production.runtime_entry.data)
TEXTBOOK_XREF_V472 = install_textbook_refs_v472(production.runtime_entry.data, app)
EAGLE_REFS_V501 = install_eagle_refs_v501(production.runtime_entry.data)
NEW_TOPICS_REFS_V990 = install_new_topics_refs_v990(production.runtime_entry.data)
GUIDELINE_CURRENCY_V480 = install_guideline_currency_v480(production.runtime_entry.data)
VIGNETTES_V490 = install_clinical_challenge_vignettes_v490(production.runtime_entry.data, production.runtime_entry.app_mod)
REWRITES_V491 = install_clinical_challenge_rewrites_v491(production.runtime_entry.data, production.runtime_entry.app_mod)
CC_CURVEBALLS_V492 = install_concept_check_curveballs_v492(production.runtime_entry.data)
STAGING_V500 = install_staging_v500(production.runtime_entry.data, app)
PROGRESS_RESET_V521 = install_progress_reset_v521(app)
ANATOMY_ATLAS_V512 = install_anatomy_atlas_fixes_v512(production.runtime_entry.data)
ANATOMY_PLATES_V544 = install_anatomy_atlas_plates_v544(production.runtime_entry.data, production.runtime_entry.app_mod)
ANATOMY_CASES_V510 = install_anatomy_cases_v510(production.runtime_entry.data, production.runtime_entry.app_mod, app)
OR_CARD_FIXES_V511 = install_or_card_fixes_v511(production.runtime_entry.data)
OR_ATLAS_V512 = install_or_atlas_fixes_v512(production.runtime_entry.data)
INTERPRETATION_ATLAS_V530 = install_interpretation_atlas_v530(production.runtime_entry.data)
INTERPRETATION_LABS_V532 = install_interpretation_labs_v532(production.runtime_entry.data, app)
EXAM_MODE_V531 = install_exam_mode_v531(app, production.runtime_entry.data, production.runtime_entry.app_mod)
QUALITY_V540 = install_quality_v540(app, production.runtime_entry.data, production.runtime_entry.app_mod)
OFFLINE_V541 = install_offline_v541(app, production.runtime_entry.data, production.runtime_entry.app_mod)
ACCOUNTS_ADMIN_V550 = install_accounts_admin_v550(app, production.runtime_entry.data, production.runtime_entry.app_mod)
WELCOME_V551 = install_welcome_v551(app, production.runtime_entry.data, production.runtime_entry.app_mod)
from concept_check_review_registry_v600 import apply_concept_check_review_registry_v600
import db as _db_v67
def _db_reset_v67(exc=None):
    _db_v67.reset_request_connection_state()
# Registered directly: audits may import this module after the app has served requests.
_td_v67 = app.teardown_request_funcs.setdefault(None, [])
if not any(getattr(f, '__name__', '') == '_db_reset_v67' for f in _td_v67):
    _td_v67.append(_db_reset_v67)
from bank_fixes_v640 import install_bank_fixes_v640
BANK_FIXES_V640 = install_bank_fixes_v640(production.runtime_entry.data)
from tgdc_update_v770 import install_tgdc_update_v770
TGDC_UPDATE_V770 = install_tgdc_update_v770(production.runtime_entry.data, production.runtime_entry.app_mod)
from deepcurr_additions_v940 import install_deepcurr_additions_v940
DEEPCURR_ADDITIONS_V940 = install_deepcurr_additions_v940(production.runtime_entry.data)
from question_dedupe_v690 import install_question_dedupe_v690
QUESTION_DEDUPE_V690 = install_question_dedupe_v690(production.runtime_entry.data)
from question_dedupe_v690 import install_retired_redirects_v690
install_retired_redirects_v690(app)
REVIEW_REGISTRY_V600 = apply_concept_check_review_registry_v600(production.runtime_entry.data, production.runtime_entry.app_mod)
SRS_V560 = install_srs_v560(app, production.runtime_entry.data, production.runtime_entry.app_mod)
from or_cards_v620 import install_or_cards_v620
OR_CARDS_V620 = install_or_cards_v620(production.runtime_entry.data, production.runtime_entry.app_mod)
from or_cards_v630 import install_or_cards_v630
OR_CARDS_V630 = install_or_cards_v630(production.runtime_entry.data, production.runtime_entry.app_mod)
from or_cards_v740 import install_or_cards_v740
OR_CARDS_V740 = install_or_cards_v740(production.runtime_entry.data, production.runtime_entry.app_mod)
from or_cards_v980 import install_or_cards_v980
OR_CARDS_V980 = install_or_cards_v980(production.runtime_entry.data, production.runtime_entry.app_mod)
from or_cards_v990 import install_or_cards_v990, install_or_steps_v990
OR_CARDS_V990 = install_or_cards_v990(production.runtime_entry.data, production.runtime_entry.app_mod)
from or_indications_v760 import install_or_indications_v760
OR_INDICATIONS_V760 = install_or_indications_v760(production.runtime_entry.data)
from or_steps_v840 import install_or_steps_v840
import or_steps_hn_v850
OR_STEPS_V840 = install_or_steps_v840(production.runtime_entry.data, extra=[or_steps_hn_v850])
from or_dedupe_v690 import install_or_dedupe_v690
OR_DEDUPE_V690 = install_or_dedupe_v690(app, production.runtime_entry.data, production.runtime_entry.app_mod)
from or_merge_v610 import install_or_merge_v610
OR_MERGE_V610 = install_or_merge_v610(app, production.runtime_entry.data, production.runtime_entry.app_mod)
from search_group_v690 import install_search_group_v690
SEARCH_GROUP_V690 = install_search_group_v690(app, production.runtime_entry.app_mod)
from teachback_v810 import install_teachback_v810
install_teachback_v810(app)
from concept_pictures_v1040 import install_concept_pictures_v1040
CONCEPT_PICTURES_V1040 = install_concept_pictures_v1040(production.runtime_entry.data, production.runtime_entry.app_mod, app)
from staging_dedupe_v105 import install_staging_dedupe_v105
STAGING_DEDUPE_V105 = install_staging_dedupe_v105(production.runtime_entry.app_mod)
from search_rank_v700 import install_search_rank_v700
SEARCH_RANK_V700 = install_search_rank_v700(production.runtime_entry.app_mod)
LEARNING_PATH_V470 = install_learning_path_v470(
    production.runtime_entry.data, production.runtime_entry.app_mod, app)
from or_card_fixes_v860 import install_or_card_fixes_v860
OR_CARD_FIXES_V860 = install_or_card_fixes_v860(production.runtime_entry.data)
from or_steps_iowa_v900 import install_or_steps_iowa_v900
OR_STEPS_IOWA_V900 = install_or_steps_iowa_v900(production.runtime_entry.data)
from or_images_v880 import install_or_images_v880
OR_IMAGES_V880 = install_or_images_v880(production.runtime_entry.data)
OR_STEPS_V990 = install_or_steps_v990(production.runtime_entry.data)
