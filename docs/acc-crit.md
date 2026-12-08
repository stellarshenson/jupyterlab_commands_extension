# Acceptance Criteria - Commands Executor

What the command executor guarantees when a terminal runs a JupyterLab command: the browser tab owns the command registry and runs only allowlisted commands, the server relay forwards a request to the most recently registered tab, and the `jupyterlab-commands` CLI reports each failure with its own exit code.

## Authors

- `@kj` Konrad Jelen

## Package identity `RENAME`

Package, import and command names after the rename, and the installed extension registration.

- [x] `ACC-RENAME-1-IDENTITY` **Identity files use the new package name** - CRITICAL; `package.json`, `pyproject.toml`, `install.json` and the server-config file all name `jupyterlab_commands_extension`; tracked build, source, workflow and documentation files contain no occurrence of the pre-rename package name, and the journal keeps its historical entries.
  - evidence: package.json:2, pyproject.toml:6 and install.json:3 name jupyterlab_commands_extension; git grep over tracked build, source, workflow and documentation files excluding logs and .claude/JOURNAL.md exits 1 with no output
  - test: grep the identity files for both names and assert the new name is present and the old name is absent
  - test-tags: MANUAL
  - log: 2026-10-18T00:51:49Z @kj added
  - log: 2026-10-18T00:53:10Z @kj edited text "`package.json`, `pyproject.toml`, `install.json` and the server-config file all name `jupyterlab_commands_extension`; no tracked file mentions `jupyterlab_show_commands_reference_extension`." -> "`package.json`, `pyproject.toml`, `install.json` and the server-config file all name `jupyterlab_commands_extension`; tracked build, source, workflow and documentation files contain no `jupyterlab_show_commands_reference_extension`, and the journal keeps its historical entries."; test-tags "UNIT" -> "MANUAL"
  - log: 2026-10-18T00:53:20Z @kj closed
  - log: 2026-10-18T00:55:09Z @kj edited text "`package.json`, `pyproject.toml`, `install.json` and the server-config file all name `jupyterlab_commands_extension`; tracked build, source, workflow and documentation files contain no `jupyterlab_show_commands_reference_extension`, and the journal keeps its historical entries." -> "`package.json`, `pyproject.toml`, `install.json` and the server-config file all name `jupyterlab_commands_extension`; tracked build, source, workflow and documentation files contain no occurrence of the pre-rename package name, and the journal keeps its historical entries."
  - log: 2026-10-19T19:37:14Z @kj coded IDENTITY
- [x] `ACC-RENAME-2-REGISTER` **Extension registers under the new name** - CRITICAL; `jupyter labextension list` reports `jupyterlab_commands_extension` enabled OK, and `jupyter server extension list` validates the same package name.
  - evidence: logs/verify-pm-labextension.log:66 reports jupyterlab_commands_extension v1.0.11 enabled OK; logs/verify-pm-server-extension.log:53-55 reports the server extension enabled and 1.0.11 OK
  - test: run `jupyter labextension list` and `jupyter server extension list` and assert both name the extension and report OK
  - test-tags: MANUAL
  - log: 2026-10-18T00:51:49Z @kj added
  - log: 2026-10-18T00:53:10Z @kj edited test-tags "INTEGRATION" -> "MANUAL"
  - log: 2026-10-18T00:53:20Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded REGISTER
- [x] `ACC-RENAME-3-CONSOLE` **Console script points at the CLI** - HIGH; The wheel declares `jupyterlab-commands = "jupyterlab_commands_extension.cli:main"` and the installed `jupyterlab-commands --help` exits 0.
  - evidence: pyproject.toml:30-31 declares jupyterlab-commands = jupyterlab_commands_extension.cli:main; logs/test-galata.log:183 passed the --help test that asserts exit codes and token variables
  - test: run `jupyterlab-commands --help` and assert exit 0 and the exit-code epilog
  - test-tags: E2E
  - log: 2026-10-18T00:51:49Z @kj added
  - log: 2026-10-18T00:53:20Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded CONSOLE

## Allowed commands `ALLOW`

The `allowedCommands` setting: where it is edited, what it defaults to, and that an added command persists.

- [x] `ACC-ALLOW-4-SETTINGS` **Editable in the Settings Editor** - HIGH; The plugin `jupyterlab_commands_extension:plugin` shows `Allowed commands` as an editable array whose defaults include `docmanager:open` and `apputils:notify`.
  - evidence: logs/test-galata.log:223 passed should show the allowedCommands array in the settings editor; schema/plugin.json declares the allowedCommands array with 8 defaults
  - test: open the Settings Editor, select the plugin and assert the array field lists both default ids
  - test-tags: E2E
  - log: 2026-10-18T00:51:53Z @kj added
  - log: 2026-10-18T00:53:20Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded SETTINGS
- [x] `ACC-ALLOW-5-PERSIST` **Added command persists across a reload** - CRITICAL; Adding a command writes through `settings.set`; after a full page reload the same row still shows `Added` and its button is disabled.
  - evidence: logs/test-galata.log:211 passed should show the document icon and keep an added command after reload; the test asserts settings.set persistence and a disabled Added button after reload
  - test: add a command, reload the page, reopen the reference tab and assert the button says Added and is disabled
  - test-tags: E2E
  - log: 2026-10-18T00:51:53Z @kj added
  - log: 2026-10-18T00:53:20Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded PERSIST
- [x] `ACC-ALLOW-43-PAGE-OPEN` **workspace-page:open is allowed by default** - MEDIUM; workspace-page:open is in the default allowedCommands, so jupyterlab-commands --list shows it and execute runs it; the schema test holds it.
  - evidence: jupyterlab_commands_extension/tests/test_schema.py::test_default_allowed_commands_include_workspace_page_open passed in /home/lab/workspace/private/jupyterlab/jupyterlab_workspace_manager_extension/tmp/workflows/wm-page-policy/logs/close-commands-pytest.log (144 passed, 1 deselected); schema/plugin.json default carries workspace-page:open
  - test: assert workspace-page:open is in the schema default and the Galata CLI --list names it
  - test-tags: UNIT, E2E
  - log: 2026-11-04T22:59:16Z @kj added
  - log: 2026-11-04T23:01:40Z @kj closed
  - log: 2026-11-04T23:13:27Z @kj edited evidence "schema/plugin.json default carries workspace-page:open; tests/test_schema.py::test_default_allowed_commands_include_workspace_page_open passed in pytest 144 passed, 1 deselected" -> "jupyterlab_commands_extension/tests/test_schema.py::test_default_allowed_commands_include_workspace_page_open passed in /home/lab/workspace/private/jupyterlab/jupyterlab_workspace_manager_extension/tmp/workflows/wm-page-policy/logs/close-commands-pytest.log (144 passed, 1 deselected); schema/plugin.json default carries workspace-page:open"
- [-] `ACC-ALLOW-44-VOICE-CMDS` **Voice capture commands are allowed by default** - MEDIUM; voice-capture:play-file, voice-capture:enable and voice-capture:disable follow workspace-page:open at the end of the default allowedCommands, in that order; the schema test holds it
  - overridden-by: ACC-ALLOW-46-STOP-PLAYBACK
  - test: assert the last three schema/plugin.json allowedCommands defaults are voice-capture:play-file, voice-capture:enable, voice-capture:disable
  - test-tags: UNIT
  - log: 2026-11-07T12:47:49Z @kj added
  - log: 2026-11-07T12:48:02Z @kj closed: verified in 1.1.19 working tree
  - log: 2026-11-12T08:26:24Z @kj rejected: the source rename replaced the default ids with audio:enable, audio:disable and audio:player; evidence retired: jupyterlab_commands_extension/tests/test_schema.py::test_default_allowed_commands_end_with_the_voice_capture_commands failed on the old schema (/home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/mic/logs/cmds-allow-red.log, 1 failed, 1 passed) and passed after (/home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/mic/logs/cmds-allow-green.log, 2 passed); full suite /home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/mic/logs/cmds-pytest-deselect.log 147 passed, 1 deselected
- [-] `ACC-ALLOW-46-STOP-PLAYBACK` **voice-capture:stop-playback is allowed by default** - MEDIUM; voice-capture:stop-playback follows voice-capture:disable as the last default allowedCommands entry; the schema test holds it
  - overrides: ACC-ALLOW-44-VOICE-CMDS - voice-capture:stop-playback now follows voice-capture:disable at the end of the defaults
  - test: assert the last four schema/plugin.json allowedCommands defaults are voice-capture:play-file, voice-capture:enable, voice-capture:disable, voice-capture:stop-playback
  - test-tags: UNIT
  - log: 2026-11-07T14:15:39Z @kj added
  - log: 2026-11-07T14:15:49Z @kj closed: verified in 1.1.20 working tree
  - log: 2026-11-12T08:26:26Z @kj rejected: the source rename replaced the default ids with audio:enable, audio:disable and audio:player; evidence retired: jupyterlab_commands_extension/tests/test_schema.py::test_default_allowed_commands_end_with_the_voice_capture_commands failed on the old schema (/home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/stop/logs/cmds-allow-red.log, 1 failed, 1 passed) and passed after (/home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/stop/logs/cmds-allow-green.log, 2 passed); full suite /home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/stop/logs/cmds-pytest.log 148 passed
- [x] `ACC-ALLOW-48-AUDIO-IDS` **Audio commands are allowed by default** - MEDIUM; the default allowedCommands end with audio:enable, audio:disable and audio:player, in that order; the schema test holds it
  - evidence: test_schema.py asserts the last three schema defaults are audio:enable, audio:disable and audio:player; pytest test_schema.py test_cli.py 107 passed; the Galata spec lists the same
  - test: assert the last three schema/plugin.json allowedCommands defaults are audio:enable, audio:disable and audio:player
  - test-tags: UNIT
  - log: 2026-11-12T08:26:22Z @kj added
  - log: 2026-11-12T08:34:52Z @kj closed: shipped in 1.1.24

## Reference tab `PANEL`

The Commands Reference tab: its icon, its add button and the added state after a click.

- [x] `ACC-PANEL-6-ADD-BUTTON` **Add button on a row outside the allowlist** - HIGH; A row whose command id is not in `allowedCommands` renders an enabled button labelled `Add to command executor`.
  - evidence: logs/test-galata.log:211 passed the reload test; it asserts the Add button and data-command-id on a row outside the allowlist
  - test: open the reference tab and assert the first add button is visible and carries a data-command-id
  - test-tags: E2E
  - log: 2026-10-18T00:51:53Z @kj added
  - log: 2026-10-18T00:53:20Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded ADD-BUTTON
- [x] `ACC-PANEL-7-ADDED` **Added state after the click** - HIGH; Clicking the button changes its text to `Added`, disables it and appends the command id to `allowedCommands`.
  - evidence: logs/test-galata.log:211 passed the reload test; it clicks Add and asserts the Added text, the disabled state and the id in allowedCommands
  - test: click Add and assert the text, the disabled state and the id present in the setting
  - test-tags: E2E
  - log: 2026-10-18T00:51:53Z @kj added
  - log: 2026-10-18T00:53:20Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded ADDED
- [x] `ACC-PANEL-8-ICON` **Tab carries the document icon** - LOW; The reference tab title renders the `ui-components:text-editor` icon.
  - evidence: logs/test-galata.log:211 passed the reload test; the test asserts the tab svg with data-icon ui-components:text-editor
  - test: open the reference tab and assert the tab icon svg has data-icon ui-components:text-editor
  - test-tags: E2E
  - log: 2026-10-18T00:51:53Z @kj added
  - log: 2026-10-18T00:53:20Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded ICON
- [x] `ACC-PANEL-35-FIT` **Reference table fits without horizontal scroll** - HIGH; At every panel width from 760 px up the table's content area has no horizontal scrollbar and the fifth header, Command Executor, is fully visible
  - evidence: Python Playwright render of the widget markup at 1400/1100/1099/1000/900/899/800/760 px -> content scrollWidth equals clientWidth at every width and the Command Executor header fits everywhere (text slack 61.7/16.7/49.7/31.7/13.7/40.7/19.7/11.7 px)
  - test: render the widget markup at 760, 1000 and 1400 px in a browser and assert content.scrollWidth equals content.clientWidth
  - test-tags: E2E
  - log: 2026-10-28T21:12:23Z @kj added
  - log: 2026-10-28T21:36:11Z @kj closed
- [x] `ACC-PANEL-36-SINGLE-LINE` **One line per command row** - MEDIUM; Every cell renders its value on one line, truncated with an ellipsis and carrying the full value in its title attribute; no row is taller than 34 px at a 1400 px panel width
  - evidence: Playwright render of 200 rows at all eight widths -> every body row exactly 33 px (34 px with an inherited 1.4 line-height), every td computes white-space nowrap with ellipsis and keeps its title attribute
  - test: render 200 rows at 1400 px and assert every row height is at most 34 px and every cell computes white-space nowrap
  - test-tags: E2E
  - log: 2026-10-28T21:12:23Z @kj added
  - log: 2026-10-28T21:36:11Z @kj closed
- [x] `ACC-PANEL-37-ACTION` **Row action is a compact in-table button** - MEDIUM; The Add to command executor control is a 20 px high ghost button with 11 px text and a transparent background, right-aligned in the last column, and the Added state renders disabled at opacity 0.45
  - evidence: Playwright render of both states -> button height exactly 20 px, 11 px text, transparent background and border, right-aligned in the last column, disabled Added rows at opacity 0.45
  - test: render one row in each state and assert the button's height, computed colours, alignment and disabled attribute
  - test-tags: E2E
  - log: 2026-10-28T21:12:23Z @kj added
  - log: 2026-10-28T21:36:11Z @kj closed
- [x] `ACC-PANEL-38-FILTER` **Filter field follows the design system** - MEDIUM; The Filter commands input is 24 px high with a 2 px radius, a --jp-layout-color0 background and a --jp-brand-color1 focus border with no glow
  - evidence: Rendered header with JupyterLab's input.jp-mod-styled box-sizing (ui-components styling.css) -> input height 24 px, radius 2 px, --jp-layout-color0 background, focus border --jp-brand-color1 with box-shadow none
  - test: render the header and assert the input's computed height, radius, background and focus border colour
  - test-tags: E2E
  - log: 2026-10-28T21:12:23Z @kj added
  - log: 2026-10-28T21:36:11Z @kj closed
- [x] `ACC-PANEL-39-RESPONSIVE` **Columns adapt to the panel width** - HIGH; Below 1100 px of panel width the Description column is hidden and below 900 px the Arguments column is hidden, while Command ID, Label and the action column stay visible at every width from 760 px up
  - evidence: Playwright render at 1400/1100/1099/1000/900/899/800/760 px -> 5 columns at 1400 and 1100, 4 at 1099/1000/900, 3 at 899/800/760; Command ID, Label and the action column visible at every width, driven by the CSS container query
  - test: render at 1400, 1000 and 800 px and assert which column headers are visible
  - test-tags: E2E
  - log: 2026-10-28T21:12:23Z @kj added
  - log: 2026-10-28T21:36:11Z @kj closed

## Command line `CLI`

The `jupyterlab-commands` CLI: listing, executing, refusing, error codes and relay selection.

- [x] `ACC-CLI-9-LIST` **List prints the allowed command ids** - HIGH; `jupyterlab-commands list` prints one allowed command id per line.
  - overridden-by: ACC-CLI-45-LIST-DESC
  - evidence: test_cli.py::test_list_prints_each_allowed_command_with_its_description and test_the_list_flag_is_gone pass; 105 passed in /home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/release/logs/cli.log; the Galata spec 'list names the default allowed commands and their arguments' covers the subcommand
  - test: run `jupyterlab-commands list` against a registered tab and assert stdout is the allowed ids
  - test-tags: UNIT, E2E
  - log: 2026-10-18T00:51:57Z @kj added
  - log: 2026-10-18T00:53:23Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded LIST
  - log: 2026-11-09T07:17:27Z @kj amended text "`jupyterlab-commands --list` prints one allowed command id per line, and `list` is an alias for the flag." -> "`jupyterlab-commands list` prints one allowed command id per line."
  - log: 2026-11-09T07:17:27Z @kj edited test "run `--list` and `list` against a registered tab and assert stdout is the allowed ids" -> "run `jupyterlab-commands list` against a registered tab and assert stdout is the allowed ids"
  - log: 2026-11-09T07:17:27Z @kj edited evidence "logs/verify-pm-test.log:40-41 PASSED test_list_prints_the_allowed_commands and test_list_subcommand_is_an_alias_for_the_flag; logs/test-galata.log:170 passed the --list test" -> "test_cli.py::test_list_prints_each_allowed_command_with_its_description and test_the_list_flag_is_gone pass; 105 passed in /home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/release/logs/cli.log; the Galata spec 'list names the default allowed commands and their arguments' covers the subcommand"
- [x] `ACC-CLI-10-LIST-JSON` **JSON list carries command arguments** - HIGH; `jupyterlab-commands list --json` returns `allowed` and one entry per command whose `args` describe the registry arguments, for example `path: string`.
  - evidence: test_cli.py::test_list_json_carries_each_allowed_commands_argument_schema passes; 105 passed and jlpm test 23 passed in /home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/release/logs/cli.log
  - test: run `jupyterlab-commands list --json` and assert allowed ids and the args of docmanager:open and apputils:notify
  - test-tags: UNIT, E2E
  - log: 2026-10-18T00:51:57Z @kj added
  - log: 2026-10-18T00:53:23Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded LIST-JSON
  - log: 2026-11-09T07:17:30Z @kj amended text "`--list --json` returns `allowed` and one entry per command whose `args` describe the registry arguments, for example `path: string`." -> "`jupyterlab-commands list --json` returns `allowed` and one entry per command whose `args` describe the registry arguments, for example `path: string`."
  - log: 2026-11-09T07:17:30Z @kj edited test "run `--list --json` and assert allowed ids and the args of docmanager:open and apputils:notify" -> "run `jupyterlab-commands list --json` and assert allowed ids and the args of docmanager:open and apputils:notify"
  - log: 2026-11-09T07:17:30Z @kj edited evidence "logs/test-galata.log:170 passed --list names the default allowed commands and their arguments; logs/verify-pm-test.log:10-19 Jest 3 suites and 13 tests passed with allowlist.ts at 100 percent lines" -> "test_cli.py::test_list_json_carries_each_allowed_commands_argument_schema passes; 105 passed and jlpm test 23 passed in /home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/release/logs/cli.log"
- [x] `ACC-CLI-11-EXECUTE` **Execute runs an allowed command** - CRITICAL; `jupyterlab-commands execute <id> --args <json>` runs the command in the registered tab, prints its result and exits 0.
  - evidence: logs/test-galata.log:182 passed execute runs an allowed command and refuses one outside the allowlist; logs/verify-pm-test.log:45 PASSED test_a_successful_execute_prints_the_data
  - test: register a tab, execute apputils:notify with a message and assert the notification appears and the exit code is 0
  - test-tags: UNIT, E2E
  - log: 2026-10-18T00:51:57Z @kj added
  - log: 2026-10-18T00:53:23Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded EXECUTE
- [x] `ACC-CLI-12-REFUSE` **Execute refuses a command outside the allowlist** - HIGH; An id outside `allowedCommands` makes the CLI exit 4, print that the command is not in the browser allowlist, and never reach the browser.
  - evidence: logs/verify-pm-test.log:43 PASSED test_a_command_outside_the_allowlist_exits_4; logs/test-galata.log:182 passed the refusal with exit 4
  - test: execute settingeditor:open and assert exit 4 and the refusal text on stderr
  - test-tags: UNIT, E2E
  - log: 2026-10-18T00:51:57Z @kj added
  - log: 2026-10-18T00:53:23Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded REFUSE
- [x] `ACC-CLI-13-NO-CLIENT` **No registered client** - MEDIUM; With no browser tab registered, the CLI exits 3 and reports that no browser tab has registered with the relay.
  - evidence: logs/verify-pm-test.log:42 PASSED test_no_registered_client_exits_3
  - test: execute a command with no registered tab and assert exit 3 and the stderr message
  - test-tags: UNIT
  - log: 2026-10-18T00:51:57Z @kj added
  - log: 2026-10-18T00:53:23Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded NO-CLIENT
- [x] `ACC-CLI-14-NEWEST-TAB` **Most recently registered tab receives the request** - HIGH; With two tabs registered, the relay queues the request for the most recently registered tab only.
  - evidence: logs/verify-pm-test.log:120 PASSED test_the_most_recently_registered_client_receives_requests
  - test: register two clients, execute a command and assert only the second client receives the pending request
  - test-tags: UNIT
  - log: 2026-10-18T00:51:57Z @kj added
  - log: 2026-10-18T00:53:23Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded NEWEST-TAB
- [x] `ACC-CLI-15-TIMEOUT` **Execution timeout** - MEDIUM; When the browser does not answer, the relay raises `ExecutionTimeoutError` after the 30 second execution timeout and the CLI exits 5.
  - evidence: logs/verify-pm-test.log:114 PASSED test_execute_times_out_when_the_browser_does_not_answer
  - test: register a client that never posts a result and assert the timeout error after EXECUTION_TIMEOUT_S
  - test-tags: UNIT
  - log: 2026-10-18T00:51:57Z @kj added
  - log: 2026-10-18T00:53:23Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded TIMEOUT
- [x] `ACC-CLI-27-URL-MATCH` **Explicit --url matches a listed record** - HIGH; A loopback --url that matches a listed server record on loopback literals, port, scheme and base path uses the address and token from the record; a non-loopback --url keeps the typed URL and receives no ambient token.
  - evidence: logs/verify-final-test.log:127-129,145 PASSED test_an_explicit_url_matches_a_listed_record_and_uses_its_token, test_an_explicit_url_is_replaced_by_the_matched_records_address, test_a_remote_url_keeps_its_address_and_gets_no_ambient_token, test_the_matcher_requires_the_port_scheme_and_base_path
  - test: run pytest jupyterlab_commands_extension/tests/test_cli.py -q with a decoy record listed first and assert the matched record address and token reach the stub, and a remote URL keeps its address with no token
  - test-tags: UNIT
  - log: 2026-10-18T01:14:19Z @kj added
  - log: 2026-10-18T01:49:46Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded URL-MATCH
- [x] `ACC-CLI-28-PREFIX-MATCH` **Trailing-slash matching and multi-record refusal** - HIGH; JUPYTERHUB_SERVICE_PREFIX matches a record base_url with the trailing slash normalised on both sides; when several records are listed and none matches, the CLI exits 2 and prints every listed URL.
  - evidence: logs/verify-final-test.log:105,132-133 PASSED test_several_servers_without_a_matching_prefix_are_refused and test_the_service_prefix_matches_a_record_with_either_trailing_slash for both slash permutations
  - test: run pytest jupyterlab_commands_extension/tests/test_cli.py -q with both prefix and record slash permutations and with two unmatched records; assert the selected record, exit code 2 and both listed URLs
  - test-tags: UNIT
  - log: 2026-10-18T01:14:19Z @kj added
  - log: 2026-10-18T01:49:46Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded PREFIX-MATCH
- [x] `ACC-CLI-29-LOOPBACK` **Loopback address families** - HIGH; The record table maps localhost to 127.0.0.1 and [::1], 0.0.0.0 to 127.0.0.1 and :: to [::1]; _server_url uses the first literal and _match_listed_server accepts every literal the typed host can reach.
  - evidence: logs/verify-final-test.log:134-138,139-144 PASSED test_a_localhost_url_matches_every_loopback_family_record for 127.0.0.1, ::1, 0.0.0.0, :: and localhost; test_the_server_url_uses_the_first_reachable_literal; test_the_record_table_reaches_both_families_for_localhost
  - test: run pytest jupyterlab_commands_extension/tests/test_cli.py -q and assert a localhost URL matches records bound to 127.0.0.1, ::1, 0.0.0.0, :: and localhost, and the built URL uses 127.0.0.1 for localhost
  - test-tags: UNIT
  - log: 2026-10-18T01:14:19Z @kj added
  - log: 2026-10-18T01:49:46Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded LOOPBACK
- [x] `ACC-CLI-30-HELP` **Help content and colour-independent test** - MEDIUM; Top-level help names every environment variable and exit code; each subcommand prints one to three examples and every flag has help; the help test sets PYTHON_COLORS=0 so colour never changes the text; list help names --json for argument schemas.
  - evidence: logs/verify-final-test.log:146-147 PASSED test_list_json_carries_each_allowed_commands_argument_schema and test_help_names_variables_exit_codes_examples_and_flags, which sets PYTHON_COLORS=0
  - test: run pytest jupyterlab_commands_extension/tests/test_cli.py -q and assert the top-level help names the variables and exit codes, each subcommand prints examples, every flag has help, and list help names --json
  - test-tags: UNIT
  - log: 2026-10-18T01:14:19Z @kj added
  - log: 2026-10-18T01:49:46Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded HELP
- [x] `ACC-CLI-32-ACTIVITY` **activity posts to the JupyterHub activity route** - HIGH; jupyterlab-commands activity POSTs to JUPYTERHUB_ACTIVITY_URL one ISO timestamp ending in Z as last_activity and as servers[JUPYTERHUB_SERVER_NAME].last_activity; HTTP 200 exits 0 and prints the timestamp; HTTP 400, 403 and 404 exit 5 and print the hub message, an HTML error page prints only status and reason; --json prints ok, last_activity and server, or ok false with status and message; a missing variable or unreachable hub exits 2
  - evidence: pytest source tree (logs/activity-functional-pytest.log, 129 pass): FUNCTIONAL test_activity_subprocess_posts_to_the_hub_activity_route and test_activity_subprocess_prints_the_hub_refusal run python -m jupyterlab_commands_extension.cli activity --json against a stub hub; UNIT test_activity_posts_one_hub_activity_tick x4, test_activity_json_prints_the_sent_timestamp_and_server, test_activity_refusal_prints_the_hub_message x3, test_activity_json_refusal_prints_status_and_hub_message, test_activity_html_error_page_is_not_printed, test_activity_reports_another_hub_error_with_status_and_message, test_activity_outside_a_hub_lab_exits_2 x2, test_activity_with_an_unreachable_hub_exits_2, test_help_names_variables_exit_codes_examples_and_flags pass
  - test: stub hub: assert one POST to the activity URL with both last_activity fields equal, ending in Z and keyed by JUPYTERHUB_SERVER_NAME; 400, 403 and 404 JSON exit 5 with the hub message; an HTML page prints no <; each missing variable exits 2
  - test-tags: UNIT, FUNCTIONAL
  - log: 2026-10-19T18:11:04Z @kj added
  - log: 2026-10-19T18:16:04Z @kj closed
  - log: 2026-10-19T18:49:48Z @kj reopened: reopened: activity moves from the stock activity POST to the GalaxaHub 4.5.77 TTL keep-alive route; evidence retired: make test 1.0.19 (logs/activity-test.log): test_activity_posts_one_hub_activity_tick x4, test_activity_json_prints_the_sent_timestamp_and_server, test_activity_outside_a_hub_lab_exits_2 x2, test_activity_forbidden_names_the_missing_scope, test_activity_reports_another_hub_error_with_status_and_message, test_activity_with_an_unreachable_hub_exits_2, test_help_names_variables_exit_codes_examples_and_flags pass; 123 pytest and 16 jest pass
  - log: 2026-10-19T18:49:48Z @kj amended title "activity sends one hub activity tick" -> "activity calls the GalaxaHub TTL keep-alive route"; text "jupyterlab-commands activity POSTs one ISO timestamp ending in Z as last_activity and as servers[JUPYTERHUB_SERVER_NAME].last_activity to JUPYTERHUB_ACTIVITY_URL and prints it; --json prints ok, last_activity and server; missing URL or hub token exits 2; HTTP 403 exits 5 naming users:activity; unreachable hub exits 2." -> "jupyterlab-commands activity POSTs with no body to JUPYTERHUB_API_URL/extensions/ttl/users/<encoded JUPYTERHUB_USER>/keep-alive; registered true exits 0; registered false, HTTP 403 and HTTP 404 exit 5 and print the hub message, never an HTML page; --json prints ok, or ok false with status and message; a missing variable or unreachable hub exits 2"
  - log: 2026-10-19T18:49:49Z @kj edited test "run activity against a stub hub and assert one POST with both last_activity fields equal and keyed by JUPYTERHUB_SERVER_NAME, exit 2 for a missing URL or token, exit 5 with the scope message on 403" -> "stub hub: assert one POST with empty body to the encoded keep-alive path; registered false, 403 JSON, 403 HTML and 404 exit 5 with the hub message and no HTML; each missing variable exits 2"
  - log: 2026-10-19T18:49:56Z @kj closed: verified against a stub hub from the source tree
  - log: 2026-10-19T19:11:54Z @kj reopened; evidence retired: pytest 1.0.19 source tree (logs/activity-test.log): test_activity_posts_to_the_galaxahub_ttl_keep_alive_route x2, test_activity_json_prints_ok_and_registered, test_activity_not_registered_prints_the_hub_reason_and_exits_5 x2, test_activity_forbidden_prints_the_hub_message x2, test_activity_json_refusal_prints_status_and_hub_message, test_activity_forbidden_html_page_is_not_printed, test_activity_on_a_hub_without_the_route_exits_5, test_activity_outside_a_galaxahub_lab_exits_2 x3, test_activity_with_an_unreachable_hub_exits_2, test_help_names_variables_exit_codes_examples_and_flags pass; 128 pytest pass; reason: the Star Colonel decided activity calls the stock JupyterHub activity route and the GalaxaHub keep-alive variant is dropped
  - log: 2026-10-19T19:11:54Z @kj amended title "activity calls the GalaxaHub TTL keep-alive route" -> "activity posts to the JupyterHub activity route"; text "jupyterlab-commands activity POSTs with no body to JUPYTERHUB_API_URL/extensions/ttl/users/<encoded JUPYTERHUB_USER>/keep-alive; registered true exits 0; registered false, HTTP 403 and HTTP 404 exit 5 and print the hub message, never an HTML page; --json prints ok, or ok false with status and message; a missing variable or unreachable hub exits 2" -> "jupyterlab-commands activity POSTs to JUPYTERHUB_ACTIVITY_URL one ISO timestamp ending in Z as last_activity and as servers[JUPYTERHUB_SERVER_NAME].last_activity; HTTP 200 exits 0 and prints the timestamp; HTTP 400, 403 and 404 exit 5 and print the hub message, an HTML error page prints only status and reason; --json prints ok, last_activity and server, or ok false with status and message; a missing variable or unreachable hub exits 2"; reason: the Star Colonel decided activity calls the stock JupyterHub activity route and the GalaxaHub keep-alive variant is dropped
  - log: 2026-10-19T19:11:54Z @kj edited test "stub hub: assert one POST with empty body to the encoded keep-alive path; registered false, 403 JSON, 403 HTML and 404 exit 5 with the hub message and no HTML; each missing variable exits 2" -> "stub hub: assert one POST to the activity URL with both last_activity fields equal, ending in Z and keyed by JUPYTERHUB_SERVER_NAME; 400, 403 and 404 JSON exit 5 with the hub message; an HTML page prints no <; each missing variable exits 2"; reason: the Star Colonel decided activity calls the stock JupyterHub activity route and the GalaxaHub keep-alive variant is dropped
  - log: 2026-10-19T19:11:54Z @kj closed
  - log: 2026-10-19T19:39:27Z @kj edited test-tags "UNIT" -> "UNIT, FUNCTIONAL"; evidence "pytest source tree (logs/activity-stock-pytest.log): test_activity_posts_one_hub_activity_tick x4, test_activity_json_prints_the_sent_timestamp_and_server, test_activity_refusal_prints_the_hub_message x3, test_activity_json_refusal_prints_status_and_hub_message, test_activity_html_error_page_is_not_printed, test_activity_reports_another_hub_error_with_status_and_message, test_activity_outside_a_hub_lab_exits_2 x2, test_activity_with_an_unreachable_hub_exits_2, test_help_names_variables_exit_codes_examples_and_flags pass; 127 pytest pass" -> "pytest source tree (logs/activity-functional-pytest.log, 129 pass): FUNCTIONAL test_activity_subprocess_posts_to_the_hub_activity_route and test_activity_subprocess_prints_the_hub_refusal run python -m jupyterlab_commands_extension.cli activity --json against a stub hub; UNIT test_activity_posts_one_hub_activity_tick x4, test_activity_json_prints_the_sent_timestamp_and_server, test_activity_refusal_prints_the_hub_message x3, test_activity_json_refusal_prints_status_and_hub_message, test_activity_html_error_page_is_not_printed, test_activity_reports_another_hub_error_with_status_and_message, test_activity_outside_a_hub_lab_exits_2 x2, test_activity_with_an_unreachable_hub_exits_2, test_help_names_variables_exit_codes_examples_and_flags pass"; reason: the subprocess functional tests in test_integration.py now cover the item; the evidence names every passing test, unit and functional
- [-] `ACC-CLI-33-MARKER` **activity identifies itself to the hub** - MEDIUM; activity adds the query parameter source=jupyterlab-commands to JUPYTERHUB_ACTIVITY_URL, merged into an existing query and never duplicated, so the hub access log tells it from the lab notifier; headers, body, --json output and the success line are unchanged
  - related: ACC-CLI-32-ACTIVITY
  - test: stub hub: the path received ends in ?source=jupyterlab-commands on a plain URL, keeps an existing query and holds one source parameter
  - test-tags: UNIT, FUNCTIONAL
  - log: 2026-10-19T20:04:03Z @kj added
  - log: 2026-10-19T20:04:08Z @kj closed
  - log: 2026-10-19T20:06:35Z @kj rejected: the Star Colonel ruled the source marker a one-off trial only; activity pings carry no marker; evidence retired: pytest source tree 1.0.18 (logs/activity-marker-pytest.log, 134 pass): UNIT test_activity_adds_the_source_marker_once x3, test_activity_posts_one_hub_activity_tick x4, test_activity_bypasses_the_proxy, test_help_names_variables_exit_codes_examples_and_flags; FUNCTIONAL test_activity_subprocess_posts_to_the_hub_activity_route; test_skill_description_names_the_hub_session pass
- [x] `ACC-CLI-34-DOWNLOAD` **file:download starts a browser download** - HIGH; file:download starts a browser download of the lab file given by path; a missing file, a refused path and a folder return an error to the CLI; the command is in the default allowlist
  - evidence: Jest src/**tests**/file-download.spec.ts passes (make test: 20 tests, 4 suites); Galata ui-tests/tests/jupyterlab_commands_cli.spec.ts file:download download and missing-path tests pass (full suite 7 passed on wheel 1.0.22, JUPYTER_TEST_PORT=8903); pytest 132 passed; browser_check and pm-tools check docs/ --strict pass
  - test: register a tab, create a file through the contents API, execute file:download with its path and assert the download event fires and the exit code is 0; a missing path asserts exit 5 with an error on stderr
  - test-tags: UNIT, FUNCTIONAL
  - mechanism: 2026-10-28T14:59:16Z @kj the command resolves the path through the contents API and clicks a temporary anchor carrying the download attribute, the same lines as FileBrowserModel.download
  - log: 2026-10-28T14:59:16Z @kj added
  - log: 2026-10-28T16:01:17Z @kj closed
- [x] `ACC-CLI-45-LIST-DESC` **List prints each allowed command with its description** - HIGH; list prints one line per allowed command: the id padded to the longest id, then its caption, else its label, or (not registered in the tab); a line over 80 columns has its description cut to end in ...; --json carries description beside args
  - evidence: test_cli.py::test_list_prints_each_allowed_command_with_its_description and test_list_cuts_a_long_description_to_80_columns pass; 105 passed in /home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/release/logs/cli.log
  - overrides: ACC-CLI-9-LIST - list lines now carry the description after the id
  - test: run pytest test_cli.py list tests against a stub answer and test_relay.py with caption, label and bare commands
  - test-tags: UNIT
  - mechanism: 2026-11-07T12:47:49Z @kj Relay.client_status adds description, the caption else the label on one line, to each registered command; the CLI looks each allowed id up in commands
  - log: 2026-11-07T12:47:49Z @kj added
  - log: 2026-11-07T12:48:02Z @kj closed: verified in 1.1.19 working tree
  - log: 2026-11-09T07:17:33Z @kj amended text "list and --list print one line per allowed command: the id padded to the longest id, then its caption, else its label, or (not registered in the tab); a line over 80 columns has its description cut to end in ...; --json carries description beside args" -> "list prints one line per allowed command: the id padded to the longest id, then its caption, else its label, or (not registered in the tab); a line over 80 columns has its description cut to end in ...; --json carries description beside args"
  - log: 2026-11-09T07:17:33Z @kj edited evidence "test_cli.py::test_list_prints_each_allowed_command_with_its_description, test_list_cuts_a_long_description_to_80_columns, test_list_subcommand_is_an_alias_for_the_flag and test_relay.py::test_client_status_describes_each_command_by_caption_else_label failed on the old code (/home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/mic/logs/cmds-list-red.log, 4 failed) and pass in /home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/mic/logs/cmds-pytest-deselect.log (147 passed, 1 deselected); /home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/mic/logs/cmds-list-demo.log max line 80" -> "test_cli.py::test_list_prints_each_allowed_command_with_its_description and test_list_cuts_a_long_description_to_80_columns pass; 105 passed in /home/lab/workspace/private/jupyterlab/jupyterlab_voice_capture_extension/tmp/workflows/release/logs/cli.log"

## Authentication and token handling `GUARD`

Server authentication on every relay route and token handling by the CLI.

- [x] `ACC-GUARD-16-AUTH` **Every relay route requires authentication** - CRITICAL; A request with no authenticated user and a request with a wrong token both answer 403 on the register route.
  - evidence: logs/verify-pm-test.log:54 PASSED test_an_unauthenticated_request_is_rejected, :63 PASSED test_a_wrong_token_is_rejected_over_http, :126 every request handler requires authentication
  - test: call register with user=None and with a wrong token and assert 403 in both cases
  - test-tags: UNIT, INTEGRATION
  - log: 2026-10-18T00:52:00Z @kj added
  - log: 2026-10-18T00:53:27Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded AUTH
- [x] `ACC-GUARD-17-HEADER` **Token travels in the Authorization header** - CRITICAL; The CLI reads `JUPYTERHUB_API_TOKEN`, `JPY_API_TOKEN` or `JUPYTER_TOKEN` and sends `Authorization: token <value>`; `_clean_url` removes credentials and the token query before the request.
  - evidence: logs/verify-pm-test.log:38-39 PASSED test_the_environment_token_reaches_the_request and test_an_explicit_token_overrides_the_environment; cli.py _clean_url strips credentials and the query before the request
  - test: record requests to the stub and assert the Authorization header carries the token and the path carries none
  - test-tags: UNIT
  - log: 2026-10-18T00:52:00Z @kj added
  - log: 2026-10-18T00:53:28Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded HEADER
- [x] `ACC-GUARD-18-TOKEN-HIDDEN` **Token never printed** - CRITICAL; No CLI output, error or help text contains the token.
  - evidence: logs/test-galata.log:170,182,183 passed with expectNoToken on --list, --list --json, execute, refused execute and --help, asserting stdout and stderr contain no token
  - test: run --list, execute and --help against a recording stub and assert stdout and stderr contain no token
  - test-tags: E2E
  - log: 2026-10-18T00:52:00Z @kj added
  - log: 2026-10-18T00:53:10Z @kj edited test-tags "UNIT, E2E" -> "E2E"
  - log: 2026-10-18T00:53:28Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded TOKEN-HIDDEN
- [x] `ACC-GUARD-26-TOKEN-ORDER` **Token sources and the argv warning** - CRITICAL; `JUPYTERLAB_COMMANDS_TOKEN` is checked first for any target, remote included; `JUPYTERHUB_API_TOKEN`, `JPY_API_TOKEN` and `JUPYTER_TOKEN` are used only for a loopback target, in that order; a matched record token comes before the ambient variables; `--token` still works but its help says the secret is visible in `/proc/<pid>/cmdline` and points at `JUPYTERLAB_COMMANDS_TOKEN`.
  - evidence: logs/verify-final-test.log:106-109 PASSED test_detect_token_order; :130-131 PASSED test_the_dedicated_token_reaches_a_remote_target and test_the_dedicated_token_beats_a_listed_record; :127 PASSED test_an_explicit_url_matches_a_listed_record_and_uses_its_token with the record token beating JUPYTER_TOKEN; :145 PASSED test_a_remote_url_keeps_its_address_and_gets_no_ambient_token; :147 PASSED test_help_names_variables_exit_codes_examples_and_flags with the argv warning
  - test: run pytest jupyterlab_commands_extension/tests/test_cli.py -q and assert the dedicated variable reaches a remote stub, the ambient variables do not, the record token is used when the dedicated variable is unset, and the --token help names argv and the variable
  - test-tags: UNIT
  - log: 2026-10-18T01:14:19Z @kj added
  - log: 2026-10-18T01:15:46Z @kj edited text "JUPYTERLAB_COMMANDS_TOKEN is checked first for any target, remote included; JUPYTERHUB_API_TOKEN, JPY_API_TOKEN and JUPYTER_TOKEN are used only for a loopback target, in that order; a matched record token comes before the ambient variables; --token still works but its help says the secret is visible in /proc/<pid>/cmdline and points at JUPYTERLAB_COMMANDS_TOKEN." -> "`JUPYTERLAB_COMMANDS_TOKEN` is checked first for any target, remote included; `JUPYTERHUB_API_TOKEN`, `JPY_API_TOKEN` and `JUPYTER_TOKEN` are used only for a loopback target, in that order; a matched record token comes before the ambient variables; `--token` still works but its help says the secret is visible in `/proc/<pid>/cmdline` and points at `JUPYTERLAB_COMMANDS_TOKEN`."
  - log: 2026-10-18T01:49:47Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded TOKEN-ORDER
- [x] `ACC-GUARD-31-HUBTOKEN` **hub token reaches only the hub** - HIGH; activity sends JUPYTERHUB_API_TOKEN, then JPY_API_TOKEN, to JUPYTERHUB_ACTIVITY_URL only: through no proxy and no redirect, never printed in stdout or stderr; JUPYTER_TOKEN, JUPYTERLAB_COMMANDS_TOKEN and --token are never sent, and --url or --token with activity exits 2 before any request
  - evidence: pytest source tree (logs/activity-functional-pytest.log, 129 pass): FUNCTIONAL test_activity_subprocess_posts_to_the_hub_activity_route and test_activity_subprocess_prints_the_hub_refusal assert the child process sends the hub token to the stub hub only, the recording http_proxy receives zero requests and stdout and stderr carry no token; UNIT test_activity_bypasses_the_proxy, test_activity_refuses_a_redirect, test_activity_refuses_the_lab_url_and_token x4, test_activity_with_a_token_a_header_cannot_carry_exits_2 and the token-absent assertions of every activity test pass
  - test: set http_proxy and HTTP_PROXY to a recording proxy and assert it receives nothing; answer 302 to a second stub and assert it sees no request; assert the token is absent from stdout and stderr and --url or --token exits 2 with no hub request
  - test-tags: UNIT, FUNCTIONAL
  - log: 2026-10-19T18:10:53Z @kj added
  - log: 2026-10-19T18:16:04Z @kj closed
  - log: 2026-10-19T18:49:48Z @kj reopened: reopened: the hub token now goes to the GalaxaHub 4.5.77 TTL keep-alive route; evidence retired: make test 1.0.19 (logs/activity-test.log): test_activity_bypasses_the_proxy, test_activity_refuses_a_redirect, test_activity_refuses_the_lab_url_and_token x4, test_activity_with_a_token_a_header_cannot_carry_exits_2 and the token-absent assertions of test_activity_posts_one_hub_activity_tick pass; 123 pytest pass
  - log: 2026-10-19T18:49:49Z @kj amended text "activity sends JUPYTERHUB_API_TOKEN, then JPY_API_TOKEN, to JUPYTERHUB_ACTIVITY_URL only: through no proxy and no redirect, never printed in stdout or stderr; JUPYTER_TOKEN, JUPYTERLAB_COMMANDS_TOKEN and --token are never sent, and --url or --token with activity exits 2 before any request." -> "activity sends JUPYTERHUB_API_TOKEN, then JPY_API_TOKEN, to the GalaxaHub TTL keep-alive route under JUPYTERHUB_API_URL only: through no proxy and no redirect, never printed in stdout or stderr; JUPYTER_TOKEN, JUPYTERLAB_COMMANDS_TOKEN and --token are never sent, and --url or --token with activity exits 2 before any request"
  - log: 2026-10-19T18:49:56Z @kj closed: verified against a stub hub from the source tree
  - log: 2026-10-19T19:11:54Z @kj reopened; evidence retired: pytest 1.0.19 source tree (logs/activity-test.log): test_activity_bypasses_the_proxy, test_activity_refuses_a_redirect, test_activity_refuses_the_lab_url_and_token x4, test_activity_with_a_token_a_header_cannot_carry_exits_2 and the token-absent assertions of every activity test pass; 128 pytest pass; reason: the Star Colonel decided activity calls the stock JupyterHub activity route and the GalaxaHub keep-alive variant is dropped
  - log: 2026-10-19T19:11:54Z @kj amended text "activity sends JUPYTERHUB_API_TOKEN, then JPY_API_TOKEN, to the GalaxaHub TTL keep-alive route under JUPYTERHUB_API_URL only: through no proxy and no redirect, never printed in stdout or stderr; JUPYTER_TOKEN, JUPYTERLAB_COMMANDS_TOKEN and --token are never sent, and --url or --token with activity exits 2 before any request" -> "activity sends JUPYTERHUB_API_TOKEN, then JPY_API_TOKEN, to JUPYTERHUB_ACTIVITY_URL only: through no proxy and no redirect, never printed in stdout or stderr; JUPYTER_TOKEN, JUPYTERLAB_COMMANDS_TOKEN and --token are never sent, and --url or --token with activity exits 2 before any request"; reason: the Star Colonel decided activity calls the stock JupyterHub activity route and the GalaxaHub keep-alive variant is dropped
  - log: 2026-10-19T19:11:54Z @kj closed
  - log: 2026-10-19T19:39:27Z @kj edited test-tags "UNIT" -> "UNIT, FUNCTIONAL"; evidence "pytest source tree (logs/activity-stock-pytest.log): test_activity_bypasses_the_proxy, test_activity_refuses_a_redirect, test_activity_refuses_the_lab_url_and_token x4, test_activity_with_a_token_a_header_cannot_carry_exits_2 and the token-absent assertions of every activity test pass; 127 pytest pass" -> "pytest source tree (logs/activity-functional-pytest.log, 129 pass): FUNCTIONAL test_activity_subprocess_posts_to_the_hub_activity_route and test_activity_subprocess_prints_the_hub_refusal assert the child process sends the hub token to the stub hub only, the recording http_proxy receives zero requests and stdout and stderr carry no token; UNIT test_activity_bypasses_the_proxy, test_activity_refuses_a_redirect, test_activity_refuses_the_lab_url_and_token x4, test_activity_with_a_token_a_header_cannot_carry_exits_2 and the token-absent assertions of every activity test pass"; reason: the subprocess functional tests in test_integration.py now cover the item; the evidence names every passing test, unit and functional

## Agent skill `SKILL`

The agent skill shipped inside the wheel and installed with the package.

- [x] `ACC-SKILL-19-WHEEL` **Wheel installs the agent skill** - MEDIUM; The wheel maps `.agents/skills/jupyterlab-commands-extension` to `share/jupyter/agents/skills/jupyterlab-commands-extension`, and the installed `SKILL.md` equals the repository copy.
  - evidence: logs/verify-pm-test.log PASSED test_installed_skill_matches_the_repository_copy in the 45-test run; pyproject.toml shared-data maps .agents/skills to share/jupyter/agents/skills
  - test: run pytest jupyterlab_commands_extension/tests/test_skill.py and assert the installed file equals the repository file
  - test-tags: INTEGRATION
  - log: 2026-10-18T00:52:00Z @kj added
  - log: 2026-10-18T00:53:10Z @kj edited test-tags "UNIT, INTEGRATION" -> "INTEGRATION"
  - log: 2026-10-18T00:53:28Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded WHEEL
- [x] `ACC-SKILL-49-SHOW-TAB` **Show requests open a tab** - HIGH; show, show me, display and open launch the target in a JupyterLab tab, not print its content or path; a file opens through `docmanager:open`; a show request is the approval the ask-first rule needs
  - evidence: test_skill.py 6 passed, 1 deselected; test red on the HEAD snapshot (StopIteration), green on the working tree; full pytest 151 passed
  - test: read SKILL.md, assert the show rule names docmanager:open and the show-approval clause
  - test-tags: UNIT
  - mechanism: 2026-12-08T17:04:09Z @kj the skill rule maps show requests to docmanager:open and records the request as approval
  - log: 2026-12-08T17:04:09Z @kj added
  - log: 2026-12-08T17:10:04Z @kj closed: verified by the show-rule unit test
- [x] `ACC-SKILL-50-PROXY-APP` **Served app opens in the proxy tab** - HIGH; a functional page or app served on a loopback port opens through `workspace-page:open` at `<lab base>/proxy/<port>/`, with the page served on loopback
  - evidence: test_skill.py 6 passed, 1 deselected; test red on the HEAD snapshot (StopIteration), green on the working tree; Jest 24 passed
  - related: ACC-ALLOW-43-PAGE-OPEN
  - test: read SKILL.md, assert the proxy rule names workspace-page:open and the /proxy/<port>/ path
  - test-tags: UNIT
  - mechanism: 2026-12-08T17:04:09Z @kj the skill serves the app on loopback and opens the lab proxy URL with workspace-page:open
  - log: 2026-12-08T17:04:09Z @kj added
  - log: 2026-12-08T17:10:04Z @kj closed: verified by the proxy-tab unit test

## Test suites `TESTS`

The four test tiers that prove the executor: pytest handlers, pytest integration, Jest and Galata.

- [x] `ACC-TESTS-20-HANDLERS` **pytest handler tests cover the HTTP contract** - HIGH; `test_handlers.py` proves route registration under a hub base URL, rejection of an unauthenticated request, list, execute, allowlist refusal, unknown command, no client, pending timeout and unknown result.
  - evidence: logs/verify-pm-test.log PASSED all 10 test_handlers.py tests, including test_routes_land_under_a_hub_base_url, test_an_unauthenticated_request_is_rejected and test_a_result_for_an_unknown_request_id_does_not_crash
  - test: run pytest jupyterlab_commands_extension/tests/test_handlers.py -q and assert every test passes
  - test-tags: UNIT
  - log: 2026-10-18T00:52:04Z @kj added
  - log: 2026-10-18T00:53:28Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded HANDLERS
- [x] `ACC-TESTS-21-INTEGRATION` **pytest integration tests run over HTTP** - HIGH; `test_integration.py` registers, lists, executes and collects a result over the real server, and proves that a wrong token and an outside-allowlist command answer 403.
  - evidence: logs/verify-pm-test.log PASSED test_register_list_execute_and_result_over_http, test_a_wrong_token_is_rejected_over_http and test_execute_outside_the_allowlist_returns_403_over_http
  - test: run pytest jupyterlab_commands_extension/tests/test_integration.py -q and assert three tests pass
  - test-tags: INTEGRATION
  - log: 2026-10-18T00:52:04Z @kj added
  - log: 2026-10-18T00:53:28Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded INTEGRATION
- [x] `ACC-TESTS-22-JEST` **Jest unit tests pass** - MEDIUM; `jlpm test` passes three suites and 13 tests, including 100 percent line coverage of `allowlist.ts`.
  - evidence: logs/verify-pm-test.log:18-19 Test Suites 3 passed, Tests 13 passed; the coverage table shows allowlist.ts at 100 percent lines
  - test: run jlpm test and assert 3 suites and 13 tests passed
  - test-tags: UNIT
  - log: 2026-10-18T00:52:04Z @kj added
  - log: 2026-10-18T00:53:28Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded JEST
- [x] `ACC-TESTS-23-GALATA` **Galata UI and CLI tests pass** - HIGH; The Galata suite passes six tests across the UI and CLI specs, covering the icon, add button, reload persistence, settings editor, list, execute, refusal and help.
  - evidence: logs/test-galata.log:170-225 six tests passed across jupyterlab_commands_cli.spec.ts and jupyterlab_commands_extension.spec.ts
  - test: run `jlpm playwright test` in ui-tests and assert six tests pass
  - test-tags: E2E
  - log: 2026-10-18T00:52:04Z @kj added
  - log: 2026-10-18T00:53:28Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded GALATA

## Documentation `DOCS`

The README sections a user and an agent need to install and operate the executor.

- [x] `ACC-DOCS-24-README` **README documents install and operation** - MEDIUM; README states the package name, the pip install command, the CLI behaviour and exit codes, the allowlist path and defaults, the add button and Added state, the tab icon and the agent skill location.
  - evidence: README.md headings at lines 20, 34, 42, 56 and 64 cover Features, Installation, Command line, Allowlist and Agent skill; line 37 is pip install jupyterlab_commands_extension; the Command line section at line 52 states the five exit codes (0 success, 2 discovery or usage error, 3 no browser client, 4 command not allowed, 5 execution error); the allowlist defaults, Add/Added button, tab icon and agent skill path appear under those headings
  - test: read README.md and assert each named section and fact is present
  - test-tags: MANUAL
  - log: 2026-10-18T00:52:04Z @kj added
  - log: 2026-10-18T00:53:28Z @kj closed
  - log: 2026-10-18T02:33:48Z @kj edited evidence "README.md headings at lines 20, 34, 42, 50 and 58 cover Features, Installation, Command line, Allowlist and Agent skill; line 37 is pip install jupyterlab_commands_extension; the CLI, exit codes, defaults and skill path appear under those headings" -> "README.md headings at lines 20, 34, 42, 56 and 64 cover Features, Installation, Command line, Allowlist and Agent skill; line 37 is pip install jupyterlab_commands_extension; the Command line section at line 52 states the five exit codes (0 success, 2 discovery or usage error, 3 no browser client, 4 command not allowed, 5 execution error); the allowlist defaults, Add/Added button, tab icon and agent skill path appear under those headings"; reason: evidence cited stale heading lines and asserted exit-code coverage the README did not have; the README now states the five codes and the evidence cites the post-edit lines
  - log: 2026-10-19T19:37:14Z @kj coded README
- [x] `ACC-DOCS-25-BADGES` **README badges name the renamed packages** - LOW; The GitHub Actions, npm and PyPI badges point at repository and package names `jupyterlab_commands_extension` and `jupyterlab-commands-extension`.
  - evidence: README.md:3-5 badges point at github.com/stellarshenson/jupyterlab_commands_extension, npm jupyterlab_commands_extension and PyPI jupyterlab-commands-extension
  - test: read the badge URLs in README.md and assert the repository and package names
  - test-tags: MANUAL
  - log: 2026-10-18T00:52:04Z @kj added
  - log: 2026-10-18T00:53:28Z @kj closed
  - log: 2026-10-19T19:37:14Z @kj coded BADGES

## Execution logging `LOG`

What the server writes to the JupyterLab log for each command execution

- log: 2026-10-28T21:12:27Z @kj category created

- [x] `ACC-LOG-40-INFO` **Successful execution logs one INFO line** - CRITICAL; Every execute request the browser completes writes exactly one INFO line through the handler's logger, carrying the command id, the arguments as JSON truncated to 500 characters, the elapsed milliseconds and the remote IP
  - evidence: python -m pytest jupyterlab_commands_extension/tests/test_handlers.py -q -> 14 passed; a mocked execute writes one INFO 'execute succeeded command=... args=... elapsed_ms=... remote_ip=...' record into the real jupyter_server app_log
  - test: drive the execute handler with a mocked request and assert one INFO record carrying the command id and the elapsed milliseconds
  - test-tags: UNIT
  - log: 2026-10-28T21:12:27Z @kj added
  - log: 2026-10-28T21:18:11Z @kj closed
- [x] `ACC-LOG-41-REFUSAL` **Refused or failed execution logs a WARNING** - CRITICAL; A command outside the allowlist, an unknown command, no registered client, a timeout and a browser-reported failure each write one WARNING line through the handler's logger naming the outcome and the command id
  - evidence: python -m pytest jupyterlab_commands_extension/tests/test_handlers.py -q -> 14 passed; not-allowed, unknown-command and no-client write WARNING 'refused', and driving timeout, browser-failed, invalid JSON and non-object args wrote one WARNING each
  - test: drive each failure path with a mocked request and assert one WARNING record naming the outcome
  - test-tags: UNIT
  - log: 2026-10-28T21:12:28Z @kj added
  - log: 2026-10-28T21:18:11Z @kj closed
- [x] `ACC-LOG-42-NO-TOKEN` **No token reaches the log** - CRITICAL; No log line contains the Authorization header value, the CLI token or the server token, on any outcome path
  - evidence: python -m pytest jupyterlab_commands_extension/tests/test_handlers.py -q -> 14 passed; the tests send Authorization: token <fixture> and assert no captured record contains it, and the handler never reads request.headers
  - test: capture every record the handler tests emit and assert none contains the fixture token
  - test-tags: UNIT
  - log: 2026-10-28T21:12:28Z @kj added
  - log: 2026-10-28T21:18:11Z @kj closed

## Build and release tooling `BUILD`

Build, test and release tooling: the Makefile targets and the publish order

- log: 2026-11-09T08:16:03Z @kj category created

- [x] `ACC-BUILD-47-PUBLISH-ORDER` **publish installs before it runs the suite** - HIGH; make publish installs the built wheel before it runs the test suite, so a suite that compares the installed artifact with the repository copy passes on the release it installs; a red suite stops after the version bump and before any registry upload
  - evidence: Makefile 1.49 in @utils/jupyterlab-extensions: publish depends on install then test; commands copy identical; make -n publish BUMP=patch prints pip install dist/*.whl before jlpm test and pytest; prove.json red-then-green: make test failed test_installed_skill_matches_the_repository_copy (1 failed, 147 passed), make install BUMP=none then make test passed 148
  - test: append one line to the installed SKILL.md, run make test and assert test_installed_skill_matches_the_repository_copy fails; run make install BUMP=none, assert make test then passes 148 tests
  - test-tags: UNIT
  - log: 2026-11-09T08:16:03Z @kj added
  - log: 2026-11-09T08:16:06Z @kj closed: verified: Makefile 1.49 publish order installed then tested, red-then-green in prove.json

