# Project Tracks

This file tracks all major tracks for the project. Each track has its own detailed plan in its respective folder.

<!-- conductor-automation-index:start -->
## Automation Index

| Track | Status | Priority | Source Access | Depends On | Blocks | Parallel Group | CI | Review | Merge |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `migrate_to_pixi_20260622` | `legacy_complete` | `legacy` | `not_applicable` | `-` | `translation_agents_20260622` | `foundation` | `not_started` | `codex_legacy_review_completed` | `legacy_unverified` |
| `translation_agents_20260622` | `legacy_complete` | `legacy` | `not_applicable` | `migrate_to_pixi_20260622` | `ontology_network_20260623, language_candidate_tracks` | `foundation` | `not_started` | `codex_legacy_review_completed` | `legacy_unverified` |
| `research_validation_20260801` | `in_progress` | `P0` | `mixed_public_and_restricted_metadata_only` | `conductor_validation_20260623, translation_agents_20260622, ontology_network_20260623:phase_1_registry_contract` | `language_candidate_tracks` | `research-validation` | `remote_passing` | `codex_closeout_reviewed_remote_checks_passed_pr_merged_G2_and_empirical_gates_retained` | `merged` |
| `conductor_validation_20260623` | `archived` | `P0` | `not_applicable` | `migrate_to_pixi_20260622, translation_agents_20260622` | `ontology_network_20260623, all_future_conductor_tracks` | `conductor-validation` | `not_applicable` | `archive_review_completed` | `not_applicable` |
| `ontology_network_20260623` | `archived` | `P0` | `mixed_network_sources` | `conductor_validation_20260623:phase_1_metadata_schema, translation_agents_20260622` | `umls_metathesaurus_integration_20260623, snomed_ct_integration_20260623, meddra_integration_20260623, icd10_integration_20260623, icd11_integration_20260623, loinc_integration_20260623, mesh_integration_20260623, orphanet_integration_20260623, omim_integration_20260623, decipher_integration_20260623, fma_integration_20260623, pato_integration_20260623, mp_integration_20260623, upheno_integration_20260623, efo_integration_20260623, do_integration_20260623, oncotree_integration_20260623, lddb_integration_20260623` | `ontology-network` | `not_applicable` | `archive_review_completed` | `blocked` |
| `umls_metathesaurus_integration_20260623` | `archived` | `P2` | `license_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `not_applicable` | `archive_review_completed` | `not_applicable` |
| `snomed_ct_integration_20260623` | `archived` | `P2` | `license_or_affiliate_release_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `not_applicable` | `archive_review_completed` | `not_applicable` |
| `meddra_integration_20260623` | `archived` | `P2` | `subscription_or_license_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `not_applicable` | `archive_review_completed` | `not_applicable` |
| `icd10_integration_20260623` | `archived` | `P2` | `public_or_national_variant_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `not_applicable` | `archive_review_completed` | `not_applicable` |
| `icd11_integration_20260623` | `phase_0_implemented_blocked` | `P1` | `public_api_terms_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `loinc_integration_20260623` | `phase_0_implemented_blocked` | `P2` | `free_account_license_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `mesh_integration_20260623` | `phase_0_implemented_blocked` | `P1` | `public_download_terms_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `orphanet_integration_20260623` | `phase_0_implemented_blocked` | `P1` | `public_download_terms_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `omim_integration_20260623` | `phase_0_implemented_blocked` | `P2` | `api_key_or_license_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `decipher_integration_20260623` | `phase_0_implemented_blocked` | `P2` | `permission_or_api_terms_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `fma_integration_20260623` | `phase_0_implemented_blocked` | `P3` | `public_ontology_terms_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `subagent_review_completed_fixes_applied` | `not_opened` |
| `pato_integration_20260623` | `phase_0_implemented_blocked` | `P1` | `open_ontology_download_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `mp_integration_20260623` | `phase_0_implemented_blocked` | `P1` | `open_ontology_download_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `upheno_integration_20260623` | `phase_0_implemented_blocked` | `P1` | `open_ontology_download_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `efo_integration_20260623` | `phase_0_implemented_blocked` | `P1` | `open_ontology_download_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `do_integration_20260623` | `phase_0_implemented_blocked` | `P1` | `open_ontology_download_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `oncotree_integration_20260623` | `phase_0_implemented_blocked` | `P1` | `open_api_terms_review_required` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `codex_review_completed` | `not_opened` |
| `lddb_integration_20260623` | `phase_0_implemented_blocked` | `P3` | `source_authority_and_access_unknown` | `translation_agents_20260622, ontology_network_20260623:phase_1_registry_schema` | `ontology_network_20260623:phase_3_identifier_network, ontology_network_20260623:phase_4_non_translation_outputs` | `ontology-source-governance` | `local_passing` | `subagent_review_completed_fixes_applied` | `not_opened` |
| `conflict_detection_20261229` | `in_progress` | `P1` | `open` | `migrate_to_pixi_20260622, conductor_validation_20260623` | `-` | `read-only-conflict-detection` | `not_started` | `pending_independent_review` | `not_opened` |
<!-- conductor-automation-index:end -->

---

## [x] Track: Migrate project environment and automation workflows from uv/Makefile to pixi and configure code quality tools (ruff and vale)
*Link: [./tracks/migrate_to_pixi_20260622/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/migrate_to_pixi_20260622/)*

---

## [x] Track: Implement translation completeness audits and automated translation using LLM coding agents
*Link: [./tracks/translation_agents_20260622/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/translation_agents_20260622/)*


---

## [x] Track: Implement automated Conductor validation and lifecycle gates
*Link: [./tracks/conductor_validation_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/conductor_validation_20260623/)*

---

## [x] Track: Integrate UMLS Metathesaurus into terminology and translation support (archived — blocked on license_required)
*Link: [./tracks/umls_metathesaurus_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/umls_metathesaurus_integration_20260623/)*

---

## [x] Track: Integrate SNOMED CT into terminology and translation support (archived — blocked on license_or_affiliate_release_required)
*Link: [./tracks/snomed_ct_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/snomed_ct_integration_20260623/)*

---

## [x] Track: Integrate MedDRA into terminology and translation support (archived — blocked on subscription_or_license_required)
*Link: [./tracks/meddra_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/meddra_integration_20260623/)*

---

## [x] Track: Integrate ICD-10 into terminology and translation support (archived — blocked on public_or_national_variant_review_required)
*Link: [./tracks/icd10_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/icd10_integration_20260623/)*

---

## [ ] Track: Integrate ICD-11 into terminology and translation support
*Link: [./tracks/icd11_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/icd11_integration_20260623/)*

---

## [ ] Track: Integrate LOINC into terminology and translation support
*Link: [./tracks/loinc_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/loinc_integration_20260623/)*

---

## [ ] Track: Integrate MeSH into terminology and translation support
*Link: [./tracks/mesh_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/mesh_integration_20260623/)*

---

## [ ] Track: Integrate Orphanet into terminology and translation support
*Link: [./tracks/orphanet_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/orphanet_integration_20260623/)*

---

## [ ] Track: Integrate OMIM into terminology and translation support
*Link: [./tracks/omim_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/omim_integration_20260623/)*

---

## [ ] Track: Integrate DECIPHER into terminology and translation support
*Link: [./tracks/decipher_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/decipher_integration_20260623/)*

---

## [ ] Track: Integrate FMA into terminology and translation support
*Link: [./tracks/fma_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/fma_integration_20260623/)*

---

## [ ] Track: Integrate PATO into terminology and translation support
*Link: [./tracks/pato_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/pato_integration_20260623/)*

---

## [ ] Track: Integrate Mammalian Phenotype Ontology into terminology and translation support
*Link: [./tracks/mp_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/mp_integration_20260623/)*

---

## [ ] Track: Integrate uPheno into terminology and translation support
*Link: [./tracks/upheno_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/upheno_integration_20260623/)*

---

## [ ] Track: Integrate EFO into terminology and translation support
*Link: [./tracks/efo_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/efo_integration_20260623/)*

---

## [ ] Track: Integrate Disease Ontology into terminology and translation support
*Link: [./tracks/do_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/do_integration_20260623/)*

---

## [ ] Track: Integrate OncoTree into terminology and translation support
*Link: [./tracks/oncotree_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/oncotree_integration_20260623/)*

---

## [ ] Track: Integrate LDDB into terminology and translation support
*Link: [./tracks/lddb_integration_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/lddb_integration_20260623/)*

---

## [x] Track: Define ontology network outputs for terminology triangulation, validation, and downstream artifacts
*Link: [./tracks/ontology_network_20260623/](file:///C:/Users/60217257/OneDrive%20-%20Flinders/repos/biomedical/hpo-translations/conductor/tracks/ontology_network_20260623/)*

---

## [~] Track: Establish empirical validation for multilingual HPO translation and ontology evidence
*Link: [./tracks/research_validation_20260801/index.md](./tracks/research_validation_20260801/index.md)*

---

## [~] Track: Build a layered translation evidence, confidence, visualization, publication, and upstream-handoff platform
*Link: [./tracks/evidence_confidence_platform_20260812/index.md](./tracks/evidence_confidence_platform_20260812/index.md)*

---

## [~] Track: Enroll the received read-only conflict-detection caller
*Link: [./tracks/conflict_detection_20261229/index.md](./tracks/conflict_detection_20261229/index.md)*
