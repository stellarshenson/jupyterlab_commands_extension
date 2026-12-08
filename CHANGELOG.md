# Changelog

<!-- <START NEW CHANGELOG ENTRY> -->

## [1.1.28] - 2026-12-08

### Added

- The agent skill states that show, show me, display and open launch the target in a JupyterLab tab: a file through `docmanager:open`, a functional page or app through `workspace-page:open` at `<lab base>/proxy/<port>/`; a show request is the approval the ask-first rule requires
- The skill description triggers on "open or show a file or a web page in a tab"
- Two skill tests cover the show rule; they are red on the previous skill and green now

### Changed

- The skill's token rule and How-to lead are shorter (body 590 to 578 words), and the 2026-12-08 improve-skill certificate is appended

## [1.1.26] - 2026-11-13

### Changed

- Skip the PayPal donate link in the link check
- Limit relay registrations and drop closed tabs from the relay

## [1.1.24] - 2026-11-12

### Changed

- The default `allowedCommands` end with `audio:enable`, `audio:disable` and `audio:player` after the audio extension's rename; the README, the schema and CLI tests and the Galata spec follow

## [1.1.23] - 2026-11-09

### Changed

- `make publish` installs the built wheel before it runs the suite, so a release that changes the shipped agent skill passes its own gate (Makefile 1.49)

### Fixed

- The Galata CLI spec sends the download payload inside `contents.save`'s options object, so `file:download` receives real content

## [1.1.22] - 2026-11-09

### Changed

- Allow voice-capture:player in the default commands
- Remove voice-capture:play-file and voice-capture:stop-playback from the default commands
- Remove the `--list` flag; `jupyterlab-commands list` is the one route

## [1.1.21] - 2026-11-07

### Added

- Allow `voice-capture:stop-playback` in the default commands

## [1.1.20] - 2026-11-07

### Added

- Allow `voice-capture:play-file`, `voice-capture:enable` and `voice-capture:disable` in the default commands

### Changed

- Print each allowed command with its description in `jupyterlab-commands list` and `--list`

## [1.1.19] - 2026-11-05

### Added

- Allow `workspace-page:open` in the default commands
- Document the local web app recipe in the agent skill

## [1.1.17] - 2026-11-01

### Fixed

- Start the poll loop after the first register

## [1.1.16] - 2026-10-31

### Changed

- Add the jupyterlab discovery block of the template

## [1.1.15] - 2026-10-31

### Changed

- Require Python 3.12

## [1.1.14] - 2026-10-31

### Changed

- Bound pytest-cov in the dev group
- Apply the template files and packages the upgrade left out

## [1.1.12] - 2026-10-31

### Fixed

- Refresh the locked packages to JupyterLab 4.6.5
- Follow the scoped id of jupyterlab_galaxahub_motd_extension

## [1.1.11] - 2026-10-30

### Changed

- Raise the package floors; the extension template v4.6.5 and Makefile 1.46 were already current

### Fixed

- Take the scoped @stellarshenson/jupyterlab-commands-extension npm name

## [1.1.9] - 2026-10-29

### Added

- The agent skill carries a How-to section: six worked examples for the default-enabled commands, covering a new terminal with an optional folder, a notification, opening a file, a notebook with a named kernel, a browser file download, and a workspace reload

## [1.1.7] - 2026-10-29

### Added

- `jupyterlab-commands execute` accepts `--purpose` (at most 25 words) and `--owner`; both are optional in the CLI and required by the agent skill, and both are written to the execute audit line
- `workspace-ui:open` joins the default `allowedCommands` list

### Changed

- Each execute audit line now carries the optional purpose and the owner after the remote IP

## [1.1.5] - 2026-10-28

### Changed

- Every user-facing string passes through the JupyterLab translation bundle: command labels and captions, the palette category, the tab title, the table headers, the filter placeholder and the executor buttons; `@jupyterlab/translation` joins the runtime dependencies
- The Commands Reference widget loads when the tab is first opened instead of at application start, and the relay builds its URLs from the server connection settings

### Fixed

- `jlpm run lint:check` reports no warnings; the 17 eslint warnings the sources carried are cleared

## [1.1.4] - 2026-10-28

### Changed

- No functional change; the patch release re-publishes the 1.1.3 content with refreshed package metadata

## [1.1.3] - 2026-10-28

### Added

- Every `jupyterlab-commands execute` request writes one line to the JupyterLab server log: INFO on success, WARNING on refusal, timeout or failure, naming the command ID, the arguments cut at 500 characters, the elapsed milliseconds and the caller's remote IP; no token is ever logged
- The agent skill states the `file:download` path, destination and exit codes, names the Add to command executor remedy for an older saved allowlist, and carries its improvement certificate

### Changed

- The Commands Reference table uses a fixed layout with single-line cells, 10 px uppercase headers, a compact in-table Add button and the design system's filter field
- The table adapts to its own panel width: Description hides below 1100 px and Arguments below 900 px, while Command ID, Label and the action stay visible from 760 px up

### Fixed

- The Commands Reference table no longer scrolls sideways or stretches its rows when the panel narrows
- The lint and link CI gates no longer trip on the pm-tools tracker line ending or the placeholder hosts recorded in the defect tracker

## [1.1.1] - 2026-10-28

### Added

- `jupyterlab-commands execute file:download --args '{"path": "data/report.csv"}'` downloads a lab file in the browser tab that runs the relay, so the file lands on the user's computer; the path must exist and a folder is refused
- `file:download` joins the default `allowedCommands` list; a saved list keeps its own entries and gains the id through the Add to command executor button
- The agent skill triggers on downloading a lab file to the user's computer

## [1.0.18] - 2026-10-20

### Added

- `jupyterlab-commands activity` marks the server active in JupyterHub: it posts the hub notifier body to `$JUPYTERHUB_ACTIVITY_URL` with the hub API token, so an agent in a terminal with no browser tab keeps the session from being culled as idle while work runs
- Hub refusals (400, 403, 404) print the hub's own message; `--json` returns `{"ok": false, "status", "message"}`
- The agent skill triggers on keeping the JupyterHub session from being culled as idle

### Changed

- Tracker ids carry a subject code, for example `ACC-CLI-32-ACTIVITY`

## [1.0.17] - 2026-10-19

### Fixed

- The source distribution no longer includes the internal `tmp/` workflow files that 1.0.16 shipped; the wheel was not affected

## [1.0.16] - 2026-10-18

### Added

- `jupyterlab-commands` CLI with `list` and `execute`, running one allowed command in the selected browser tab
- Editable `allowedCommands` setting with vetted defaults, plus an **Add to command executor** button and document icon in the reference tab
- Agent skill for the CLI, shipped in the wheel
- Acceptance criteria and defect trackers under `docs/`

### Changed

- Package renamed to `jupyterlab_commands_extension` across PyPI, npm, the GitHub repository and plugin IDs
- Template upgraded to copier v4.6.5 and Makefile v1.46

### Fixed

- Token stays in the Authorization header: redirects are refused and loopback addresses bypass proxies
- Concurrent allowlist writes no longer drop a command added in another tab
- Relay selection stays with the most recently registered browser tab
- CLI matches typed base paths against listed server records and strips only the last Lab segment

<!-- <END NEW CHANGELOG ENTRY> -->
