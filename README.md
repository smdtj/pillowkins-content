# Pillowkins content

Live content for the Pillowkins iPhone app.

- `events.json`: seasonal events and the reward economy (`economy`, optional `economyB` for an A/B test).
  The app fetches it from `https://raw.githubusercontent.com/smdtj/pillowkins-content/main/events.json`
  (conditional request with ETag, at launch and on foreground, at most once an hour). Same schema as
  `Snoozies/Snoozies/Content/events.json` in the app repo. A file that fails validation is ignored by the app,
  which then keeps its cached or bundled copy.
- `privacy/`: the public privacy policy (GitHub Pages), generated from `docs/privacy-policy.md` in the app repo.
- `support/`: the public support page (App Store Support URL).

Contains no personal data. Analytics are not stored here.
