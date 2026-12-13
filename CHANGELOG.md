# Changelog

All notable changes to this project are recorded here.

## [Unreleased]

### Added (2026-12-14 Frappe Flow)
- `frappe_flow`: the screens of Frappe Flow, the AI assistant in Frappe 16.60 and
  later (the `frappe.flow.chat` island on /flow and in the Desk panel). Its
  strings are not in frappe's POT, so about 570 of them showed in English; 588
  entries written by hand, with the terms frappe already uses (承認モード,
  ヘルパーモデル, メモリ, ナレッジベース). Add-only.
- `scripts/flow-strings.py`: lists the strings of Flow's screens the shipped
  file does not translate, for the frappe checkout of a bench. Run it after a
  Frappe update and add what it lists to the `frappe_flow` set.
- Override: Knowledge → ナレッジ (was 知識), to match ナレッジベース.
- Not translatable here: the hidden heading of frappe-ui's settings dialog
  (read by screen readers only) and the tool type shown as written in Flow's
  tool list.

### Added (2026-12-09 Lifegence Cloud standard apps)
- New version-16 sets for the standard apps of Lifegence Cloud: Frappe CRM,
  Helpdesk, Telephony, Wiki, LMS, Insights, Builder and Payments. CRM and
  Helpdesk follow the POTs of the versions running on our servers; Telephony,
  Wiki and Payments ship no POT, so theirs were generated with
  `bench generate-pot-file`.
- Strings identical to frappe/erpnext/hrms entries reuse those translations;
  the rest (about 7,800) were drafted with Gemini 2.5 Flash and flagged fuzzy.
  Entries that failed the placeholder check stay untranslated.
- `lifegence_cloud_extra`: strings these apps show but do not list in their
  POTs (DocType labels, front-end strings, newer versions), collected from a
  local bench with the full app set. Add-only.
- Sets for Lifegence's own apps (EventMeet, Lifegence Drive, Scanner,
  Marketing, Process Builder, the AI agent layer, SupplyGraph, the Japanese
  compliance and workplace apps, Chat Translate) that fill strings missing from
  the apps' own translations, written by hand. Product names, codes and naming
  series are left as they are.
- `translations/overrides/version-16.csv`: ナレッジベース (not 知識ベース),
  商談 for CRM deals, and the Helpdesk acknowledgement subject.
- Shipped file rebuilt: 35,489 entries (was 26,982). Five existing entries
  changed through load order (for example Capitalize → 大文字に変換).
- Review by Japanese users still to come.

### Changed (2026-11-24 version-16 refresh)
- Merged the version-16 sets with the current upstream version-16 POTs
  (frappe, erpnext, hrms, healthcare; lending from version-16-hotfix). Upstream
  had added strings since the 9/9 refresh: frappe +2,952, erpnext +2,344,
  hrms +96. Strings that upstream dropped were removed.
- 40 Frappe v16 email and login strings (account invitation, password reset,
  authenticator app setup, verification code, login alerts) translated by hand
  and reviewed; these were showing in English in the emails Frappe sends.
- The rest were drafted with Gemini 2.5 Flash and flagged fuzzy, as before.
  Five entries failed the placeholder check and stay untranslated.
- Shipped file rebuilt: 26,982 entries.

### Added (2026-11-16 Raven date formats)
- 12 Raven date and time patterns (`Do MMMM YYYY` → `YYYY年M月D日`, `h:mm A` →
  `Ah:mm`, …). Raven hard-codes English patterns; the change proposed to
  frappe/raven ("show dates and times in the user's language") passes them
  through `_()` and loads the dayjs locale, so these entries put dates in
  Japanese order. Until Raven ships that change they match nothing and change
  nothing on screen.

### Added (2026-11-16 Raven)
- **Raven** (The Commit Company's chat app) for version-16: `translations/raven/version-16/`
  (ja.po + ja.csv), 1,866 strings from the Raven v3.2.0 POT. Raven ships no
  Japanese. Draft by Lifegence with a Raven glossary (チャンネル, スレッド,
  ワークスペース, メンション, リアクション, ピン留め, …); placeholders, HTML and
  line breaks checked against the source. Review by Japanese users pending.
  Raven is add-only in the app CSV, so it never rewords a frappe/erpnext entry.

### Fixed (2026-09-29)
- CI: the validation step refused the padded source strings the build has
  emitted on purpose since 2026-09-08, so `main` and `version-15` had failed on
  every push. It now fails only on a padded key that has no stripped twin.

### Added (2026-09-29)
- `PRIVACY.md`, for the Frappe Cloud Marketplace listing.

### Added (2026-06-12 version-16 support)
- **Version-specific translation sets** under
  `translations/{app}/version-16/` (ja.po + ja.csv) for all five PO apps,
  seeded from the develop set via `msgmerge` against each app's `version-16`
  POT (`version-16-hotfix` for `lending`, which has no `version-16` branch).
  v16-specific gaps (frappe 48, erpnext 67, hrms 40) were AI-filled and
  flagged `#, fuzzy`; healthcare and lending needed no new strings.
- `deploy.sh --version <name>` — prefer `translations/{app}/<name>/ja.csv`,
  falling back to the develop-tracking CSV per app.
- `config.json` v2.1.0: `apps.{app}.versions` maps local version directories
  to upstream branches.
- `translate-all.sh` and `sync-csv.sh` now automatically cover
  `translations/{app}/version-*/ja.po` alongside the develop set.

### Changed (2026-06-12 upstream refresh)
- Refreshed `ja.po` for all five Crowdin-managed apps against the upstream
  POTs as of 2026-06-12 via `msgmerge --no-fuzzy-matching` (preserves
  existing translations and fuzzy flags, drops 253 obsolete strings).
  New strings translated: frappe 136, erpnext 785, hrms 35, lending 8
  (healthcare unchanged). AI-filled entries are flagged `#, fuzzy`; nine
  complex multi-line HTML/Jinja entries were translated manually.
- Regenerated the deployable `ja.csv` for the same apps via
  `scripts/sync-csv.sh`. Coverage is now 100 % across all five PO apps.
- README refresh procedure now uses `msgmerge` instead of `csv-to-po.py`:
  the CSV round-trip cannot carry fuzzy flags, so rebuilding PO from CSV
  would silently promote AI suggestions to approved translations.

### Added
- **PO-format translation files** (`translations/{app}/ja.po`) for the five
  Crowdin-managed apps: `frappe`, `erpnext`, `hrms`, `healthcare`, `lending`.
  PO is now the source of truth (matches upstream POT and Crowdin); CSV is
  regenerated from PO for bench deploy.
- **Refreshed `translations/{app}/ja.csv`** for the same five apps, derived
  from the new PO files. The deployable CSV picks up the AI-assisted coverage
  (≈ 99.9 %) so `scripts/deploy.sh` and `scripts/setup-locale.sh` carry the
  full Japanese surface to the bench, not just the legacy 15 - 80 %.
- `scripts/csv-to-po.py` — converts legacy `ja.csv` into gettext PO using the
  upstream `main.pot` as the authoritative source of msgids; applies glossary
  auto-fill on exact matches; emits a sub-POT of untranslated entries.
- `scripts/translate-po.py` — AI-fill empty `msgstr` via Gemini 2.5 Flash
  (default) or Anthropic Claude. Strict validation of placeholders, Jinja,
  newlines, Japanese bracket balance, and surrounding whitespace. All AI
  output is flagged `#, fuzzy` for proofreader review.
- `scripts/fixup-po.py` — post-pass that pads dropped leading/trailing
  whitespace in legacy translations and runs an AI strip-translate-reattach
  cycle for whitespace-bearing entries that the strict validator would
  otherwise reject.
- `scripts/translate-all.sh` — orchestrates `translate-po.py` over all
  Crowdin-managed apps.
- `scripts/po-to-csv.py` + `scripts/sync-csv.sh` — sync ja.po back into the
  Frappe legacy CSV shape consumed by the existing bench deploy scripts.
- `CHANGELOG.md` — this file.

### Changed
- `config.json` bumped to **v2.0.0**:
  - explicit `format` (`po` | `csv`) and `crowdin` (boolean) per app,
  - added `defaults.pot_root` for the upstream POT mirror location,
  - clarified app types (core / community).
- `README.md` rewritten around the **PO + Crowdin** workflow as the primary
  contribution path; legacy CSV / bench-deploy path is documented as the
  parallel track for `posawesome` and local-only forks.

### Removed
- `hospitality` app entry from `config.json` — its upstream repository
  (`aakvatech/Hotel-Management`) is no longer reachable (HTTP 404). The
  historical `translations/hospitality/ja.csv` is preserved in git history;
  the directory may be removed in a future release.

### Coverage snapshot (2026-05-01)

| App | Source strings | Coverage | AI-fuzzy |
|---|---:|---:|---:|
| frappe | 6,143 | 99.9% | 5,213 |
| erpnext | 9,350 | 100% | 5,981 |
| hrms | 2,216 | 100% | 1,982 |
| healthcare | 1,947 | 100% | 1,549 |
| lending | 967 | 100% | 198 |
| **TOTAL** | **20,623** | **99.9%** | **14,923** |

Eleven entries (long HTML / Jinja Print Format help blocks) remain untranslated;
they are left for human review on Crowdin. All five PO files validate cleanly
with `msgfmt --check`.

## 1.0.0 — 2026-03-09

### Added
- Initial release of the toolkit: legacy CSV translations for seven apps,
  glossary, AI translator (Anthropic Claude, CSV input), bench-deploy and
  validation scripts.
