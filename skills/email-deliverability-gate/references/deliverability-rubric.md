# Email Deliverability Gate — Deterministic Scoring Rubric

Audited offline via `python3 scripts/deliverability_gate.py` (stdlib Python 3, zero network calls, zero environment variable reads, read-only JSON output).

## Verdict Thresholds

| Verdict | Condition | Recommended Action |
|---|---|---|
| `SEND_READY` | `0` blockers, `< 3` warnings, and `score >= 80` | Safe for human review and Gmail draft staging (`create_draft`) |
| `REVISE` | `0` blockers, and either `score < 80` or `>= 3` warnings | Edit copy to clear warnings before staging |
| `HOLD` | Any blocker present | Do not stage or send until every blocker is resolved |

## Blockers (Automatic `HOLD`)

- `missing_recipient` (`-40`): `to` address is empty or missing `@`.
- `invalid_email` (`-50`, cold mode): `verification_status` is `invalid`, `undeliverable`, `disposable`, or `bounced`.
- `unfilled_placeholder` (`-35`): Subject or body still contains `{{...}}`, `[FIRST_NAME]`, `[COMPANY]`, `<NAME>`, `<COMPANY>`, `<TODO...>`, etc.
- `empty_subject` (`-25`): Subject line is blank.
- `deceptive_prefix` (`-25`, cold mode): Cold outreach starts with `Re:` or `Fwd:`.
- `empty_body` (`-40`): Message body is empty.

## Warnings (Score Penalties)

- `unverified_or_catch_all` (`-10`, cold mode): Recipient `verification_status` is `risky`, `catch_all`, `unknown`, or `unverified`.
- `long_subject` (`-8`): Subject exceeds `65` characters.
- `wordy_cold_subject` (`-6`, cold mode): Cold subject has more than `7` words.
- `all_caps_subject` (`-12`): Subject has `>= 6` letters with `> 70%` uppercase.
- `spam_punctuation` (`-10`): Subject contains `!!` or `$$`.
- `cold_email_too_long` (`-15`) / `slightly_long` (`-6`) / `too_short` (`-5`): Cold draft is `> 150`, `> 120`, or `< 30` words (target `50–115` words).
- `spam_trigger_words` (`-8` each, max `-24`): Phrases like `guaranteed`, `act now`, `100% free`, `risk-free`, `click here`.
- `generic_ai_phrasing` (`-6` each, max `-18`): Clichés like `I hope this email finds you well`, `just circling back`, `game-changer`, `synergy`.
- `too_many_links` (`-12`, cold mode): More than `1` URL inside a cold email.
- `missing_cta_question` (`-8`, cold mode): Missing low-friction `?` closing question.
- `missing_opt_out` (`-8`, cold mode): Missing plain-language opt-out phrase.
- `binding_commitment` (`-10`): Binding guarantee, liability acceptance, or discount approval requiring human confirmation.
