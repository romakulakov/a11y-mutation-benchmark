# Seeds — self-audit warrant (decision 2026-07-11)

Four author-written static apps (plain HTML/CSS/JS in dist/, no build step).
Each dir has: dist/, serve.json, and a warrant entry in manifest.yaml.

All seeds carry the **self-audit** warrant: author-written to the documented
behavior of APG / GOV.UK / USWDS patterns. This is required by the mutation
mechanism — behavioral mutants are addressed to tagged source lines
(`@mut:<OP>:<site>`), and seed logic follows the state-of-truth discipline
(state never read back from ARIA), which is what makes M3-class mutants
freeze ARIA while visuals keep working. Verbatim third-party code cannot
host that. Inherited audit applies only to the prototype's APG golden
references (companion work).

1. app1-apg-composition — APG-behavior composition: dialog, tabs, accordion,
   custom checkbox, hover card, ticker, hash router, validated form.
2. app2-todomvc — remediated TodoMVC class: managed focus + announcements.
3. app3-form — GOV.UK-pattern 3-step signup: error summary, per-field
   association, step title+focus management. M7 host.
4. app4-dashboard — async dashboard: router, aria-sort table, roving
   toolbar, confirm dialog, pausable live metric. M3/M6 host.

Warrant per seed: WCAG-EM-structured audit (incl. per-pattern keyboard-table
conformance) in ../audits/<app>.md, then the
clean battery with every finding dispositioned in manifest.yaml.

serve.json example:
{ "pages": ["/", "/settings"],
  "staging": { "/": "openSettingsDialog" } }
