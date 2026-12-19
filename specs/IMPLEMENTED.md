# Implementation ledger

Record of changes that have landed in this repository, newest first: one `## <name>` entry per
implemented GitHub issue, review or maintainer run. Do not delete history; append or update in
place.

This ledger starts on 2026-11-14, when the bootcamp moved to one development repository for
every AI assistant. Everything implemented before that is recorded in the ledger of the
repository this one replaced, kept as an archive at
<https://github.com/docktermj/senzing-bootcamp-claude-plugin-development/blob/195c17dcc2fe6af7cf8097cc10cdc80f5da18eb2/specs/IMPLEMENTED.md>.
An invariant whose `(Source: …)` names an entry that is not below resolves there.

**The `Commit:` field.** It holds a commit hash, `uncommitted`, or
`committed (hash not recorded)`, and nothing else. An entry written before its commit exists
records `uncommitted`, and the next run that touches the entry fills the hash in.

**The fallback commit.** `conformance.py since --since-last-audit` and
`conformance.py reverse-check --since-last-audit` measure from the newest audit entry whose
`Commit:` names a commit in this repository. When no audit entry yields one, they measure from
the commit on the line below and print a `FALLBACK` line saying so. It is the commit that
brought this ledger and the maintainer skills across. `conformance.py` reads the hash from this
line and holds no copy of it, so changing the line changes the range.

- **Fallback commit:** 4587b43

<!-- New entries go directly below this line. Format:


## <spec-name>

- **Implemented:** YYYY-MM-DD
- **Files changed:** `path/one`, `path/two`
- **MCP re-check:** <server version + date + outcome, or "n/a (no Senzing fact)">
- **Summary:** <what was done and how the acceptance criteria were satisfied>
- **Commit:** <hash, "uncommitted", or "committed (hash not recorded)">

-->

## copilot-app-install-steps-in-the-common-outline

- **Implemented:** 2026-12-17 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #202, its spec revision 3)
- **Commit:** uncommitted
- **Files changed:** `hosts/copilot/fragments/site-install.html`, `hosts/copilot/fragments/site-tips.html`, `hosts/copilot/host.json`, `tests/test_model_docs_name_no_switch.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-17 by reading the diff: it changes the GitHub Copilot app's install steps, the Copilot model name and one test, and states nothing about Senzing, the SDK or the MCP server. Server `sz-mcp-coworker` 1.52.0 via `get_capabilities`.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY).
- **Summary:** The **GitHub Copilot app** path of the Copilot install page now follows #204's six-step outline with the reported steps: download and install from github.com/features/copilot; start GitHub Copilot and sign in with a GitHub account (kept from the old page); add the marketplace; install the plugin (search `senzing bootcamp`, enable **senzing-bootcamp** with its toggle); start a session in an empty folder, with the substeps "Choose the model {{host.model_capable}}", "Choose the effort **Standard**" and **Mode** **Interactive**; then enter `Start the bootcamp` in GitHub Copilot's agentic chat. The version note sits under both the marketplace and the plugin steps. `model_capable` in `hosts/copilot/host.json` is now "Copilot Fusion" (was "a high-capability model"), so the Copilot welcome names it, and the model tip names it as the other assistants' tips do. The Copilot CLI path's steps and the VS Code note are unchanged; the CLI path already uses the outline's markup (`cmd` blocks), so it took no edit.
- **Tests:** a Copilot-only method in `tests/test_model_docs_name_no_switch.py` pins `model_capable` to Copilot Fusion and checks the rendered page's model and effort substeps, the built welcome and the tip; it fails on the previous Copilot files. The INV-428 and INV-429 checks over every page pass on the new page unchanged.
- **Invariant answer:** establishes no invariant. It applies INV-428 (the page names the model only as `{{host.model_capable}}`) and INV-429 as amended 2026-12-17 (one effort level, in a "Choose the effort" step) without changing either.
- **Not observed:** the steps have not been followed in a real GitHub Copilot app; that run is the maintainer's, after merge, recorded in `hosts/copilot/checks.json`.

## antigravity-ide-and-app-from-one-package

- **Implemented:** 2026-12-11 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #178, spec revision 1, part of #176)
- **Commit:** uncommitted
- **Files changed:** `hosts/antigravity/host.json` (`hooks.note`, `site.note`, `site.lead`, `site.description`), `hosts/antigravity/fragments/interface-naming.md`, `hosts/antigravity/fragments/hooks-setup.md`, `hosts/antigravity/fragments/site-install.html`, `hosts/antigravity/fragments/site-before.html`, `hosts/antigravity/fragments/site-tips.html`, `docs/manual-testing.md` (new "Antigravity IDE" and "Antigravity App" sections), `CHANGELOG.md` (unreleased entry), `tests/test_install_pages_cover_what_the_package_names.py` and `tests/test_manual_testing_guide_uses_the_local_build.py` (pinned lists widened), `tests/test_retired_host_name_stays_retired.py` (allows `~/.gemini/config/`, Antigravity's own configuration folder, which the new steps name), `tests/test_antigravity_serves_every_interface_from_one_package.py` (new, 7 tests), `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-11 by reading the diff: it says where Google Antigravity loads a plugin and where it runs a plugin's hooks, and states nothing about Senzing, the SDK or the MCP server. Server `sz-mcp-coworker` 1.50.0 via `get_capabilities`. The one absence in the change ("the Antigravity IDE runs no hooks from a plugin") is an Antigravity fact, not a Senzing one. owner-checked: https://antigravity.google/docs/hooks/, the page that owns Antigravity's hook surfaces, documents only workspace `.agents/hooks.json` and global `~/.gemini/config/hooks.json` hooks for the IDE, and https://antigravity.google/docs/plugins/ gives the IDE no install command and loads plugins from `.agents/plugins/` or `~/.gemini/config/plugins/`. Nothing goes upstream.
- **Approach:** direct (Phase 5a), approved at Gate 1.
- **Summary:** The one `antigravity` package now serves the Antigravity CLI, the Antigravity IDE and the Antigravity App. Acceptance criteria:
  - **Install steps for all three:** the install page has three paths. The CLI keeps `agy plugin install`; the IDE and the App copy the plugin into the global plugins folder `~/.gemini/config/plugins/` (macOS/Linux and PowerShell forms), and say a CLI install already put it there. The App path says the bootcamp is not in the Antigravity Marketplace. The "Update or uninstall" tip covers the folder route too.
  - **Where hooks run:** the page says the bundled hooks run in the CLI and the App and not in the IDE, where the written safeguards apply and no hook file is needed. `hooks-setup.md` says the same to the agent and forbids writing a hook file into the bootcamper's project; `hooks.note` (read into `host-rules.md`) names the IDE. `hooks.guaranteed` was already `false`, so every hook already had its written fallback.
  - **Naming:** `interface-naming.md` lists **the Antigravity CLI**, **the Antigravity IDE** and **the Antigravity App**; INV-443's enforcer finds all three on the built page.
  - **Manual testing:** `docs/manual-testing.md` has "Antigravity IDE" and "Antigravity App" sections (nine surfaces), both installing `$DEV/dist/plugins/antigravity/senzing-bootcamp` into the global folder and marked *Unverified*.
  - **One package:** no host or package was added; the new test asserts exactly one Antigravity host.
  - **Where the change departs from the issue:** none.
  - ⚠️ **What the guard cannot establish:** that any of the three paths works. No real assistant was run and `hosts/antigravity/checks.json` records none. The uninstall commands for the CLI and the App come from Antigravity's documentation and the page says it has not verified them.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** ships one new rule with an enforcing test, so it queues a `DEFERRED INVARIANT` block for `/review-invariants` (INV-365). INV-443 already covers naming every interface on the page and is unchanged, so no `PROPOSED AMENDMENT` is needed. Nothing was registered here.
- **DEFERRED INVARIANT (resolved INV-482, registered by the maintainer 2026-12-14).** The Antigravity IDE runs no hooks from a plugin, so there the bootcamp relies on its written safeguards and never substitutes a hook file in the bootcamper's project; the install page says where the bundled hooks run. The rule already shipping, quoted:
    - never write a hook file into the bootcamper's project.) — in `hosts/antigravity/fragments/hooks-setup.md` — **cite INV-NNN**

  **Every site a citation must reach:** the last sentence of `hosts/antigravity/fragments/hooks-setup.md`, and the `id="antigravity-hooks"` paragraph of `hosts/antigravity/fragments/site-install.html`.

  **Why it is not an existing invariant:** INV-443 governs which interfaces a page names, not what it says about hooks, and INV-450 governs what a written fallback says about whether a hook does its job, not whether a run may add a hook file to the bootcamper's project to make up for an interface that runs none.

  The drafted wording:

  **INV-NNN** — Where an interface of an assistant runs no hooks from the bootcamp's package (today the Antigravity IDE), the bootcamp MUST rely on the safeguards `host-rules.md` writes as instructions and MUST NOT write a hook file into the bootcamper's project in their place; that assistant's install page MUST say in which of its interfaces the bundled hooks run and in which they do not. Enforced by `tests/test_antigravity_serves_every_interface_from_one_package.py`. ⚠️ Limits: the enforcer reads the built page and the built onboarding text; it cannot establish what a real interface runs. (Source: `antigravity-ide-and-app-from-one-package`, GitHub issue #178, 2026-12-11.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id and read it off `INVARIANTS.md` rather than trusting a number written here.)*

## antigravity-hook-tools-use-current-names

- **Implemented:** 2026-12-11
- **Issue:** #179 (part of #176)
- **Files changed:** `hosts/antigravity/host.json`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-11 by reading the diff: it changes which Antigravity tool names the Antigravity profile's `hooks.tools` gives, and states nothing about Senzing, the SDK or the MCP server. Server `sz-mcp-coworker` 1.50.0 via `get_capabilities`. No absence claim is made, so no `owner-checked:` is owed. Nothing goes upstream.
- **Summary:** Antigravity has retired the tool names `write_to_file` and `replace_file_content`, so the Antigravity profile's `hooks.tools` now gives `write` = `write_file` and `edit` = `edit_file` (`shell` stays `run_command`). The hooks already fired before the change: the profile sets `"matchers": false`, so the built `hooks.json` matches `.*`, and the adapter's `options.adapter.tool_categories` already mapped `write_file` and `edit_file`. The change reaches the build only as `host_tools` in the package's `bootcamp_host.json`, which `tests/test_hooks_under_a_legacy_code_page.py` reads to fake a write call, so that test now exercises `write_file`. `tool_categories` keeps `write_to_file`, `replace_file_content` and `multi_replace_file_content`, so the adapter still classifies older Antigravity builds. Acceptance criteria: a fresh build of the Antigravity package gives `host_tools` = `{"write": "write_file", "edit": "edit_file", "shell": "run_command"}`, and `tool_categories` still maps the three retired names; `python3 -m tools.bootcamp_build check` and the full suite pass. No new test, as spec revision 1 of the issue dropped that item; the existing legacy-code-page test covers the new names through the adapter.
- **Invariant:** establishes no invariant. The change updates two values in one profile and ships no new durable guarantee or enforcing test. INV-446 is unchanged and does not reach this profile, which sets `"matchers": false`.
- **Commit:** uncommitted

## github-copilot-page-says-how-the-app-asks-for-approval

- **Implemented:** 2026-12-07 (**Not a spec** — a dated record of one issue-driven run, GitHub issue #155, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `hosts/copilot/fragments/site-tips.html` (the `approval-prompts` tip gains a paragraph on the GitHub Copilot app, and its first sentence no longer says it covers the CLI only), `hosts/copilot/host.json` (an `app` entry in `options.approval_tip_sources`), `tests/test_copilot_approval_prompts_tip.py` (extended), `specs/IMPLEMENTED.md` (this entry). Nothing in `source/` changed, no other assistant's page or package changed, `specs/INVARIANTS.md` is unchanged, and no run was added to `hosts/copilot/checks.json`.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.48.6 (Senzing "current"), 2026-12-07, `get_capabilities`. Re-confirmed, not assumed: the paragraph states the GitHub Copilot app's settings, not Senzing's, and names no Senzing tool or fact. No absence claim about the Senzing MCP server is made, so no `owner-checked:` clause is owed. Nothing is upstream-bound.
- **Copilot app documentation check:** four `docs.github.com` pages were read on 2026-12-07 (none shows a date): `https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions`, `https://docs.github.com/en/copilot/concepts/customizations/allowing-safe-commands`, `https://docs.github.com/en/copilot/get-started/quickstart-copilot-app` and `https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app`. The first two name the app's three tool permissions (Ask every time, Assisted, Approve all), set for one session under **Tool permissions** in the mode menu below the prompt box, and as the default for new local sessions in **Settings** > **Sessions** > **Tool permissions**. They disagree on whether a choice made in a session also becomes the default, so the tip leaves that out. None of the four says whether reading files outside the connected folder, such as the plugin's files, asks for approval, or where the default is stored, and none lists the operating systems the app runs on (the agent-sessions page names Windows only for sessions in a WSL 2 distribution).
- **Approach:** implemented directly (Phase 5a), extending #154's tip, record and test. Decisions from the maintainer at the plan gate (issue comment 2): the paragraph names the modes, where they are set and the gap about the plugin's files; the record holds one `app` entry with a `platforms` line instead of per-OS entries; no new invariant, with #154's queued wording corrected below.
- **Summary:** the spec's "settings found" outcome.
  - **The tip.** Its first sentence now reads "This tip covers the Copilot CLI, and its last paragraph covers the GitHub Copilot app". The new last paragraph names the three tool permissions and where each is set, says they come from GitHub's documentation of the app and that this page has not verified them in the app (the principle INV-444 states), and says that documentation does not say whether reading the plugin's files asks for approval. Only settings a cited page states are named.
  - **The record.** `options.approval_tip_sources.app` has `status` `documented`, `platforms` (the pages list none; no platform is claimed), `source` (the four pages, what they state and what they leave out, and that no recorded run in `hosts/copilot/checks.json` observed the settings) and `date` 2026-12-07, the date of the search. The CLI's `linux`, `macos` and `windows` entries are unchanged. The build does not emit the record.
  - **Tests.** `tests/test_copilot_approval_prompts_tip.py` grows from 11 to 16 tests: the app paragraph matches the app entry's status (`documented` needs each `APP_REQUIRED` phrase, `none-documented` needs the spec's one sentence), and the app entry has its four keys, an allowed status (never `observed`), a `docs.github.com` page, the no-run sentence, a platforms line and a date. Each has a negative control (INV-265), and the existing "no other assistant carries the tip" check is unchanged.
  - ⚠️ **What the guard cannot establish:** that the app still has these settings under these names, or that any of them stops the prompts on the plugin's files. Only a run of the app recorded in `hosts/copilot/checks.json` would show that, and none was made.
- **Verification:** both CI legs on Python 3.11 and 3.12 (empty `HOME` outside `/tmp`, fpdf2 present and absent), `tools.bootcamp_build check` and `citations.py verify` (run after this entry was written); their verdict lines are in the PR. `lint-workflows` cannot run locally. Not run on a real assistant.
- **Invariant answer:** establishes no new invariant (the spec rules one out). It changes the rules #154 queued in `github-copilot-page-says-how-to-reduce-approval-prompts` before they were registered: that block's wording says the tip "covers the Copilot CLI only" and that the record has one entry each for `linux`, `macos` and `windows`, and both are false now. The block below queues the corrected wording for `/review-invariants` (INV-365); #154's block is left as written. Nothing was registered here.
- **DEFERRED INVARIANT (resolved INV-477, registered by the maintainer 2026-12-07).** Replaces the wording of #154's deferral of the same rules; register one of the two, not both. If this one is registered, end #154's block header with `— superseded by` this entry. The rules already shipping, quoted:
    - ⛔ **The Copilot tips fragment holds exactly one tip with the id `approval-prompts`, headed "Approval prompts".** — in `tests/test_copilot_approval_prompts_tip.py` — **cite INV-NNN**
    - ⛔ **The tip points to `copilot help permissions`, says its options come from the CLI's own help, and says this page has not verified them in an interactive run.** — in `tests/test_copilot_approval_prompts_tip.py` — **cite INV-NNN**
    - ⛔ **`options.approval_tip_sources` in `hosts/copilot/host.json` records the documentation check for `linux`, `macos` and `windows`.** — in `tests/test_copilot_approval_prompts_tip.py` — **cite INV-NNN**
    - ⛔ **The tip's app paragraph matches the app entry of the record (#155).** — in `tests/test_copilot_approval_prompts_tip.py` — **cite INV-NNN**
    - ⛔ **`options.approval_tip_sources` also holds an `app` entry next to the CLI entries (#155).** — in `tests/test_copilot_approval_prompts_tip.py` — **cite INV-NNN**

  **Every site a citation must reach:** the five bullets above in the module docstring of `tests/test_copilot_approval_prompts_tip.py`. The tip in `hosts/copilot/fragments/site-tips.html` and the record in `hosts/copilot/host.json` carry no invariant id.

  The drafted wording:

  **INV-NNN** — The Copilot tips fragment (`hosts/copilot/fragments/site-tips.html`) MUST hold exactly one tip with the id `approval-prompts`, headed "Approval prompts". It says it covers the Copilot CLI and, in its last paragraph, the GitHub Copilot app. For the CLI it names `--add-dir <plugin directory>`, the "Yes, and don't ask again" answer saved in `~/.copilot/permissions-config.json`, `--allow-all` / `--yolo` with what they equal, and that a `copilot -p` run denies a request no rule allows; it says the options are optional and set before the bootcamp starts, and that the bootcamp does not ask for them. Every CLI option it names MUST come from the CLI's own help, the tip MUST say so and that the page has not verified them in an interactive run, and it MUST point to `copilot help permissions`. The app paragraph MUST match the record's `app` entry: when `documented`, it names only settings a cited `docs.github.com` page states, says they come from GitHub's documentation of the app and that this page has not verified them in the app, and says what that documentation leaves unsaid about reading the plugin's files; when `none-documented`, it says "The GitHub Copilot app documents no approval settings this page could verify; the options above are for the Copilot CLI". The check MUST be recorded as `options.approval_tip_sources` in `hosts/copilot/host.json`: one entry each for `linux`, `macos` and `windows` for the CLI, with `status`, `source` and `date` (`documented` names `copilot help permissions` and the CLI version and claims no run; `observed` only with a matching run in `hosts/copilot/checks.json`), and one `app` entry with `status` (`documented` or `none-documented`), `platforms` (never a platform the pages do not state), `source` (the pages searched, claiming no run) and `date`. The record MUST NOT reach the built package. The tip changes nothing the bootcamp says in the conversation (INV-247). ⚠️ Limits: the enforcer finds the words, the pointer and the record; it **cannot** establish that the Copilot CLI or app still has these settings or that they reduce the prompts. Enforced by `tests/test_copilot_approval_prompts_tip.py`. (Source: GitHub issues #154 and #155, 2026-12-07.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## project-directories-exist-before-any-write

- **Implemented:** 2026-12-07 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #152, spec revision 2)
- **Commit:** uncommitted
- **Files changed:** `source/skills/bootcamp-onboarding/onboarding-flow.md`, `source/skills/bootcamp-onboarding/SKILL.md`, `tests/test_project_directories_exist_before_any_write.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged (INV-365). No `hosts/*/checks.json` record: no real assistant was run.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-07, server `sz-mcp-coworker` 1.48.6, tool called: `get_capabilities`. Re-confirmed by reading the change: it orders project setup's directory creation before its config-file writes and names a shell command for each platform; it names no SDK method, attribute, flag, error code or server tool. No absence claim is made, so no `owner-checked:` is owed. Nothing goes upstream.
- **Approach:** implemented directly (Phase 5a), as the issue specified it. Run unattended.
- **Summary:** on Copilot, the first writes of the two `config/` files failed with "Parent directory does not exist" because "1. Project setup" described the directories in prose, with no command, and the model wrote the files first.
  - **The command.** Step 1 now says to create the five directories first, with one command, before writing any file: `mkdir -p src data docs config database` in a POSIX shell, and `New-Item -ItemType Directory -Force -Path src, data, docs, config, database -ErrorAction Stop | Out-Null` where the guide's shell is PowerShell. Both succeed on an existing directory. Each fence is followed by the guide-run pointer line, so the INV-163 disclosure ships with it. The text carries no host marker, so every assistant gets the same step; no `{{host.*}}` value was needed.
  - **The order.** The guide confirms the command succeeded before step 2, and step 2 now opens "Only after step 1 succeeded:" and keeps its "Create `config/bootcamp_progress.json`" wording, which `tests/test_env_script_shell_portability.py` pins as the root marker project setup creates.
  - **The failure rule (spec revision 2).** A failed command is run once more; if that fails too, setup stops, no file is written, and the bootcamper is told in plain words what failed. Setup resumes at the command once they say it is fixed. The SKILL.md overview line says the same in short.
  - **Not changed, as the issue scoped it:** no bundled script, no general rule in `ground-rules.md`, no other skill.
- **Verification:** `tests/test_project_directories_exist_before_any_write.py` reads `source/` and checks the two commands (all five directories, `-p` / `-Force`, no `&&`), that the command and its confirmation come before the config-file step, and the failure rule, with negative controls for each. The CI-mirror verdict lines (four suite legs, `bootcamp_build check`, and `citations.py verify` run after this entry was written) are in the PR. **Not run:** a real Copilot session in an empty folder (the acceptance criterion that depends on it stays open), and the PowerShell form on Windows PowerShell 5.1 (INV-163).
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365).

- **DEFERRED INVARIANT (resolved INV-478, registered by the maintainer 2026-12-07).** Project setup creates its directories before it writes any file into them, and a failure stops setup. The rule already shipping, quoted:
    - ⛔ **Create the five project directories first, with one command, before writing any file.** — in `source/skills/bootcamp-onboarding/onboarding-flow.md` — **cite INV-NNN**
    - ⛔ **write no config file and no other file, tell the bootcamper in plain words what failed (the directory and the error the command gave), and go no further until they say it is fixed; then start again at this command.** — in `source/skills/bootcamp-onboarding/onboarding-flow.md` — **cite INV-NNN**

  **Every site a citation must reach:** step 1 of "1. Project setup" in `source/skills/bootcamp-onboarding/onboarding-flow.md`; the "Project setup" line of `source/skills/bootcamp-onboarding/SKILL.md`; the docstring of `tests/test_project_directories_exist_before_any_write.py`.

  **Why it is not an existing invariant:** INV-012 makes setup silent and says nothing about order or failure. INV-227 decides what the progress file means, not when it is written. INV-167 governs the PowerShell form's syntax, not that one exists here. No invariant names project setup's directories.

  The drafted wording:

  **INV-NNN** — Onboarding's project setup MUST create `src`, `data`, `docs`, `config` and `database` with one command, given in a POSIX form and a Windows PowerShell form that both succeed on an existing directory, and MUST confirm it succeeded before writing any file into the project. If the command fails it MUST be run once more; if that fails, setup MUST stop, write no file, and tell the Bootcamper in plain words what failed. Enforced by `tests/test_project_directories_exist_before_any_write.py`, which reads `source/`; it **cannot** see that a live guide runs the command first, or that the PowerShell form behaves so on Windows PowerShell 5.1. (Source: `project-directories-exist-before-any-write`, GitHub issue #152.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## oversized-response-schemas-reply-is-searched-not-skipped

- **Implemented:** 2026-12-01 (issue #98)
- **Files changed:** `source/skills/bootcamp-onboarding/ground-rules.md`,
  `tests/test_oversized_schema_reply_has_one_route.py` (new), `specs/IMPLEMENTED.md` (this
  entry)
- **MCP re-check:** server 1.47.2 (`get_capabilities`), 2026-12-01, still reproduces:
  `get_sdk_reference(topic='response_schemas', filter='get_entity_by_record_id',
  language='java')` returned 54,401 characters, over the tool-output limit, and Claude Code
  saved it to a file. Searching the saved copy found `RELATED_ENTITIES[].ENTITY_ID`,
  `.ENTITY_NAME`, `.ERRULE_CODE`, `.IS_AMBIGUOUS`, `.IS_DISCLOSED`, `.MATCH_KEY`,
  `.MATCH_KEY_DETAILS` and `.MATCH_LEVEL_CODE`, and `RESOLVED_ENTITY.RECORDS[].` paths. The
  reply's `data` holds five schema documents (`add`, `delete`, `get_entity`, `get_record`,
  `with_info`), and only `get_entity`'s `methods` list names `get_entity_by_record_id`, which
  is the new rule's "the document whose `methods` list names the method". The diagnosis rests
  on no absence claim about the server: the fact is the size of a reply the server does
  return, and the absence is in the plugin's own text.
- **Summary:** Module 7's Discover step 4a requires a `response_schemas` lookup whose Java reply
  is too large for the assistant to show, and nothing in the bootcamp said what to do then, so a
  guide could fall back to guessing field names, the silent-blank failure INV-115 exists to
  prevent. `ground-rules.md` → "Response structures (INV-115)" now carries one paragraph, "A
  reply too large to show", the single statement of the rule (INV-300): when a
  `response_schemas` reply is too large to show in full and is kept elsewhere, as a saved file
  or as a cut-short view of a fuller copy, search that kept copy for the paths the code needs
  (for example `RELATED_ENTITIES[].` or `RESOLVED_ENTITY.RECORDS[].`), reading them from the
  schema document whose `methods` list names the method; never skip the lookup and never guess
  a field name because the reply did not fit; when the reply was cut short and no copy is kept,
  dump one raw response, as "Defensive parsing" does, and say which route produced the field
  paths (INV-125). The search is described as an action, with no shell command, so it holds on
  Linux, macOS and Windows and in every language. The wording covers both a saved file and a
  cut-short view, so no assistant needs a value of its own and no `hosts/` file changed. The
  per-step sites that require the lookup (`phase2-discover.md`, `phase2b-discover.md`,
  `phase1-query-visualize.md`, `phaseD-validation.md`, `visualization-api-reference.md`) are
  unchanged, as the issue scopes, and an empty or shallow reply stays INV-149's. New
  `tests/test_oversized_schema_reply_has_one_route.py` (10 tests) reads `source/` and
  `hosts/`, so it holds for every assistant: `statement_problems` requires each of the
  statement's twelve elements inside the INV-115 section and no shell command in it;
  `restatement_sites` fails on any other block of shipped Markdown that pairs a
  `response_schemas` (or schema lookup or reply) mention with an oversized-reply phrase.
  Negative controls: dropping each element, naming `grep`, moving the paragraph out of the
  section and losing the section are each reported; the statement itself is found once its
  section is no longer excluded, and a restatement added at `phase2-discover.md` or in a host
  fragment is reported.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of
  `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was
  not run locally; no workflow file changed.
- **Invariants.** Establishes no new invariant (INV-309), and proposes a change to one in
  force. The register is not edited here (INV-365). The rule is a change to what
  INV-115 already governs, the lookup before parsing and the raw dump as authority, so it is
  queued as an amendment and not as a new rule (INV-309). Until the maintainer applies or holds
  it, only the guard holds the rule.

- **PROPOSED AMENDMENT to INV-115 — applied 2026-12-02 by the maintainer.**
    - ⛔ **When a `response_schemas` reply is too large to show in full and is kept elsewhere, as a saved file or as a cut-short view of a fuller copy, search that kept copy for the paths the code needs** — in `skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **Never skip the lookup and never guess a field name because the reply did not fit.** — in `skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **When the reply was cut short and no copy of it is kept, dump one raw response and read the field paths from it** — in `skills/bootcamp-onboarding/ground-rules.md`

  INV-115 requires the `response_schemas` lookup before parsing code and names a dumped raw
  response as the authority where the schema does not reach. It says nothing about a reply too
  large for the assistant to show, which is what `get_entity_by_record_id`'s reply is in Java
  (54,401 characters on server 1.47.2, 2026-12-01). Without the note below, a later edit can
  take the paragraph out, or restate it at a per-step site where it drifts, and contradict no
  registered rule. Enforced by `tests/test_oversized_schema_reply_has_one_route.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-115** — (⚠️ **Dated note, 2026-12-01 (#98): a `response_schemas` reply too large to show is searched where the host kept it, never skipped; the rule above is unchanged.** When a required `response_schemas` lookup returns a reply too large for the assistant to show in full and the reply is kept elsewhere, as a saved file or as a cut-short view of a fuller copy, the guide MUST search that kept copy for the field paths the code needs, reading them from the schema document whose `methods` list names the method, and MUST NOT skip the lookup or guess a field name because the reply did not fit. When the reply was cut short and no copy is kept, the guide MUST dump one raw response, read the field paths from it, and say which route produced them (INV-125). The rule is stated once, in `skills/bootcamp-onboarding/ground-rules.md` → "Response structures (INV-115)" → "A reply too large to show", and no per-step site that requires the lookup restates it (INV-300); an empty or shallow reply stays INV-149's. Observed 2026-12-01: `get_sdk_reference(topic='response_schemas', filter='get_entity_by_record_id', language='java')` returned 54,401 characters carrying five schema documents, and the host saved it to a file. Enforced by `tests/test_oversized_schema_reply_has_one_route.py`, which reads the shipped prose and **cannot** establish that a live guide searches the kept copy, or that a given host keeps one.)
- **Commit:** uncommitted

## held-apart-pair-outcome-comes-from-the-relationship

- **Implemented:** 2026-12-01 (issue #97)
- **Files changed:**
  `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md` (the quality-verdict
  sampling in step 3b; the near-miss item of the discoveries document's findings sections, which
  gains the anchored `#held-apart-outcome` passage),
  `source/skills/module-07-query-visualize-discover/phase2-discover.md` (the `why_entities` bullet
  of the SDK method introduction),
  `tests/test_held_apart_pair_outcome_is_the_relationship.py` (new),
  `tests/test_prescribed_search_queries.py` (a `VERIFIED_QUERIES` record for the `search_docs`
  query the new `MCP-NEGATIVE` marker names as evidence, INV-291), `specs/IMPLEMENTED.md` (this
  entry)
- **MCP re-check:** server 1.47.2 (`get_capabilities`), 2026-12-01, still reproduces.
  `get_sdk_reference(topic='response_schemas', filter='why_entities', language='java')` still lists
  `WHY_RESULTS[].MATCH_INFO.MATCH_LEVEL_CODE` with a `field_type` of string and no description.
  `get_sdk_reference(topic='response_schemas', filter='get_entity_by_entity_id', language='java')`
  describes `RELATED_ENTITIES[]` as "Entities related to but not resolved into this one",
  `.MATCH_LEVEL_CODE` as "Relationship type: POSSIBLY_SAME, POSSIBLY_RELATED" and `.IS_AMBIGUOUS`
  as "1 if ambiguous relationship, 0 otherwise"; the `find_network` document in the same reply
  lists `ENTITY_NETWORK_LINKS[].MATCH_LEVEL_CODE`, `.MATCH_KEY` and `.IS_AMBIGUOUS`.
  `search_docs(query='why_entities MATCH_LEVEL_CODE POSSIBLY_SAME WHY_KEY')` returns the flags_why
  example, a why on two separate entities reading `"MATCH_LEVEL_CODE": "POSSIBLY_SAME"` with
  `WHY_KEY` `+NAME+ADDRESS-DOB`. `search_docs(query='+NAME+ADDRESS (Ambiguous) IS_AMBIGUOUS',
  category='sdk')` returns the find_network example with links reading `"MATCH_KEY": "+NAME+ADDRESS
  (Ambiguous)"`, `"IS_AMBIGUOUS": 1`, `"MATCH_LEVEL_CODE": "POSSIBLY_SAME"`. The issue's facts hold
  unchanged on 1.47.2, so the change is what the issue asked for. owner-checked:
  get_sdk_reference(topic='response_schemas', filter='why_entities') — the route that owns the why
  response document lists MATCH_INFO.MATCH_LEVEL_CODE as a bare string with no description;
  search_docs over the flags_why page (the prose owner of the same document) shows example values
  and states no meaning for the field on a pair held apart. The shipped absence sentence carries an
  `MCP-NEGATIVE` marker naming that owning route.
- **Approach:** implemented directly (Phase 5a): prose at three sites in one module and one guard.
- **Summary:** A guide called `why_entities` for the data-discoveries near-miss on a pair stored as
  an ambiguous `POSSIBLY_SAME` relationship, and the why result read `MATCH_LEVEL_CODE RESOLVED`.
  Read alone, that says the pair merged. The rule is now stated once (INV-300), as an anchored
  passage inside item 4 of the discoveries document's findings sections in
  `phase1-query-visualize.md` (`#held-apart-outcome`):
  - the near-miss must be a pair with a stored relationship (a `## Review queue` row, a
    `RELATED_ENTITIES[]` entry or a `find_network` link); a pair with none is not eligible;
  - the relationship's match level, match key and ambiguity (`IS_AMBIGUOUS` 1 or the
    `(Ambiguous)` suffix) are read first and shown beside the why result, with the paths
    confirmed by `response_schemas` (INV-115); the outcome is stated from the relationship, and
    the why result supplies only the why key and the feature scores;
  - agreeing, the outcome is stated once; disagreeing, both are stated and the relationship is
    named as what the engine stored, with no reason offered for the difference (INV-169);
  - an ambiguous pair's other links are named as "also ambiguously linked to [entity]", never as
    the cause of the ambiguity.

  The passage cites the `response_schemas` descriptions it rests on (server 1.47.2, 2026-12-01)
  with an `MCP-NEGATIVE` marker for the why field's missing description, and records the observed
  `RESOLVED` reading as one observation under its binding and flags, SDK version not recorded
  (INV-169). The quality-verdict sampling now shows, for each possible-match pair, the stored
  relationship's match level and match key as the outcome, the why result only explaining it, and
  links the passage. Discover's `why_entities` bullet no longer says it "explains why they are
  (or are not) the same": it shows how two entities score, says its result is the explanation and
  not the outcome, names the stored relationship as the outcome for a pair held apart, and links
  the passage. Out of scope and unchanged: the viz server's why panel, data with no held-apart
  pair, and any reason a why result can read `RESOLVED`.

  **Tests.** `tests/test_held_apart_pair_outcome_is_the_relationship.py`, 10 tests, stdlib only,
  wrap-aware through `_wrapped_text` (INV-346). Three pure checks (`near_miss_problems`,
  `sampling_problems`, `discover_problems`) each name every clause they find missing, and each
  runs on mutated copies as its negative control: every clause removed in turn is reported, the
  anchor moved into item 5 is reported, and the retired Discover wording put back is reported. It
  reads the shipped prose and cannot establish that a live guide follows it (a dry-run
  observation).
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of
  `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was
  not run locally; no workflow file changed.
- **DEFERRED INVARIANT (resolved INV-458, registered by the maintainer 2026-12-02).** A pair the engine
  holds apart takes its stated outcome from the stored relationship, never from a why result.
  The rule already shipping, quoted:
    - ⛔ **The near-miss's outcome comes from the stored relationship, never from the why result.** — in `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md` — **cite INV-NNN**

  **Every site a citation must reach:** the anchored `#held-apart-outcome` passage in
  `phase1-query-visualize.md` (item 4 of the findings sections), which states the rule; the
  "sample and show" paragraph of step 3b in the same file, which applies it to possible-match
  pairs; and the `why_entities` bullet of the SDK method introduction in `phase2-discover.md`.
  **Checked, not a site:** `source/scripts/senzing_viz_server.py`'s why panel calls `why_records`
  only between two records of one entity, so a `RESOLVED` reading there is the outcome (the
  issue's scope); `module-06-data-processing/phaseD-validation.md` reads `RELATED_ENTITIES[]`
  for the match-key audit and states no outcome from a why result.

  ⚠️ **Why a new id.** INV-115 governs how a response is parsed, and INV-169 forbids generalizing
  one observation; neither says which of two responses carries the engine's outcome for a pair.
  Without a registered rule, a later edit that reads a why result's match level as the verdict
  breaks no invariant, only this guard.

  The drafted wording:

  **INV-NNN** — Wherever the bootcamp shows a pair of entities the engine holds apart (the
  data-discoveries near-miss, a possible-match pair sampled for a quality verdict, a
  `why_entities` call in Discover), the stated outcome MUST come from the pair's stored
  relationship: `RELATED_ENTITIES[].MATCH_LEVEL_CODE` and `.MATCH_KEY` from `get_entity`, or the
  pair's `find_network` link, with its ambiguity (`IS_AMBIGUOUS` 1 or the `(Ambiguous)` match-key
  suffix). A why result supplies the explanation only (the why key and the feature scores), and
  its `MATCH_LEVEL_CODE` MUST NOT be stated as the outcome. The near-miss MUST be a pair with a
  stored relationship. Where the why result's match level and the relationship's differ, the
  guide MUST state both and say the relationship is what the engine stored, and MUST NOT offer a
  reason the server has not stated (INV-169). An ambiguous pair's other ambiguous links MAY be
  named, as "also ambiguously linked to", and MUST NOT be worded as the cause of the ambiguity.
  Enforced by `tests/test_held_apart_pair_outcome_is_the_relationship.py`. (Source: GitHub issue
  #97.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*
- **Commit:** uncommitted

## invariant-review-2026-12-01

**Not a spec** — the record of a `/review-invariants` session, attended by the maintainer.

- **Implemented:** 2026-12-01
- **Files changed:** `specs/INVARIANTS.md`, `specs/IMPLEMENTED.md`;
  `source/skills/bootcamp-onboarding/ground-rules.md` (citation site);
  `tests/test_working_depth_by_step.py` (back-citation) and
  `tests/test_invariant_enforcer_citations.py`
- **MCP re-check:** n/a (no Senzing fact)
- **Summary:** The one pending block was decided on the maintainer's yes.
  - **Registered:** INV-457, from #92's block, as drafted: a named step may override its
    stage's effort level through "Working depth by step", one level per row, no model, no
    conditional, no dangling, no-op or duplicate row. Registered as its own id rather than as a
    dated correction to INV-141, which stays about stage rows. Filed under *Model and effort
    guidance*. Cited at the "Working depth by step" paragraph in `ground-rules.md` and at the
    maintainer summary in `docs/model-selection.md`, which restates the row rules. `WORKING_DEPTH`
    in `module_start_apparatus.py` and the module-start reminder state the override behavior in
    wording their tests pin verbatim, so they point at the table and carry no citation; the scan
    found no other candidate.
  - **Ledger:** #92's entry now records its commit, `d85e0da`.
  - **Held:** none new. The four earlier holds were not re-offered; none of their revisit
    conditions was met.
  - **Guard:** the enforcer pair count was re-derived by the extractor, 394 to 395, with a note.
  - **Remains:** the queue is empty; four blocks are held.
- **Establishes no invariant of its own** (INV-309): INV-457 was established by the entry its
  block sits in.
- **Commit:** uncommitted

## working-depth-by-step

- **Implemented:** 2026-12-01 (issue #92)
- **Files changed:** `source/skills/bootcamp-onboarding/ground-rules.md`,
  `source/scripts/module_start_apparatus.py`, `source/hooks/fallbacks/module-start-reminder.md`,
  `tests/test_working_depth_by_step.py` (new), `tests/_model_effort.py`,
  `tests/test_module_start_reminder.py`, `tests/README.md`, `docs/model-selection.md`,
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed by reading the diff: it changes how
  carefully the guide works at four named steps of the plugin's own skill files and states
  nothing about Senzing, the SDK or the MCP server, and rests on no absence claim. Server 1.47.1
  via `get_capabilities`, 2026-12-01.
- **Summary:** "Working depth by stage" gave each stage one effort level, while effort needs vary
  more within a stage than between stages. `ground-rules.md` now has a "Working depth by step"
  table (`Skill file | Step heading | Effort`) directly under the stage table, with the four rows
  the issue settled: module completion and the Module 7 visualization teardown at medium, and
  Data collection's "3. Verify data was received" and "7. Verify data quality at a glance" at
  high. A row names its step by its skill file under `skills/` and its exact heading; the step
  covers that heading and its sub-headings and ends at the next heading of the same or a higher
  level. The table is the only copy of the overrides (INV-114, INV-300); `docs/model-selection.md`
  points at it and repeats no row. The stage instruction now reads: work to the stage's level,
  except at a step the step table names, where you work to that row's level until the step ends,
  then return to the stage's level. `WORKING_DEPTH` in `module_start_apparatus.py` and the
  module-start reminder fallback state the same rule and still say to apply it without showing
  or mentioning it and to ask nothing about the model or the reasoning effort. The existing pins
  in `tests/test_module_start_reminder.py` keep their wording and now also require the
  step-override clause. New `tests/test_working_depth_by_step.py` (26 tests) reads `source/`,
  so it holds for every assistant, and also checks every built package's rows and reminder. Its
  checks are functions over the rows: `dangling` (the skill file exists under `source/skills/`
  and a heading outside code fences matches the row's text exactly), `invalid_levels` (one of
  the levels the stage table's instructions define, one word, no model), `no_ops` (the level
  differs from the level of the stage that owns the file, read from Bootcamp preparation's
  module table; `bootcamp-onboarding/module-completion.md` is exempt because it runs in every
  stage) and `duplicates`. Negative controls: a missing file, a renamed heading, a prefix of a
  heading, an undefined level, a conditional level, a two-branch row, each model name, a no-op
  row, a non-exempt onboarding file and a doubled step are each reported. The step rows begin
  with a backtick, so the stage-table parsers in `_model_effort.py` and
  `test_model_guidance_sync.py` never read one as a stage; a test pins that.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of
  `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was
  not run locally; no workflow file changed.
- **DEFERRED INVARIANT (resolved INV-457, registered by the maintainer 2026-12-01).** A named step may work
  to a different level than its stage, one level per step. INV-141 as registered speaks only of
  per-stage rows, and the issue asks for it to be amended to allow step overrides. The rules
  already shipping, quoted:
    - ⛔ **One level per row, and the rules below hold for a step's level as for a stage's** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **This table is the only copy of the overrides (INV-114, INV-300):** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  **Every site a citation must reach:** the "Working depth by step" paragraph in
  `ground-rules.md`, which states the rule and cites INV-114 and INV-300 but not INV-141;
  the "Working depth by stage" paragraph above it, which already cites INV-141. **Checked, not a
  site:** `WORKING_DEPTH` in `source/scripts/module_start_apparatus.py` and
  `source/hooks/fallbacks/module-start-reminder.md` point at the tables and state no row rule;
  `docs/model-selection.md` is a maintainer page that points at the table.

  ⚠️ **Why the shape, and why an amendment.** The issue's acceptance names a DEFERRED INVARIANT
  block amending INV-141, so it is written as one, and the resolution it asks for is an
  amendment: append the drafted text below to INV-141 as a dated correction, headed
  `(⚠️ Amended <date> (issue #92).)`, rather than mint an id. The maintainer may instead mint a
  new id for the step rule if INV-141 should stay about stages. INV-141's reasons for one level
  per stage (a nudge at stage start, a verbatim switch question) went with issue #4; the
  remaining reason, that a condition cannot be resolved when the level is read, holds for a step
  row too, which is why a step row also names one level.

  The drafted wording:

  **INV-NNN** — A named step MAY override its stage's effort level: `ground-rules.md` → "Working
  depth by step" gives a step, named by its skill file and its exact heading, exactly one effort
  level and no model, and the guide works to it from that heading until the next heading of the
  same or a higher level, then returns to the stage's level. A conditional or two-branch level is
  forbidden for a step row as for a stage row. A step row MUST name a skill file and a heading
  that exist, MUST NOT repeat the level of the stage that owns its file (a file that runs in every
  stage is exempt), and MUST NOT name a step another row names. The table is the only copy of the
  overrides, and the guide applies a step's level as silently as a stage's (INV-426). Enforced by
  `tests/test_working_depth_by_step.py`. (Source: GitHub issue #92.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here. Resolved as an amendment, it needs no id.)*
- **Commit:** d85e0da

## visualization-teardown-gate-names-the-live-url

- **Implemented:** 2026-11-30 (issue #87)
- **Files changed:**
  `source/skills/module-03b-truthset-visualization/visualization-api-reference.md`,
  `source/skills/module-03b-truthset-visualization/phase2-close.md`,
  `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`,
  `tests/test_teardown_gate_names_the_url.py` (new), `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed by reading the diff: it tells the guide
  to repeat the plugin's own recorded server URL (`host_port` or `port` from the module's
  checkpoint) before the teardown question and in its "no" reply; it states nothing about
  Senzing, the SDK or the MCP server, and rests on no absence claim. Server 1.47.1 via
  `get_capabilities`, 2026-11-30.
- **Summary:** Bootcamper feedback: at the end of Module 7 the guide asked "👉 Ready for me to
  stop the visualization server?" without repeating the server's URL, last given at step 3c
  before the whole Discover walkthrough, so the bootcamper could not decide whether to keep a
  server they could not find. The teardown gate in `visualization-api-reference.md` → "Server
  lifetime" now carries an anchored passage (`#teardown-url`), the single statement of the rule
  (INV-300): name the URL the bootcamper was given when the server started, in the disclosure
  before the question and again in the "no" / "not yet" reply; `http://localhost:<host_port>`
  when the module's server record (`m7_visualizations`,
  `truthset_visualization.checks.web_service`) holds a `host_port` (the container route,
  INV-387), otherwise `http://localhost:<port>`; never a hard-coded default such as `8080`;
  repeat the recorded URL as is, without probing; the URL sits before the 👉 (INV-211). The
  disclosure sentence now reads "Name the live URL and say that it goes dead", and the
  contract's own "no" / "not yet" paragraph says the server is still running at that URL. Module
  7's teardown and Truth Set visualization's Step 4 link the passage before their gate, beside
  their own server record, and in their "no" reply, and restate none of it. The pinned questions
  are unchanged word for word (INV-056). The no-server paths are unchanged: Module 7 still skips
  the teardown silently, and Truth Set visualization's `unavailable` path still names the
  snapshot. Step 3c's own hand-over line in Module 7 (`http://localhost:<port>`, under the
  container-route ⛔ that says to hand over the `confirm-viz` URL) is out of the issue's scope and
  unchanged. New `tests/test_teardown_gate_names_the_url.py` (13 tests) reads `source/`, so it
  holds for every assistant: `contract_problems` checks the passage sits inside "The teardown
  gate" before its questions and carries each clause (the `host_port`/`port` choice, the
  default ban, both records, the "no" reply, before the 👉, INV-211 and INV-387), and that the
  contract's "no" paragraph links it; `module_problems` checks each module's teardown links the
  rule before the gate beside its record and in its "no" reply, keeps its pinned question alone
  and word for word on its line, and restates no contract-only clause. Negative controls:
  removing the anchor, swapping the `host_port` URL for the `port` one, allowing a default,
  dropping the "no" reply clause or the contract's no-paragraph link, moving the passage after
  the questions, and, in each module, dropping either link, rewording the question, putting a
  URL after the 👉, and restating the rule are each reported.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of
  `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was
  not run locally; no workflow file changed.
- **Establishes no invariant** (INV-309). The issue scopes a new invariant out. The change
  applies INV-211 (a consent disclosure precedes its 👉), INV-387 (the container route's
  `host_port` URL) and INV-300 (one statement, pointed at) at the teardown gate; the new ⛔ cites
  INV-211 and INV-387 at its line, and the guard enforces those registered rules at a new site
  and states no new rule.
- **Commit:** uncommitted

## module-7-discover-handoff-asks-the-pinned-opt-in

- **Implemented:** 2026-11-30 (issue #86)
- **Files changed:** `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`,
  `tests/test_module7_discover_instructions.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed by reading the diff: it changes where
  the guide takes the Discover opt-in's wording from and quotes the plugin's own pinned
  question; it states nothing about Senzing, the SDK or the MCP server, and rests on no absence
  claim. Server 1.47.1 via `get_capabilities`, 2026-11-30.
- **Summary:** Bootcamper feedback: in Module 7 the guide asked "explore the Discover phase …,
  or move straight to wrapping up?", two choices joined by "or" that a bare "yes" cannot answer
  (INV-051). The step 3c → step 4 hand-off ("Next: Discover phase (step 4)") described the
  opt-in as a choice and did not carry the pinned question. It now says to load
  `phase2-discover.md` before asking anything and to ask its step-4 opt-in verbatim (INV-056),
  and quotes that question without a 👉 marker, naming `phase2-discover.md` step 4 as its
  source, so the hand-off is no turn of its own (INV-251). "The bootcamper can decline or exit
  early" became a statement that declining and leaving early are handled in
  `phase2-discover.md` and are not choices to offer in the question. The step-3c mention ("the
  next question is the Discover opt-in") now points to the same pinned question. The pinned
  question stays defined once, in `phase2-discover.md`; the hand-off's quote is a checked copy.
  The issue scoped the change to the hand-off, so `phase2-discover.md`'s own intro sentence
  ("It is opt-in, the bootcamper can decline or exit early …"), which sits just above the pinned
  question, is unchanged. New class `TheDiscoverHandoffAsksThePinnedOptIn` (8 tests) in
  `tests/test_module7_discover_instructions.py` reads `source/` for every assistant: it reads the
  pinned 👉 line from `phase2-discover.md` "Introduction and opt-in" rather than restating it,
  and reports a hand-off that no longer names `phase2-discover.md` or says "verbatim", a quote
  that differs from the pinned line after stripping 👉 and bold, a 👉 line in the hand-off,
  "decline or exit" in the hand-off, and a step-3c mention without the pointer. Negative
  controls: restoring the original sentence, changing one word of the quote, changing one word
  of the pinned question, dropping "verbatim" or the file name, marking the quote with 👉, and
  removing the step-3c pointer are each reported. Run against the hand-off on `main` before this
  change, the check reports five problems.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of
  `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was
  not run locally; no workflow file changed.
- **Establishes no invariant** (INV-309). The change applies INV-056 (pinned wording asked
  verbatim) and INV-051 (no "or"-joined choices) at one hand-off, as the issue's scope states;
  the guard enforces those registered rules at a new site and states no new rule.
- **Commit:** uncommitted

## manual-testing-guide-for-the-local-build

- **Implemented:** 2026-11-30 (issue #84)
- **Files changed:** `docs/manual-testing.md` (new), `docs/development.md`,
  `tests/test_manual_testing_guide_uses_the_local_build.py` (new), `specs/IMPLEMENTED.md`
  (this entry)
- **MCP re-check:** n/a (no Senzing fact). The guide covers how to install and start the
  bootcamp's local build in each assistant, and states nothing about Senzing, the SDK or the
  MCP server; re-confirmed by reading the guide for any Senzing claim before this entry was
  written.
- **Summary:** `docs/manual-testing.md` explains how to test this repository's build by hand on
  six surfaces: the Claude Code CLI, Claude Desktop, Kiro IDE, the Copilot CLI, the GitHub
  Copilot desktop app and the ChatGPT/Codex desktop app (the Codex CLI, Antigravity and Copilot in VS
  Code are out of scope, per the issue's revision 1). It has three rules for every run (install
  from `$DEV/dist`, never from GitHub; build again after every edit; start in a new numbered
  folder with only one copy of the bootcamp active), a shared setup, one section per surface
  and a checklist for each run that ends in a `checks.json` record. The built catalogs in
  `dist/` serve as a local marketplace for Claude, Copilot and Codex; Kiro installs the Power
  from its folder. Steps not yet run on a real client are marked *Unverified*, with what to
  check and, for Claude and Copilot, a CLI fallback (`claude plugin marketplace add` and
  `copilot plugin marketplace add` both accept a local path, checked on Claude Code 2.1.332 and
  Copilot CLI 1.0.112). `chatgpt` on the maintainer's machine starts the desktop app, so the
  ChatGPT section uses it that way. `docs/development.md` § *Trying a build locally* links to
  the guide. The new test builds into a scratch directory and asserts every `dist/...` path and
  catalog the guide names is written, that the guide covers all six surfaces, that no command
  block installs from GitHub or `Senzing/bootcamp`, that prose names `Senzing/bootcamp` only to
  warn against it, and that its only links are to hub.senzing.com. Negative controls plant a
  missing package path, a missing catalog, a marketplace command from `Senzing/bootcamp` and a
  GitHub URL as a source; each is caught. Prose is read a sentence at a time with whitespace
  collapsed (INV-346), and code blocks line by line, marked "Line-scoped by design (#84)";
  deleting "Never" from the guide's wrapped warning fails the test.
- **Establishes no invariant** (INV-309). The guide is maintainer documentation and states no
  rule the bootcamp itself must keep; the test guards a document's accuracy, not a product
  guarantee.
- **Commit:** uncommitted

## invariant-review-2026-11-20

**Not a spec** — the record of a `/review-invariants` session, attended by the maintainer.

- **Implemented:** 2026-11-20
- **Files changed:** `specs/INVARIANTS.md`, `specs/IMPLEMENTED.md`;
  `source/skills/bootcamp-preparation/SKILL.md` (citation sites);
  `tests/test_scaffold_citations_and_database_type.py` (back-citation) and
  `tests/test_invariant_enforcer_citations.py`
- **MCP re-check:** n/a (no Senzing fact)
- **Summary:** The one pending block was decided on the maintainer's yes.
  - **Registered:** INV-456, from #80's block, as drafted: Bootcamp preparation takes the
    programming languages it offers from `get_capabilities` alone, unfiltered by platform, and
    keeps a language a platform's install reply leaves out among the options, annotated. Filed
    under *MCP sourcing and tool contracts*. Cited at both rule sites in Bootcamp preparation's
    language lookup; a repository-wide scan for the rule's words found no other site.
  - **Ledger:** #80's entry now records its commit, `8b77a56`.
  - **Held:** none new. The four earlier holds were not re-offered; none of their revisit
    conditions was met.
  - **Guard:** the enforcer pair count was re-derived by the extractor, 393 to 394, with a note.
  - **Remains:** the queue is empty; four blocks are held.
- **Establishes no invariant of its own** (INV-309): INV-456 was established by the entry its
  block sits in.
- **Commit:** uncommitted

## module-2s-szbuildversion-json-provenance-is-stale-search-docs-now-names-the-linux-path

- **Implemented:** 2026-11-19 (issue #79)
- **Files changed:** `source/skills/module-02-sdk-setup/SKILL.md`,
  `tests/test_build_version_provenance_is_per_platform.py`,
  `tests/test_prescribed_search_queries.py`, `tests/test_step1_filesystem_fallback.py`,
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** server 1.46.1 (`get_capabilities`: `"server_version":"1.46.1"`), docs index
  2026-11-14 17:44 UTC, 2026-11-19. Tools called, read-only, before any file changed:
  `get_capabilities`; `search_docs(query='szBuildVersion.json build version file location',
  max_results=10)`; `sdk_guide(topic='install')` with `platform='macos_arm'`, `'windows'` and
  `'linux_apt'`. Outcome: still reproduces — the server contradicts the plugin's old wording.
  `search_docs` names `/opt/senzing/er/szBuildVersion.json` in two sections of
  `senzing-garage/aws-cloudformation-performance-testing/docs/performance-test-runbook.md`
  ("1.5 Verify the deployed image builds"), for the 4.x container images
  (`public.ecr.aws/senzing/...`), whose own check finds the file with `find /`; no hit names a
  path for an apt, yum or Homebrew install. `windows` still names `szBuildVersion.json` in its
  `gotchas[]` support data; `linux_apt` still never mentions the file. Each of the three install
  replies also carries the anti-pattern *"Using senzing-garage repos"*, which says that organization holds
  experimental, internal or legacy code; the bullet cites it for why the runbook corroborates
  rather than sources the path. The issue's premise holds, and the change is what it asked for.
  owner-checked: `sdk_guide(topic='install', platform='macos_arm')` — the install route that
  names the macOS support data, under `$(brew --prefix)/opt/senzing/data`, lists
  `address_datamodel`, `nomicon` and the `*TransRules.sz` modules and no `szBuildVersion.json`;
  with `search_docs` as the corpus route returning no macOS path, the macOS absence stands, and
  the marker's owner clause now names both routes.
- **Summary:** Module 2 Step 1's Linux bullet for `szBuildVersion.json` said "No MCP route
  states it", and the `MCP-NEGATIVE` marker behind it said `search_docs` serves no document giving
  the path on any platform (server 1.37.13, 2026-09-26). The bullet keeps the label "environment
  observation, not MCP-sourced" (INV-149) and the 2026-09-01 install observation
  (`BUILD_VERSION 4.4.0.26242`) as its source, with its date unchanged (INV-191). It now cites
  the `search_docs` call as corroboration, scoped to the 4.x container images and to the
  `senzing-garage` runbook that names the path, stamped server 1.46.1, docs index 2026-11-14
  17:44 UTC, 2026-11-19, and keeps its `linux_apt` sentence. The marker is narrowed to the
  macOS absence, records the Linux runbook hit, keeps the Windows owner note, names the
  `macos_arm` install route as an owner, and is dated server 1.46.1, 2026-11-19;
  `coverage_reports.py negatives --server 1.46.1` now reports 0 DUE. The `search_docs` record in
  `tests/test_prescribed_search_queries.py` is re-measured on the same stamp and keeps its
  `OFF TARGET BY DESIGN` band: the runbook sits below the top hits, so it is no route. The
  macOS and Windows bullets, `tests/test_mcp_negative_rationale_shape.py`'s historical quote and
  the recap example's sentinel path are untouched. `TheLinuxBulletCitesTheRunbookAsCorroboration`
  and `TheNegativeMarkerIsScopedToWhatTheServerStillLacks` replace the class that pinned the old
  claim; negative controls were run by restoring the old text: "No MCP route states it" fails two
  tests, the "on any platform" claim fails two, and the old 1.37.13 stamp fails one. No test was
  deleted.
- **Establishes no invariant** (INV-309). Treating a `senzing-garage` hit as corroboration
  rather than a source is decided for this bullet only, as the issue's revision 1 records, and no
  general rule is drafted. The rules this change applies are already in force and are unchanged:
  INV-149 (the observation label), INV-285 (provenance stated per platform), INV-191 (a stamp
  moves only for a check that ran) and INV-213 (an absence claim names its owning route).
- **Commit:** uncommitted

## bootcamp-preparations-language-list-may-offer-a-language-a-platform-does-not-support

- **Implemented:** 2026-11-19 (issue #80)
- **Files changed:** `source/skills/bootcamp-preparation/SKILL.md`,
  `tests/test_scaffold_citations_and_database_type.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** server 1.46.1 (`get_capabilities`: `"server_version":"1.46.1"`),
  2026-11-19. Tools called, read-only, before any file changed: `get_capabilities`;
  `sdk_guide(topic='install')` with `platform='macos_arm'`, `'windows'`, `'linux_apt'`,
  `'linux_yum'`, `'docker'`, and with no `platform`. Outcome: still reproduces — the server
  contradicts the plugin's old wording. The `macos_arm` and `windows` `gotchas` each say
  *"Supported languages on macOS: Java and C# (official), Rust and TypeScript (community). To use
  Python, switch to Docker or WSL2 (Linux container)."* (Windows the same, naming Windows), after
  *"The Senzing Python SDK is ONLY supported on Linux."* `linux_apt`, `linux_yum` and `docker`
  return no language list; with no `platform` the reply is the platform decision tree
  (`needs_input.parameter` is `platform`, five options). The issue's premise holds unchanged, and
  the change is what it asked for.
  owner-checked: `get_capabilities` — the full set, Python, Java and C# (official), Rust and
  TypeScript/Node.js (community-maintained wrappers); it is the route the language lookup uses
  and the one the rescoped marker names as owner.
- **Summary:** Bootcamp preparation's language lookup said the language set was
  "platform-independent" and that `sdk_guide(topic='install', platform=…)` returns "no language
  list at all". On server 1.46.1 the `macos_arm` and `windows` replies list the set without
  Python. The step now says so, with the reason (the Python SDK is Linux-only), and says the set
  is the same on every platform except for where Python runs. `get_capabilities` stays the only
  source of the offered list, and the step now also says not to filter it by platform. The
  verification stamp is 2026-11-19, server 1.46.1. The `MCP-NEGATIVE` marker is scoped to
  `linux_apt`, `linux_yum` and `docker` at the same server and date, and
  `coverage_reports.py negatives --server 1.46.1` lists it as current, not DUE. What the
  Bootcamper is offered does not change: Python stays an option on macOS and Windows, annotated
  with its cost and the server's routes, and the WSL2-on-macOS suppression note and Module 2's
  routing rules are untouched. `TheLanguageLookupGoesToTheToolThatCarriesIt` replaces the test
  that pinned "platform-independent" with assertions on the corrected wording, a negative control
  that rejects both retired claims (each fails against the old text), and a check that the
  marker, parsed with the negatives report's own grammar, names the three platforms and not
  `macos_arm` or `windows`. No test was deleted.
- **DEFERRED INVARIANT (resolved INV-456, registered by the maintainer 2026-11-20).** Bootcamp preparation offers the programming languages `get_capabilities` returns, unfiltered by platform. The rule already shipping, quoted:
    - ⛔ **Python stays among the options on macOS and Windows, annotated with its cost and the server's routes.** — in `source/skills/bootcamp-preparation/SKILL.md`
    - `source/skills/bootcamp-preparation/SKILL.md` — ⛔ `get_capabilities` is the only source of the offered list, the lookup is not routed to `sdk_guide`, and the set is not filtered by platform

  Enforced by `tests/test_scaffold_citations_and_database_type.py`
  (`TheLanguageLookupGoesToTheToolThatCarriesIt`).

  **Why it is not an existing invariant:** INV-280 settles which text is authoritative for a
  tool's coverage (`get_capabilities` over a declared schema), not where Bootcamp preparation's
  offer comes from or whether a platform's narrower install reply filters it. INV-224 binds where
  the options and their annotations render, not which options there are. INV-075 says the
  programming-language question is asked, and INV-002 binds what the Bootcamper builds, not the
  source of the offered list.

  The drafted wording:

  **INV-NNN** — Bootcamp preparation MUST take the programming languages it offers from `get_capabilities` alone: it MUST NOT route that lookup to `sdk_guide` or filter the offered set by a platform's install reply. Where a platform's install reply lists a narrower set and names an environment route for a language it leaves out, that language MUST stay among the options, annotated on its option with its cost and the routes the server names, never removed. Enforced by `tests/test_scaffold_citations_and_database_type.py` (`TheLanguageLookupGoesToTheToolThatCarriesIt`). (Source: GitHub issue #80.)
  *(written as NNN deliberately: this command cannot mint an id, and a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*
- **Commit:** 8b77a56

## invariant-review-2026-11-18

**Not a spec** — the record of a `/review-invariants` session, attended by the maintainer.

- **Implemented:** 2026-11-18 to 2026-11-19
- **Files changed:** `specs/INVARIANTS.md`, `specs/IMPLEMENTED.md`; citation sites in
  `source/skills/` (the ground rules, module completion, packaging, Bootcamp preparation and
  Modules 0 to 7), `source/hooks/README.md`, `source/scripts/feedback-capture.py`,
  `source/scripts/package_bootcamp.py`, `hosts/_shared/hook_adapter.py`,
  `hosts/copilot/fragments/interface-naming.md`, `hosts/kiro/files/skills/`,
  `tools/bootcamp_build/` (`emit.py`, `site.py`, `validate.py`); back-citations and rule-line
  citations in `tests/`, and `tests/test_invariant_enforcer_citations.py`
- **MCP re-check:** n/a (no Senzing fact)
- **Summary:** Every pending block was decided, each on its own yes, and each decision is its
  own commit on branch `1-docktermj-7`.
  - **Registered:** INV-433 to INV-455, 23 invariants. INV-435 was split out of the INV-132
    amendment at review.
  - **Amendments applied:** dated notes on INV-050, INV-055, INV-057, INV-132, INV-167,
    INV-200, INV-223, INV-227, INV-252, INV-304, INV-307, INV-350, INV-351, INV-360 (worded as
    its retirement), INV-380, INV-427 and INV-430.
  - **Wording changed at review, with a second yes on the changed text:** the maintainer struck
    dated lists of current members and status snapshots ("on 2026-11-17 no record…", "today
    the Claude package alone", "when this rule was drafted…") from INV-167, INV-200, INV-439,
    INV-442, INV-443, INV-444, INV-446, INV-447, INV-448, INV-449 and INV-453, and an extra
    sentence from INV-057. Each block records what was struck.
  - **Held:** one, the share-profile block from #46. Revisit after `dry-run` phase 3 has
    exercised packaging. The three earlier holds were not re-offered; none of their revisit
    conditions was met.
  - **Guard:** the enforcer pair count was re-derived by the extractor at each decision, 360 to
    393, with a note per change.
  - **Remains:** the queue is empty; four blocks are held.
- **Establishes no invariant of its own** (INV-309): every id it registered or amended was
  established by the entry its block sits in.
- **Commit:** uncommitted

## dated-mcp-rationales-and-quotations-in-shipped-text-no-longer-reproduce

- **Implemented:** 2026-11-18 (issue #38)
- **Files changed:** `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md`,
  `source/skills/module-05-data-quality-mapping/SKILL.md`,
  `source/skills/module-02-sdk-setup/SKILL.md`,
  `source/skills/bootcamp-onboarding/ground-rules.md`,
  `source/skills/module-03b-truthset-visualization/visualization-api-reference.md`,
  `source/skills/module-06-data-processing/phaseD-validation.md`,
  `source/skills/module-03-system-verification/phase1-verification.md`,
  `source/skills/module-04-data-collection/SKILL.md`,
  `source/skills/module-06-data-processing/phaseA-build-loading.md`,
  `source/skills/module-06-data-processing/phaseB-load-first-source.md`,
  `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`,
  `source/skills/module-07-query-visualize-discover/phase2-discover.md`,
  `source/skills/module-07-query-visualize-discover/phase2b-discover.md`,
  `source/scripts/senzing_viz_server.py`, `specs/DECLINED.md` (the two markers, by the
  maintainer's decision of 2026-11-18), `tests/test_step2_record_type_contradiction.py`,
  `tests/test_payload_key_collides_with_registered_feature.py`,
  `tests/test_the_2026_09_30_audit_rules_cite_their_invariants.py`,
  `tests/test_quality_assessment_type_name_check.py`,
  `tests/test_globalization_retrieval_strategy.py`, `tests/test_license_env_var_absent.py`,
  `tests/test_loader_concurrency_reads_database_type.py`,
  `tests/test_prescribed_search_queries.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** server 1.46.1 (`get_capabilities`: `"server_version":"1.46.1"`), docs index
  built 2026-11-14 17:44 UTC (`"index_built"` in every `search_docs` reply, 13404 documents),
  2026-11-18. Outcome: the claims mostly still reproduce; ten rationales or quotations did not and
  are corrected; two markers are findings, left untouched (below). Tools called, read-only, each
  marker re-asked individually with its own call and parameters, every `search_docs` call at the
  default result count with all ten hits read, the owning route re-asked where it differs, and
  every call made before any file changed: `get_capabilities`, `mapping_workflow` (start, step 1,
  step 2 with a legacy `embedded_master` payload lacking `embedded_in`, step 2 with
  `record_type='MIXED'`; synthetic labels only, no data), `analyze_record`, `sdk_guide`,
  `generate_scaffold`, `get_sdk_reference`, `search_docs`, `find_examples`, `reporting_guide`,
  `explain_error_code`, and the declared tool schemas of `find_examples`, `generate_scaffold` and
  `download_resource` read from the tool manifest. `submit_feedback` and `download_resource` were
  not called. Quotes that decided a correction:
  - `mapping_workflow` step 2: *"set record_type to the DOMINANT type (e.g. PERSON or ORGANIZATION
    — do NOT send "MIXED": it is not a type, only a literal string here)"*; its `advance_schema`
    `record_type` is `"type":"string"` with *"any other value (e.g. VEHICLE) is accepted"*, no
    enum; sending `MIXED` returns *"record_type 'MIXED' is not one of the usual values ...; any
    value is accepted, so this is advisory only"*; the legacy shape *"is also still accepted for
    backward compatibility"*; without `embedded_in` the reply is
    `"schema_plan[1] (employer): 'embedded_master' requires 'embedded_in'"`.
  - `mapping_workflow`'s tool description: *"The call needs both arguments present; it does NOT
    need the file to exist."* (the quoted *"The call WILL FAIL without both"* is gone).
  - `analyze_record(workspace_dir='data/mapping')` `validation_guidance.valid_shapes`: *"(2)
    feature attributes at the record root — flat, still supported"*;
    `sdk_guide(topic='load', language='python', record_count=100)`: *"the flat/legacy shape
    (feature attributes at the record root ...) is NOT one of these problems — the Entity
    Specification still supports it"*.
  - `download_resource`'s declared schema: `filename`, `filenames`, `inline`, `offset`, `version`,
    `workspace_dir`.
  - `search_docs(query='globalization')`: the "What languages does Senzing support?" section is
    returned, sixth; the Rust SDK's `GLOBAL_ENVIRONMENT` is not.
  - `search_docs(query='NEED_REEVALUATION how entity final state')`: the field appears in the how
    flags page's payloads and in the Java `SzEngine` reference's `howEntity` example result; the
    top hit is a bootcamp repository's script.
  - `sdk_guide(topic='install', platform='macos_arm', language='python')`: compatibility note
    *"(1) Pick a different language — Java and C# are officially supported on macOS and Windows;
    Rust and TypeScript are community-supported on all platforms. (2) Pick a different environment
    — use Docker or WSL2"*, plus a `next_steps` entry for the docker install.
  - `mapping_workflow(action='start')` step 1: *"a `curl` download from this server over HTTP, or
    a local extract command when the server runs over stdio"* (no "stdio/airgap mode").
  owner-checked: `get_sdk_reference(topic='response_schemas', filter='how_entity_by_entity_id')`
  — `HOW_RESULTS.FINAL_STATE.NEED_REEVALUATION` `{"field_type":"integer"}`, no description (the two
  NEED_REEVALUATION absence markers).
  owner-checked: `analyze_record` and `sdk_guide(topic='load')` — both state the root-key
  consequence, so that marker is now a routing negative; `search_docs` with the marker's query
  still returns no section stating it.
  owner-checked: `sdk_guide(topic='install', platform='macos_arm', language='python')` — declines
  the platform, no `install_commands`, `env_vars` or `gotchas` (the macOS PYTHONPATH absence).
  owner-checked: `sdk_guide(topic='install', platform='docker', language='csharp'|'typescript')` —
  *"It must also already contain your language runtime (python3, a JDK, .NET or Node.js)"*, no
  install command (the container toolchain absence).
  owner-checked: the tool manifest's declared schemas — neither `find_examples` nor
  `generate_scaffold` declares `inline`.
- **Summary:** `coverage_reports.py negatives --server 1.46.1` listed 37 due markers this issue
  owns (34 under `source/skills/`, one in `source/scripts/senzing_viz_server.py`, two in
  `specs/DECLINED.md`) and 5 current ones (#35, #36, #37, left alone). Each of the 37 was
  re-asked on its own call. After the change the report lists 2 due, the two findings below, and
  none of the out-of-scope three, which their merged issues had already re-dated. Line numbers
  are at `5aaba2a`.
  - **Holds, re-dated to server 1.46.1, 2026-11-18 (25):** `phase2-data-mapping.md:417`
    (`embedded_in`), `senzing_viz_server.py:2351`, `module-02-sdk-setup/SKILL.md:374`, `:378`,
    `:403`, `:435`, `:523`, `:1108`, `:1554`, `:1754`, `:1777`, `:2323`,
    `module-04-data-collection/SKILL.md:1662`, `phaseA-build-loading.md:429`,
    `phaseB-load-first-source.md:156`, `phase1-query-visualize.md:454` and `:490`,
    `phase2-discover.md:189`, `phase2b-discover.md:380`, `phaseD-validation.md:509`,
    `ground-rules.md:556`, `:1107` and `:1134` (the two the dry run did not re-ask),
    `phase1-verification.md:285`, `specs/DECLINED.md:126`.
  - **Corrected (10):** `specs/DECLINED.md:135` (owner clause quotes the current step-1 stdio
    wording and the SENZ9000 binary line); `module-02-sdk-setup/SKILL.md:1680` (the reply also
    offers Rust and TypeScript) and `:2410` with its prose (the reply also carries a `next_steps`
    pointer to the docker install); `module-02-sdk-setup/SKILL.md:901` (the Dockerfiles that add
    python3 do so on a Senzing runtime image; the owner's sz-napi minimums cite the README, which
    carries both); `module-05-data-quality-mapping/SKILL.md:97` with its prose (the bare call now
    returns the UTF-8 section, behind other Guide sections; the Rust hit is gone) and `:111`
    (it leads with the template files, which are not all of its hits); `phaseD-validation.md:720` and
    `visualization-api-reference.md:516` (the field also appears in the Java reference's
    `howEntity` example; the latter's "the only hits" no longer held); `ground-rules.md:647` with
    its prose (`download_resource` also declares `workspace_dir`);
    `phase2-data-mapping.md:877` (now a routing negative, owner `analyze_record` and
    `sdk_guide(topic='load')`).
  - **The twelve sites under Problem.** `ground-rules.md:629` is the `:647` marker above;
    `phaseD-validation.md:504` belongs to #36 and is current; `visualization-api-reference.md:516`
    and `phase2-data-mapping.md:876` are above; `:1056` and `:1083` are `:1107` and `:1134`;
    `module-02-sdk-setup/SKILL.md:1649` and `:2381` are the `:1680` and `:2410` markers;
    `module-05-data-quality-mapping/SKILL.md:97` is above. `phase2-data-mapping.md:190-191` now
    quotes *"The call needs both arguments present"*, and `:398` *"also still accepted for backward
    compatibility"*, each stamped. The mixed-type note (`:595-602`) is retired under its own
    condition at `:648`: the step-2 prose and its `advance_schema` agree, so the contradiction
    paragraph, the MIXED-warning paragraph and the retirement sentence are gone, and the ⛔
    (INV-280) rule now reads "send the source's dominant type as `record_type`, never `MIXED`",
    cited to the step-2 quote above. The Retype bullet calls it "one of the source's real types"
    where it said "enum-valid", since `record_type` is no longer an enum. The paragraph at
    `:865-873` loses its OBSERVATION-ONLY label and cites `analyze_record` and
    `sdk_guide(topic='load')` for the consequence, keeping its 2026-08-17 first observation. It
    names that route as "`sdk_guide`'s `load` topic": the literal call form in step 11 makes
    `tests/test_build_and_run_statement.py` read the step as one that writes SDK code.
  - **Findings, left untouched with their old version and date (2).**
    1. `module-02-sdk-setup/SKILL.md:239`. `search_docs(query='szBuildVersion.json build version
       file location')` now returns, at ranks 9 and 10, a `senzing-garage` performance-test
       runbook naming `/opt/senzing/er/szBuildVersion.json` for 4.x container images, so "no
       indexed document gives that file's path on any platform" no longer holds as written.
       Correcting it would also change the Linux bullet's "No MCP route states it" provenance
       (INV-149), and whether a `senzing-garage` runbook counts as a source is a judgment: the
       server's own anti-pattern says `senzing-garage` "contains experimental/internal/legacy
       code". Its evidence slot in `tests/test_prescribed_search_queries.py` is left as is too.
    2. `bootcamp-preparation/SKILL.md:295`. `sdk_guide(topic='install', platform=…)` "returns no
       language list at all" holds for `linux_apt`, but the `macos_arm` and `windows` replies'
       gotchas now say *"Supported languages on macOS: Java and C# (official), Rust and
       TypeScript (community)"* (and the same for Windows). Correcting it contradicts the step's
       reasoning that the language set is platform-independent, which decides what the guide
       offers, so it is the maintainer's call.
  - **Tests.** Each test that pinned retired wording now asserts the corrected wording and has a
    negative control; none is deleted. `test_step2_record_type_contradiction.py` pins the retired
    note (its kept and retired sentences, with a mutation for each);
    `test_payload_key_collides_with_registered_feature.py` pins the cited routes and the routing
    owner, and rejects the observation-only label and the old owner;
    `test_the_2026_09_30_audit_rules_cite_their_invariants.py` moves its INV-280 row's phrase with
    the rule and rejects the old phrase; `test_quality_assessment_type_name_check.py` reads the
    new Retype wording, scopes its never-`MIXED` check to the Retype bullets (the rule line now
    says it too) and rejects "enum-valid"; `test_globalization_retrieval_strategy.py` finds the
    trap paragraph by the property it states rather than by a hit's name and rejects both retired
    claims; `test_license_env_var_absent.py` requires the license marker's stamp to postdate the
    lapse rather than pinning 1.39.0, and `test_loader_concurrency_reads_database_type.py` does
    the same for the out-of-sync marker (no older than 1.36.0). In `test_prescribed_search_queries.py`, the evidence slots
    re-measured here carry the new stamp, and the five whose reply moved are rewritten.
  - **Every assistant.** The change is guidance text, HTML-comment markers and one code comment;
    nothing names an assistant and nothing sits in a host marker.
    `python3 -m tools.bootcamp_build check` passes.
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. The tests read text and call no server. Verified on Linux
    only, with Python 3.12.3. The change carries no platform branch (INV-001) and names no
    programming language's own mechanism beyond what the markers quote (INV-002).
  - **Differs from the issue.** The issue counted 26 holds on 2026-11-17; on 2026-11-18, read at
    all ten hits, 25 hold, 10 are corrected and 2 are findings. The issue's line numbers are from
    an older commit. The issue named `test_mcp_call_contracts.py`; it needed no change.
- **Follow-up, drafted and not filed.** (1) `module-05-data-quality-mapping/SKILL.md`'s ⛔ line
  "a bare `search_docs(query="globalization")` does not reach this material" is looser than what
  the server returns (it reaches the UTF-8 section, below other sections); a rule line, so not
  edited here. (2) `phase2-data-mapping.md` rule 1 says `start` requires `data.workspace_dir`;
  the server now accepts `workspace_dir` at the top level or inside `payload`/`data`. The shown
  call still works, and changing the rule changes what the step tells the guide to do. (3) The
  two findings above.
- **Upstream:** not applicable. No server defect was found.
- **Invariants.** Establishes no new invariant, and no invariant's text needs a correction: the
  ⛔ (INV-280) rule keeps its instruction and citation, and INV-336's "the predominant
  post-retype type as `record_type`, never `MIXED`" still matches step 10. The register is not
  edited (INV-365).
- **Commit:** uncommitted

## the-kiro-install-page-and-location-note-contradict-the-kiro-package

- **Implemented:** 2026-11-17 (issue #42)
- **Files changed:** `hosts/kiro/fragments/site-before.html`, `hosts/kiro/host.json`,
  `tests/test_kiro_skills_say_where_they_are.py`, `tests/test_bootcamp_build_site.py`,
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it changes what one install page says about Python and the order in which one note tells
  the guide to look for the bootcamp's own files. Neither says anything about Senzing or
  about what the Senzing MCP server serves. Module 5's analyzer floor is not touched. No
  absence claim about the server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** The Kiro install page and the Kiro location note each said something the Kiro
  package does not do. Both now agree with it. These are findings 10 and 11 of
  `production-readiness-audit-2026-11-17`.
  - **The page.** The Python item in `hosts/kiro/fragments/site-before.html` is the text the
    issue gives, byte for byte: "Python 3, available as `python3` on the `PATH`", the sentence
    on the graduation recap and the optional hooks, and the Windows sentence the Claude,
    ChatGPT and Antigravity pages carry. "3.10 or later" and "Any command name works" are gone.
    The page states no minimum Python version, because none is recorded for the bootcamp's
    own scripts and this change measured none.
  - **The note.** `options.skill_location_note` in `hosts/kiro/host.json` had two sentences
    for a bootcamp missing from the Kiro home, with no order between them, and none for a
    bootcamp found nowhere. They are replaced by one sequence. After "Read the files from
    there" the note says: if the bootcamp is not there, look in these places, in this order,
    and take the first one that holds the bootcamp as the bootcamp's directory.
    1. `powers/installed/senzing-bootcamp/` inside the directory `KIRO_HOME` names
    2. a `senzing-bootcamp` directory anywhere inside `powers/` in the directory `KIRO_HOME`
       names
    3. `powers/installed/senzing-bootcamp/` inside `.kiro` in the user's home directory
    4. a `senzing-bootcamp` directory anywhere inside `powers/` in `.kiro` in the user's home
       directory

    Then: places 1 and 2 apply only when `KIRO_HOME` is set, and when none of the four places
    holds the bootcamp the guide stops and tells the bootcamper that the bootcamp's files were
    not found. The sentence that forbids a search of the rest of the filesystem follows,
    unchanged.
  - **What the note keeps.** Everything before the sequence is unchanged: the bootcamp's
    directory and the skill's directory inside the Kiro home, what the Kiro home is with
    `%USERPROFILE%` named for Windows, and what "this skill directory", `<this-skill-dir>`,
    every `../` path and `${PLUGIN_ROOT}` resolve to. It is still one unwrapped line, stated
    once in each skill, with no `~` in it, and its ⛔ still cites INV-252 on that line.
  - **Decided here, because the issue gives the places and not the words.**
    - The note says "the directory `KIRO_HOME` names" where the issue says "the value of
      `KIRO_HOME`". The place is the same.
    - The guide takes the first place that holds the bootcamp "as the bootcamp's directory",
      so `${PLUGIN_ROOT}` and every `../` path follow the place that was found.
    - The sequence lists all four places although the location stated above it is already
      place 1 when `KIRO_HOME` is set and place 3 when it is not. One list in one order was
      preferred to a shorter list that depends on which case the reader is in.
    - The note has two conditions and each has one instruction: "If the bootcamp is not
      there" opens the sequence, and "If none of the four places holds the bootcamp" gives
      the stop.
  - **Built output.** A build of `6fe4627` and a build of this change were compared with
    `diff -r`. The Claude, Copilot, ChatGPT and Antigravity packages are identical, and so are
    the three catalogs, the public pages and those four assistants' install pages. Nineteen
    files differ: the Kiro install page, at its Python item only, and the 18 Kiro `SKILL.md`
    files, each at its note line only.
  - **Tests.** `tests/test_kiro_skills_say_where_they_are.py` goes from 14 tests to 18 and
    `tests/test_bootcamp_build_site.py` from 7 to 9.
    - For every Kiro skill, the first module now asserts that the note states each of the
      four places once and in that order, that the sentence opening the sequence comes before
      them, that the sentence limiting places 1 and 2 comes after them, and that the stop is
      stated once, after the last place and before the ban on searching the filesystem. It
      asserts that the two replaced sentences are gone and that the note's conditions are
      exactly the two above. The assertions for INV-252's note are kept as they were: the
      two directories, the Kiro home, what each reference resolves to, the two sentences on
      searching, no `~`, and one note on one line in each skill.
    - Negative controls run on every pass against the built note: places 2 and 3 exchanged,
      the home directory put before `KIRO_HOME`, the last place taken out, the stop taken
      out, the stop moved before the places, and the stop given twice. Each is reported.
    - The second module gains one test over every assistant `load_hosts()` returns. It reads
      each built install page, requires `<code>python3</code> on the <code>PATH</code>` and
      refuses "Any command name works". It fails when it read no assistant (INV-265). A
      second test holds the Kiro page to the item above, once, and to no "3.10 or later".
    - Negative control run once, on an export of `6fe4627` holding only the two changed test
      files. The site module reports `FAILED (failures=2)`: the all-assistants test fails for
      Kiro alone, and the Kiro test fails. The Kiro module reports `FAILED (failures=55)`:
      the three new assertions fail for each of the 18 skills, and the control test fails.
  - **Not observed.** No run on Kiro was made, so `hosts/kiro/checks.json` and
    `options.skill_location_sources` are unchanged. The tests read the words of the note and
    of the pages. They do not show which place a guide looks in first, that Kiro honors
    `KIRO_HOME`, or that `python3` is on any bootcamper's `PATH`. No recorded run tested
    `KIRO_HOME`. Verified on Linux only, with Python 3.12.3. The change is text and two test
    modules that use the standard library and have no branch on the platform (INV-001).
  - **Compatibility.** An installed Kiro Power keeps the old note until it is updated. The
    published Kiro page changes at the next promotion.
  - **Found and not changed, as out of scope. Each is drafted here and not filed.**
    1. **Not filed.** *The Kiro hooks-setup skill does not say which command starts the
       installer.* `hosts/kiro/files/skills/bootcamp-hooks-setup/SKILL.md` says to run the
       installer "with the Python interpreter the bootcamp uses for its own scripts" and
       writes the command as `<python> …/install_hooks.py`. The package's other commands
       name `python3`, and the page now requires `python3` on the `PATH`. The issue puts
       this skill out of scope. The question for the maintainer is whether the skill should
       name `python3` as the rest of the package does.
    2. **Not filed.** *The note does not say which copy to take when `powers/` holds more
       than one `senzing-bootcamp`.* Places 2 and 4 look anywhere inside `powers/`. The issue
       puts this out of scope, and the note still does not say.
- **Invariants.** The register is not edited here (INV-365). The change rewords one
  hard-rule line, the note's, and it still cites INV-252 on its own line:
  `conformance.py since --since-last-audit` reports it outside the corpus, and the
  cited-or-deferred gate checks it at its whole source line. The change ships two rules the
  register does not hold, each stated in one ⛔ line of a test's docstring. `since` does not
  report those, because `tests/` is not a rule home. The two blocks below cover them
  (INV-309). The first is an amendment and not a new rule because the order and the stop
  belong to the note INV-252 already governs. The issue says INV-252 holds as written and
  puts the register's text out of scope, so that block changes nothing there: it drafts the
  dated note that would bind the order and the stop, for the maintainer to apply or hold.
  Until then only the test holds them. The second is a new rule because no registered
  invariant says what an install page tells a reader about Python.

- **PROPOSED AMENDMENT to INV-252 — applied 2026-11-18 by the maintainer.**
    - ⛔ **If the bootcamp is not there, look in these places, in this order, and take the first one that holds the bootcamp as the bootcamp's directory** — in `hosts/kiro/host.json`
    - ⛔ **If none of the four places holds the bootcamp, stop and tell the bootcamper that the bootcamp's files were not found.** — in `hosts/kiro/host.json`

  INV-252, as amended on 2026-11-16 (issue #11), defines the Kiro home and forbids a search
  of the filesystem. It gives no order of places to look when the bootcamp is not at the
  stated location, and nothing for a bootcamp that is in none of them. The note that shipped
  under it had two sentences for one condition and no order between them. Without the note
  below, a later edit can put two unordered fallbacks back, or take the stop out, and
  contradict no registered rule. Enforced by `tests/test_kiro_skills_say_where_they_are.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-252** — (⚠️ **Dated note, 2026-11-17 (#42): a location note gives one order of places to look and ends in a stop; the Kiro home, the per-platform record and the ban on searching the filesystem above are unchanged.** Where a package's location note says where to look when the bootcamp is not at the location it states, it MUST give the places as one ordered sequence, tell the guide to use the first place that holds the bootcamp, and, after the last place, tell the guide to stop and tell the bootcamper that the bootcamp's files were not found. No condition in the note MAY carry two instructions. On Kiro the order finishes one Kiro home before the next: (1) `powers/installed/senzing-bootcamp/` inside the directory `KIRO_HOME` names; (2) a `senzing-bootcamp` directory anywhere inside `powers/` in the directory `KIRO_HOME` names; (3) `powers/installed/senzing-bootcamp/` inside `.kiro` in the user's home directory; (4) a `senzing-bootcamp` directory anywhere inside `powers/` in `.kiro` in the user's home directory. Places 1 and 2 apply only when `KIRO_HOME` is set. The note does not say which copy to take when `powers/` holds more than one `senzing-bootcamp`. Enforced by `tests/test_kiro_skills_say_where_they_are.py`, which reads the order the note states in every built Kiro skill and **cannot** establish which place a guide looks in first, or whether Kiro honors `KIRO_HOME`: on 2026-11-17 no run recorded in `hosts/kiro/checks.json` tested `KIRO_HOME`.)

- **DEFERRED INVARIANT (resolved INV-433, registered by the maintainer 2026-11-18).** Every assistant's install page states the Python requirement its package relies on. The rule already shipping, quoted:
    - ⛔ **Every assistant's install page states the Python requirement its package relies on: `python3` on the `PATH`.** — in `tests/test_bootcamp_build_site.py`

  Enforced by `tests/test_bootcamp_build_site.py`.

  **Why it is not an existing invariant:** INV-052 says a hook is invoked as `python3`, and
  binds the package. An install page is in no package. INV-428 and INV-429 bind what an
  install page says about a model and an effort. INV-347 gives Module 5's analyzer a floor
  of its own and checks it there. None of them says what a page tells a reader about Python
  before the install, so the Kiro page said "Python 3.10 or later" and "Any command name
  works" and contradicted no registered wording.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — Every assistant's install page (its "before you start" list, `hosts/<assistant>/fragments/site-before.html`) MUST state the Python requirement the assistant's package relies on, `python3` on the `PATH`, in the words `<code>python3</code> on the <code>PATH</code>`, and MUST NOT say that any command name works. Each package runs the bootcamp's bundled scripts as `python3`, so a `python` or `py` command alone does not meet the requirement, and a page MAY say how to add a `python3` entry where only one of those is installed. Enforced by `tests/test_bootcamp_build_site.py`, which reads the built install page of every assistant `load_hosts()` returns and fails when it read none (INV-265). It reads each page's words and **cannot** establish that `python3` is on a bootcamper's `PATH`. It does not report a page that states a minimum Python version: none is recorded for the bootcamp's own scripts, only the Kiro page is held to not saying "3.10 or later", and Module 5's analyzer floor is INV-347's. (Source: `the-kiro-install-page-and-location-note-contradict-the-kiro-package`, GitHub issue #42, 2026-11-17.)

- **An older entry edited, with the maintainer's yes (2026-11-18).** The applied
  `PROPOSED AMENDMENT to INV-252` block in `the-kiro-package-states-its-installed-path-for-linux-only`
  quoted the note sentence this issue removes, so `tests/test_deferral_quotes_match_their_source.py`
  failed. Its quote is shortened to the leading sentence, `(INV-252) Read the files from there.`,
  which still ships. Nothing else in that entry changed, and the applied note in
  `specs/INVARIANTS.md` is untouched. The unattended run stopped here because a run may not
  edit another entry; the maintainer approved this edit on issue #42's resume.
- **Commit:** uncommitted

## maintainer-documents-and-skills-describe-tools-and-guards-that-are-not-here

- **Implemented:** 2026-11-18 (issue #48)
- **Files changed:** `README.md`, `.claude/CLAUDE.md`, `tests/README.md`,
  `docs/model-selection.md`, `tools/bootcamp_build/render.py` (module docstring),
  `tools/bootcamp_build/model.py` (`Host.fragment_path` docstring),
  `.claude/skills/production-readiness-audit/SKILL.md`,
  `.claude/skills/production-readiness-audit/conformance.py`,
  `.claude/skills/compact-dev-environment/SKILL.md`,
  `.claude/skills/delegate-to-mcp-server/SKILL.md`, `.claude/skills/dry-run/SKILL.md`,
  `.claude/skills/review-invariants/SKILL.md`,
  `.claude/skills/review-invariants/pending_invariants.py` (one comment),
  `.claude/skills/release/SKILL.md`, `tests/test_conformance_scans.py`, `specs/IMPLEMENTED.md`
  (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-18 against the change
  itself: it corrects what maintainer documents, skills, docstrings and help text say about this
  repository's build, tests, ledger and promotion, and adds one output line to two audit scans.
  It states nothing about the Senzing SDK, the Senzing MCP server or any Senzing behavior. No
  MCP tool was called.
- **Summary:** findings 30, 31 and 32 of `production-readiness-audit-2026-11-17`. Every
  statement the issue lists now says what the repository does today, read at `7f41ed1` after
  the earlier merges of this run.
  - **Layout documents.** `README.md` and `.claude/CLAUDE.md` name `host:except` beside
    `host:only`. `README.md` no longer says text outside a marker is copied unchanged: it says
    the build also changes such text and names each case `tools/bootcamp_build/emit.py` makes,
    a command built as a skill (the `name:` line, `../skills/` rewritten to `../`, the
    sibling-skills note), the `skill_location_note` appended to every `SKILL.md`, and, since
    #39, the read-to-the-end note at the top of every package Markdown file over
    `READ_CUT_CHARACTERS` outside the docs directory. The `render.py` docstring agrees with it.
    `check`'s list says names of an assistant are counted against the ceilings in
    `tools/bootcamp_build/neutrality.json` and fail above a ceiling or below it until it is
    lowered, and names the skill frontmatter problems `skill_problems()` reports.
    `tests/README.md` says the build never puts the tests in a package.
    `Host.fragment_path`'s docstring says `hosts/_shared/fragments/` is optional and absent,
    with no code change. `docs/model-selection.md` says every skill under `source/skills/` has a
    row and the five commands have none; no row is added.
  - **Skills.** The five sentences that cited `tests/test_specs_are_frozen.py` or
    `specs/FROZEN-MANIFEST.txt` keep their rule (no new file under `specs/`, INV-307), cite the
    table in `specs/README.md` as the list of files that belong there, and say the frozen
    archive of the spec files is in the repository that file names. None says a test rejects a
    file. The three `propagate.sh` sentences name `python3 -m tools.bootcamp_build promote` and
    the four kinds of path `promote.py`'s docstring lists. `release/SKILL.md` no longer names
    `tests/test_maintainer_tooling_stays_out_of_public.py` or claims a test enforces the rule.
    `compact-dev-environment` keeps its root location for `RENUMBERING.md`, its warning against
    `docs/` now giving today's reason. The `pending_invariants.py` comment says the manifest is
    not here and `frozen_names()` returns an empty set; its code is unchanged. The issue's
    search prints exactly its two lines: `conformance.py:614` and the `FROZEN_MANIFEST =`
    assignment.
  - **The audit tool.** `production-readiness-audit/SKILL.md` and the `--since-last-audit` help
    of `since` and `reverse-check`, now one constant `SINCE_LAST_AUDIT_HELP`, say the range
    starts at the newest audit entry whose `Commit:` names a commit here and otherwise at the
    `Fallback commit` line of `specs/IMPLEMENTED.md`, with a `FALLBACK` line printed. No hash is
    copied (INV-432). `duplication` prints `CORPUS: source (<n> file(s)) — and .md only.` and
    `size` prints a `CORPUS:` line naming `source`'s `.md` files and the `.py` files directly
    under `source/scripts`, on every run (INV-431, INV-308). Both read the same files as before,
    so their recorded figures do not move.
  - **Tests.** `TestDuplicationAndSizeNameTheRootTheyRead` in `tests/test_conformance_scans.py`
    asserts both lines on fixture runs that find nothing (no repeated passage; no Markdown
    file), on a fixture with a bundled script, and on the live repository.
  - **One wording found by a guard.** "the frozen spec archive" read to
    `tests/test_compact_dev_environment_leaves_specs_frozen.py` as an instruction to archive a
    spec, so every site says "the frozen archive of the spec files" instead.
  - **Not changed.** `specs/INVARIANTS.md` (INV-365); any file under `source/`, `hosts/`,
    `site/` or `public/`, so no assistant's package changes. No run on a real assistant was
    made, so nothing is added to any `hosts/<assistant>/checks.json`. Verified on Linux only,
    with Python 3.12.3; the change is prose, docstrings, help text and two `print` lines, and
    the new test uses `tempfile` and `subprocess` with `sys.executable`, which hold on macOS and
    Windows too.
- **Invariants.** The register is not edited here (INV-365). This entry establishes no new
  invariant. The new `CORPUS:` lines meet INV-431, already registered, and the help text states
  INV-432. Six registered invariants name a guard or a tool this repository does not carry, so
  this entry queues six `PROPOSED AMENDMENT` blocks below, each a dated note of facts only. None
  proposes a change to a requirement, and none retires an invariant: that is the maintainer's
  decision in `/review-invariants`.

- **PROPOSED AMENDMENT to INV-304 — applied 2026-11-18 by the maintainer.**
    - ⛔ **This skill is development-repo only and must NOT be propagated to the public plugin repo.** — in `.claude/skills/release/SKILL.md`

  INV-304 governs "the propagate mirror" and names `propagate.sh` and its enforcer
  `tests/test_maintainer_tooling_stays_out_of_public.py`. Neither is in this repository, and
  `tests/test_invariant_enforcer_citations.py` lists the test as not carried. Without a note,
  the register describes a mirror nobody runs, and #48 found a skill still citing the absent
  test as the reason the rule is "enforced rather than remembered".

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-304** — (⚠️ **Dated note, 2026-11-18 (#48): `propagate.sh` is not in this repository;
  no requirement changes.** Since the one-repository migration of 2026-11-14, promotion is
  `python3 -m tools.bootcamp_build promote`, which writes only the paths the docstring of
  `tools/bootcamp_build/promote.py` lists: every assistant's package under `plugins/`, each
  assistant's catalog file, `docs/` from `site/`, and each file under `public/` at the same path
  from the root. The enforcer named above, `tests/test_maintainer_tooling_stays_out_of_public.py`,
  is not carried into this repository.)

- **PROPOSED AMENDMENT to INV-307 — applied 2026-11-18 by the maintainer.**
    - ⛔ **Never write a new file under `specs/`.** — in `.claude/skills/production-readiness-audit/SKILL.md`

  INV-307 requires the frozen set to be pinned in `specs/FROZEN-MANIFEST.txt` and names
  `tests/test_specs_are_frozen.py` as its enforcer. Neither the manifest, the archived spec
  files nor the test is in this repository, and `tests/test_invariant_enforcer_citations.py`
  lists the test as not carried. Five skill sentences cited the test as rejecting a new file
  under `specs/`, which no test here does; #48 corrected them, and without a note the register
  still says the opposite.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-307** — (⚠️ **Dated note, 2026-11-18 (#48): the frozen archive and its manifest are not
  in this repository; no requirement changes.** Since the one-repository migration of
  2026-11-14, `specs/` holds live records only, listed in the table in `specs/README.md`, and
  the frozen archive is the repository and commit that file names. `specs/FROZEN-MANIFEST.txt`
  and the archived spec files are absent here. The enforcer named above,
  `tests/test_specs_are_frozen.py`, is not carried into this repository.)

- **PROPOSED AMENDMENT to INV-350 — applied 2026-11-18 by the maintainer.**
    - ⛔ **Promotion writes exactly those paths and nothing else, and it stops at the working tree: no commit, no branch, no push.** — in `tools/bootcamp_build/promote.py`

  INV-350 governs the files `propagate.sh` publishes and its rewrite pass, and names
  `tests/test_propagate_publishes_the_pages_site.py` as its enforcer. The script, its rewrite
  pass and the test are not in this repository; `tests/test_invariant_enforcer_citations.py`
  lists the test as not carried. Without a note, the register describes a publishing step that
  no longer runs.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-350** — (⚠️ **Dated note, 2026-11-18 (#48): `propagate.sh` and its rewrite pass are not
  in this repository; no requirement changes.** Since the one-repository migration of
  2026-11-14, promotion is `python3 -m tools.bootcamp_build promote`. The enforcer named above,
  `tests/test_propagate_publishes_the_pages_site.py`, is not carried into this repository.)

- **PROPOSED AMENDMENT to INV-351 — applied 2026-11-18 by the maintainer.**
    - ⛔ **Promotion writes exactly those paths and nothing else, and it stops at the working tree: no commit, no branch, no push.** — in `tools/bootcamp_build/promote.py`

  INV-351 requires this repository's marketplace to carry its own name and `propagate.sh` to
  rewrite it, and names `tests/test_propagate_publishes_the_published_marketplace_name.py` as
  its enforcer. This repository has no marketplace catalog of its own, and the script and the
  test are not here; `tests/test_invariant_enforcer_citations.py` lists the test as not
  carried. Without a note, the register describes a rename and a rewrite that no longer exist.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-351** — (⚠️ **Dated note, 2026-11-18 (#48): `propagate.sh` is not in this repository,
  and neither is a marketplace catalog of this repository's own; no requirement changes.**
  Since the one-repository migration of 2026-11-14, promotion is
  `python3 -m tools.bootcamp_build promote`. The enforcer named above,
  `tests/test_propagate_publishes_the_published_marketplace_name.py`, is not carried into this
  repository.)

- **PROPOSED AMENDMENT to INV-360 — applied 2026-11-18 by the maintainer.**
    - ⛔ **Bootcampers install from the public repository, [Senzing/bootcamp].** — in `README.md`

  INV-360 requires this repository's install surfaces to name the development repository and
  relies on `propagate.sh`'s slug rewrite. Nobody installs from this repository, the script is
  not here, and its enforcer, `tests/test_dev_install_surfaces_name_the_dev_repo.py`, is
  present but retired by its own dated note of 2026-11-14. Without a note, the register states
  a requirement its own enforcer has recorded as no longer applying.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-360** — (⚠️ **Dated note, 2026-11-18 (#48): INV-360 no longer applies; this note is
  the review it asks for.** This repository has no install surface that bootcampers install
  from, and `propagate.sh` and its slug rewrite are not in it. Since the one-repository
  migration of 2026-11-14, every install page is generated for the public repository,
  `Senzing/bootcamp`, and `README.md` names that repository. The enforcer named above,
  `tests/test_dev_install_surfaces_name_the_dev_repo.py`, is present and records its own
  retirement in its dated note of 2026-11-14.)

- **PROPOSED AMENDMENT to INV-380 — applied 2026-11-18 by the maintainer.**
    - ⛔ **Every deliverable INV-050's tree annotates as always produced MUST be named on at least one user-facing surface, and a deliverable it annotates as produced only on the Bootcamper's yes MUST be named there as an offer rather than as something they finish with.** — in `tests/test_always_produced_deliverables_are_named.py`

  INV-380 says its enforcer derives the surfaces "from `propagate.sh`'s published roots". The
  script is not in this repository. The enforcer,
  `tests/test_always_produced_deliverables_are_named.py`, is present and was adapted on the
  migration to read the build's published roots instead. Without a note, the register names
  a source of surfaces the guard no longer reads.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-380** — (⚠️ **Dated note, 2026-11-18 (#48): `propagate.sh`'s published roots are not in
  this repository; no requirement changes.** Since the one-repository migration of 2026-11-14,
  the published roots are the build's `public/` and `site/`. The enforcer named above,
  `tests/test_always_produced_deliverables_are_named.py`, is present and was adapted to read
  them.)

- **Commit:** uncommitted

## inv-050-says-config-license-json-is-written-in-module-4-module-2-writes-it-first

- **Implemented:** 2026-11-18 (issue #41)
- **Files changed:** `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-18 against the change
  itself: it adds this entry and nothing else. The entry says which steps of the bootcamp
  write `config/license.json` and quotes the bootcamp's own text. Where its note names the
  `get_license` response, it names what Step 5a already saves; it states nothing about what
  that call returns or how the SDK behaves. No MCP tool was called.
- **Summary:** INV-050's layout tree annotates `config/license.json` "(written in Module 4)",
  and its 2026-07-28 correction says "Module 2 only reads the detected limit". Module 2 Step 5a
  saves the `get_license` response to that file, and Module 4 Step 8a sub-step 7 saves it again
  (`production-readiness-audit-2026-11-17`, finding 9). The shipped behavior is right and the
  invariant's text is stale, so this entry queues the `PROPOSED AMENDMENT to INV-050` block
  below for `/review-invariants`. Nothing else changes.
  - **The block** quotes Step 5a's sentence, "Save the returned JSON to `config/license.json`,
    because later steps read it.", verbatim from `source/skills/module-02-sdk-setup/SKILL.md`
    as it stands after #35 and #40. It carries the issue's dated note with `<date>` set to
    2026-11-18, and the issue's replacement for the `license.json` line of INV-050's tree,
    byte for byte.
  - **Checked.** `python3 .claude/skills/review-invariants/pending_invariants.py check`
    resolves the quote: 42 rule quotes checked, 0 mismatched, 0 unresolved, 0 unparsed (41
    checked before this entry). `list` shows the block as pending, with
    `AMENDS INV-050 — already registered`; the pending count goes from 31 to 32.
  - **No test is added**, as the issue's scope says: the queue's existing checks cover the
    block, and `tests/test_deferral_quotes_match_their_source.py` fails if Step 5a's sentence
    stops shipping verbatim.
  - **Not changed.** `specs/INVARIANTS.md` (INV-365), and no file under `source/`, so no
    assistant's package changes. No run on a real assistant was made, so nothing is added to
    any `hosts/<assistant>/checks.json`. Verified on Linux only, with Python 3.12.3. The change
    is Markdown text in the maintainer's ledger and names no operating system's or programming
    language's mechanism.
- **Invariants.** The register is not edited here (INV-365). This entry establishes no new
  invariant: the rule it concerns is INV-050, already registered, and the block below proposes
  a dated note on it and a corrected comment on one line of its tree. The note cites INV-244
  and INV-295, which Step 5a already applies, and changes neither.

- **PROPOSED AMENDMENT to INV-050 — applied 2026-11-18 by the maintainer.**
    - ⛔ **Save the returned JSON to `config/license.json`, because later steps read it.** — in `source/skills/module-02-sdk-setup/SKILL.md`

  INV-050's tree annotates `config/license.json` "(written in Module 4)", and its 2026-07-28
  correction says license detection moved to Module 4 and "Module 2 only reads the detected
  limit". Module 2 Step 5a now measures the license with no prompt, saves the response to the
  file as a provisional reading, and writes nothing when it cannot measure; Module 4 Step 8a
  sub-step 7 measures again, with the engine configuration in force, and saves the file again.
  Without the note below, the register tells the next editor that Module 2 writes no license
  file, and an edit made to agree with it would remove Step 5a's save, which the step's own
  field-name fallback reads (INV-115). The file and its purpose are unchanged. No test pins
  which module writes the file: `tests/test_invariant_layout_tree.py` (INV-202) checks only
  that the tree's entry is referenced under `source/`, so this block names no enforcer.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-050** — (⚠️ **Dated note, 2026-11-18 (#41): `config/license.json` is first written in Module 2; the
  file and its purpose are unchanged.** SDK setup (Module 2) Step 5a saves the `get_license`
  response to `config/license.json` as a provisional reading (INV-295), and writes nothing
  when it cannot measure (INV-244). Data collection (Module 4) Step 8a sub-step 7 saves it
  again when that step measures, with the engine configuration in force. The 2026-07-28
  correction's "Module 2 only reads the detected limit" no longer holds, and the tree's
  annotation "(written in Module 4)" on the `license.json` line is read as "written in
  Module 2, rewritten in Module 4"; the tree line itself is left as it is. The rules above
  still bind.)

  **Amended at review, 2026-11-18:** the maintainer chose the note alone, so the register stays
  append-only. The draft also asked for the tree line to be rewritten in place; that part was
  struck, and the note above says how to read the annotation instead.

- **Commit:** uncommitted

## module-2-gives-two-install-routes-on-windows-with-python-and-no-step-chooses

- **Implemented:** 2026-11-18 (issue #40)
- **Files changed:** `source/skills/module-02-sdk-setup/SKILL.md`,
  `tests/test_windows_python_route_is_chosen.py` (new),
  `tests/test_rule5_takes_the_distro_criterion_from_the_server.py`, `specs/IMPLEMENTED.md`
  (this entry)
- **MCP re-check:** server 1.46.1, docs index built 2026-11-14 17:44 UTC, 2026-11-18 — n/a (no
  Senzing fact) for the text this change adds, re-confirmed against the diff: it states what
  makes a container or WSL2 present on the Bootcamper's machine (`docker version`,
  `podman version`, `wsl --list --verbose`), the pinned question, and where the route is
  recorded. None of that is a Senzing fact. The two platform tokens the question resolves to,
  `platform='docker'` and `platform='linux_apt'`, are the ones rule 1 already named, and are not
  changed. Rule 1's existing server quotation, which this change keeps and does not re-stamp,
  was re-asked as the lead's plan asked, and still reproduces. Tools: `get_capabilities`,
  `sdk_guide`, `search_docs`, read-only, at the default result count:
  - `get_capabilities()` gives `"server_version":"1.46.1"`. The index build is not in that
    reply; `search_docs` gives it: `"index_built":"2026-11-14 17:44 UTC"`,
    `"documents_indexed":13404`.
  - `sdk_guide(topic='install', platform='windows', language='python')` returns as its only
    `compatibility_notes` entry: "The Senzing Python SDK is ONLY supported on Linux. … (2) Pick
    a different environment — use Docker or WSL2 to run Python inside a Linux container." Its
    `next_steps` names `sdk_guide(topic='install', platform='docker', language='python')`. Rule
    1's quotation, *"use Docker or WSL2 to run Python inside a Linux container"* (server
    1.33.0, 2026-08-21), still matches word for word, so its stamp is left as it is.
  - `search_docs(query='Python SDK Windows WSL2 Linux container')` returns the v4 Windows
    Quickstart as hit 1, and its "Start developing" section as hit 5: "The Python SDK is
    supported on Linux only. To use it, follow the v4 Docker Quickstart" (link markup left out
    here). Nothing in the change rests on this reply; it was asked to see whether the server
    now names one of the two routes as preferred, and the `sdk_guide` reply above, the route
    rule 1 cites, names both.
- **Summary:** On Windows with Python, Module 2 named two Linux environments, a container and
  WSL2, and no step chose between them; the "Agent Behavior" bullet at the end of the file
  said "Do NOT offer alternatives", which read literally forbade the WSL2 route
  (`production-readiness-audit-2026-11-17`, finding 6). Step 2 now resolves one route.
  - **Rule 1 states the procedure, in order.** A `route` already recorded under step 2 in
    `config/bootcamp_progress.json` (`container` or `wsl2`) is taken, with no probe and no
    question (INV-006). Otherwise the guide checks what is present: a container when
    `docker version` or `podman version` answers, the probe Step 7 makes before its PostgreSQL
    question; WSL2 when `wsl --list --verbose` lists a distribution whose VERSION is 2, a WSL 1
    distribution not counting. Exactly one present: the guide takes it and says so in one line
    with the reason, in the "say so if that's wrong" form Step 2 uses for the detected
    platform, and asks nothing. Both or neither: it says what it found and asks the route
    question once. A guide already inside WSL2 detects Linux and reaches rule 5; macOS keeps
    the container route with no probe and no question.
  - **The route question** is pinned verbatim after the routing rules, as the issue gave it:
    "Which Linux environment would you like to run the Senzing SDK in? Reply with a number:",
    options "1. A container" and "2. WSL2", a neutral lead and a numbered list (INV-051,
    INV-056), ending the turn (INV-251). Its `**Handling each answer (INV-284).**` block
    resolves 1 to `platform='docker'` and 2 to `platform='linux_apt'`, records the route, then
    checkpoints step 2 and continues to Step 3. When neither was present, the answer still
    decides the route and Step 3 proceeds as it does today.
  - **The checkpoint** now records rule 1's `route` under step 2, the way Step 1b records its
    outcome under step 1. A resumed session, and the `sdk_repair` detour that re-runs Step 2,
    read it there and neither probe nor ask.
  - **The tail bullet** now reads: install the SDK on the route Step 2's routing rules
    resolve, natively, in a container, or in WSL2 where rule 1 chooses it; offer no route
    those rules do not resolve; the one choice they leave to the Bootcamper is rule 1's route
    question, on Windows with Python.
  - **Kept.** The routing rules keep their ordinals 1 to 5, which
    `bootcamp-preparation/SKILL.md` indexes by number, and both anchors
    `tests/test_language_gate_names_the_cost.py` cuts on. The new presence probes are written
    as prose, as `docker version` is at Step 7, so no new guide-run block is added. The
    language gate in `bootcamp-preparation/SKILL.md` is not edited, and that file's
    `TheProbeIsNotClaimed` boundary, which is about the language gate, still holds.
  - **Tests.** `tests/test_windows_python_route_is_chosen.py`, 8 tests. Five checks, each a
    function returning problems: rule 1 states the procedure's steps in order, and that the
    exactly-one branch asks nothing; the question is pinned verbatim once, in Step 2, with
    exactly its two options and a handling entry for each that resolves the platform and
    records the route, and its handling checkpoints step 2 and continues to Step 3; the
    checkpoint records the route; the "Agent Behavior" section does not say "do not offer
    alternatives" and carries a bullet deferring to the routing rules; and no routing rule
    carries a 👉, rules 1 to 5 stand in order, no rule other than rule 1 leads to the route
    question, and Step 2 holds exactly two 👉 questions. Seven negative controls run on
    in-memory mutants of the shipped file on every pass: rule 1 without its procedure, the
    exactly-one branch asking, a lost handling entry, a reworded question, an unrecorded
    route (in the handling entry and in the checkpoint), the tail bullet as it shipped before
    this change, and a question on rule 4. Prose is matched with whitespace collapsed
    (INV-346).
  - **`tests/test_rule5_takes_the_distro_criterion_from_the_server.py`**:
    `test_step_two_still_asks_exactly_one_question` asserted Step 2 carries exactly one 👉,
    which this issue's own scope changes. It now asserts exactly two, that the second is the
    route question, and that rule 5 carries none, so its rule-5 purpose still holds. A dated
    note in its docstring says why.
  - **Every assistant.** The changed text sits outside every host marker and names no
    assistant; `python3 -m tools.bootcamp_build check` passes.
  - **Not observed.** No run on a real assistant was made, so nothing is added to any
    `hosts/<assistant>/checks.json`. The tests read Markdown: they cannot show that a live
    guide runs the probes or reads `wsl --list --verbose` correctly. Verified on Linux only,
    with Python 3.12.3. The change is Markdown text and standard-library tests (INV-001); it
    binds Python because the server's Linux-only statement is about the Python SDK, and states
    no programming language's own mechanism (INV-002).
  - **Not changed (out of scope, per the issue).** Who installs a missing Docker Desktop or
    WSL2, and how a guide on native Windows runs commands inside WSL2.
- **Invariants.** The register is not edited here (INV-365). The lines this change adds or
  edits under `source/` and `tests/` carry no ⛔ and no bold MUST, NEVER or ALWAYS, and
  `conformance.py since --since-last-audit` reports none from this change. The behavior it
  ships applies invariants already in force to one step: a recorded answer is not asked
  again (INV-006), a detection is preferred to a question (INV-012), the question is pinned
  with a neutral lead and a numbered list (INV-009, INV-051, INV-056), it is the turn's one 👉
  question (INV-251), and each option has a handling entry (INV-284). Which route Module 2
  takes on Windows with Python is a product decision recorded in the issue, guarded by the
  test above, not a standing rule across the bootcamp. Establishes no new invariant.
- **Commit:** uncommitted

## the-senzing-mcp-server-returns-the-bootcamps-own-repositories-as-senzing-examples

- **Implemented:** 2026-11-18 (issue #37)
- **Files changed:** `source/skills/bootcamp-onboarding/ground-rules.md`,
  `source/skills/module-06-data-processing/phaseC-multi-source.md`,
  `tests/test_prescribed_search_queries.py`,
  `tests/test_bootcamp_repository_results_are_not_senzing_sources.py` (new),
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** server 1.46.1, docs index built 2026-11-14 17:44 UTC, 2026-11-18 — still
  reproduces, as the issue recorded on 2026-11-17, with one detail different (the first item of
  "Differs from the issue" below). Tools: `get_capabilities`, `find_examples`,
  `generate_scaffold`, `search_docs`, read-only, each at its default result count.
  `submit_feedback` and `download_resource` were not called. Every call was made before any
  file was changed.
  - `get_capabilities()` gives `"server_version":"1.46.1"`. The index build is in the
    `search_docs` reply: `"index_built":"2026-11-14 17:44 UTC"`, `"documents_indexed":13404`.
  - `find_examples(query='multi-source')` returns two examples, `"repo":"senzing/senzing-bootcamp-claude-plugin"`
    and `"repo":"senzing/senzing-bootcamp-kiro-power"`, each `"file_path":"CHANGELOG.md"` and
    each `"provenance":"official"`. With `language='java'` it returns `"examples":[]` and
    `"hint":"No examples found for \"multi-source\". …"`.
  - `find_examples(query='orchestrator load multiple data sources')` returns one example per
    repository, led by `senzing/code-snippets-v4` `java/snippets/configuration/RegisterDataSources.java`,
    with `"remainder":"Returned 34 of 46 examples. …"`. Among them:
    `senzing/senzing-bootcamp-claude-plugin` `CHANGELOG.md`,
    `senzing/senzing-bootcamp-chatgpt-plugin` `plugins/senzing-bootcamp/scripts/generate_recap_video.py`,
    `senzing/senzing-bootcamp-kiro-power` `senzing-bootcamp/skills/bootcamp-enforcement-setup/scripts/install_hooks.py`,
    and `senzing/recipes` `recipes/clair-data-ingestion-starter.md`, whose snippet reads "PPP
    relief loans and Department of Labor violations, with a third folded in later". With
    `language='python'` the bootcamp scripts come back again and the recipe does not; with
    `language='java'` neither does.
  - `generate_scaffold(language='python', workflow='orchestration')` is rejected: "Unknown
    workflow 'orchestration'. Available workflows: initialize, configure, add_records, delete,
    query, redo, stewardship, information, error_handling, full_pipeline. …".
  - `generate_scaffold(language='python', workflow='full_pipeline')` and the same call with
    `language='java'` list `python/loading/add_truthset_loop.py` and
    `java/snippets/loading/LoadTruthSetWithInfoViaLoop.java`. Each file was fetched from its
    hosted `url` and its SHA-256 equals the reply's `hash` (`2d50ac81…` and `c8a00643…`). The
    Python loader reads three files from `INPUT_FILES` in one loop and has
    `except (SzUnrecoverableError, SzError) as err: raise err`; the Java loader has the same
    three files and `throw e; // rethrow since exception is critical`.
  - `search_docs(query='NEED_REEVALUATION how entity final state')` ranks first a hit with
    `"title":"senzing/senzing-bootcamp-chatgpt-plugin: plugins/senzing-bootcamp/scripts/bootcamp_state.py"`
    and `"source_url":"https://github.com/senzing/senzing-bootcamp-chatgpt-plugin/blob/main/…"`.
  Two statements this change ships are absence claims, so (INV-213):
  owner-checked: `search_docs` is the route that returns the hit, and the hit object is all
  it says about one — it returned `title`, `section`, `excerpt`, `source_url`, `category`,
  `version` and `relevance_score`, and no `repo`.
  owner-checked: `find_examples` is the route for indexed example code and `generate_scaffold`
  the route for SDK templates — the first returned no code that loads several sources with
  per-source error isolation, and the second has no orchestration workflow and its nearest
  code rethrows a critical error and ends the run.
- **Summary:** The server's example and documentation corpus indexes the bootcamp's own
  repositories, and no shipped text said such a hit is not Senzing evidence
  (`dry-run-2026-11-17`, finding 5).
  - **The rule.** `ground-rules.md`, in "MCP-first invariant (absolute precedence)", gains one
    bullet after "Tool routing": "A result from a bootcamp repository is not a Senzing source
    (INV-080)." It says an MCP result that names its repository is disregarded when the
    repository's name contains `bootcamp`, compared without regard to case; where the name is
    read (the `repo` field of a `find_examples` hit; the `title` and `source_url` of a
    `search_docs` hit, which has no `repo` field); that a `search_docs` hit whose `source_url`
    is not a repository's address is not touched; that it is a property of the name, so a
    repository added or renamed later is covered; that the rest of the hits are used as before
    when some are disregarded; and that when every hit is, the call counts as having returned
    no Senzing example, the step continues on its existing fallback and nothing is said to the
    bootcamper. It names `find_examples` and `search_docs` as the observed cases, dated server
    1.46.1, docs indexed 2026-11-14 17:44 UTC, 2026-11-18. It is stated there once and pointed
    at from the marker below; no other file restates it (INV-300).
  - **A marker for the rule.** "which has no `repo` field" is a dated statement of what a reply
    lacks, and `tests/test_coverage_reports.py` failed on it until a marker sat beside it. The
    marker, under the rule, names `search_docs(query='NEED_REEVALUATION how entity final state')`
    and is stamped server 1.46.1, 2026-11-18.
  - **The orchestrator marker.** In `phaseC-multi-source.md`, Step 17, the claim is unchanged
    and still holds. The rationale is restated from the calls above: 'multi-source' surfaces
    changelogs of bootcamp repositories, which are not Senzing sources, with a pointer to the
    ground rules' MCP-first section, and no Senzing example code; with `language='java'` it
    returns no example; the orchestrator query surfaces kinds of hits, among them scripts from
    bootcamp repositories, and the `senzing/recipes` recipe as the nearest. The owner clause
    says `find_examples` "returned no such code" where it said "returned none". The stamp is
    server 1.46.1, 2026-11-18. It names no repository whose name holds an assistant's name.
    `coverage_reports.py negatives` parses it and reports no census-shaped or enumerated
    rationale, and `tests/test_mcp_negative_rationale_shape.py` passes.
  - **The evidence slots.** The `("find_examples", "multi-source", None)` and
    `("find_examples", "orchestrator load multiple data sources", None)` records in
    `tests/test_prescribed_search_queries.py` are re-measured with the marker and carry its
    stamp: server 1.46.1, docs index 2026-11-14 17:44 UTC, measured 2026-11-18. They name the
    bootcamp repositories, which `source/` does not.
  - **Every assistant.** The rule and both markers sit outside every host marker and name no
    assistant. `python3 -m tools.bootcamp_build check` passes, and
    `tools/bootcamp_build/neutrality.json` is unchanged.
  - **Tests.** `tests/test_bootcamp_repository_results_are_not_senzing_sources.py`, 9 tests.
    One function, `problems()`, reads every text file under `source/` and reports: the rule's
    label in no file, in a file other than `ground-rules.md`, twice, or outside the MCP-first
    section; each of 14 clauses the rule's bullet must state (the property, the case rule,
    disregarding, any result that names its repository, the `find_examples` field, the
    `search_docs` fields, the missing `repo` field, property not list, added or renamed later,
    the rest used as before, no Senzing example, the existing fallback, nothing said to the
    bootcamper, the dated observation); any of the three repository names, in any letter case,
    in any shipped file; and an orchestrator marker that is missing, does not point at the
    MCP-first section, or carries a stamp other than the two evidence slots'. Negative
    controls run on in-memory copies, one per check, with each clause removed in turn. It reads
    prose collapsed and the marker as one line, with its INV-346 verdict, and imports nothing
    from `source/` (INV-108).
  - **Differs from the issue.**
    - The issue says one of the two `multi-source` hits carries provenance "official". On
      2026-11-18 both do. The rule does not depend on provenance, so nothing else changes.
    - A second marker is added, under the rule, because the rule states what a `search_docs`
      hit lacks; the issue names one marker.
    - The rule cites INV-080 at its line, and a DEFERRED INVARIANT block below drafts the rule
      itself, since INV-080 does not say a bootcamp repository's hit is not a source.
    - The rule says a `search_docs` hit whose `source_url` is not a repository's address is not
      touched. The issue does not say this; without it a Senzing documentation page with
      "bootcamp" in its title could be read as covered.
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. Nothing here shows that a live guide disregards such a
    hit. The test reads Markdown and calls no server. Verified on Linux only, with Python
    3.12.3. The change is Markdown text and a standard-library test with no branch on the
    platform (INV-001), and it names no programming language's own mechanism (INV-002).
  - **Not changed.** The `visualization-api-reference.md` marker and the
    `("search_docs", "NEED_REEVALUATION how entity final state", None)` slot, whose rationale
    names the top hits of the same query and no longer reproduces now that a bootcamp script
    ranks first: that is #38's scope. The `dry-run-2026-11-17` entry, including its upstream
    draft.
- **Upstream, drafted and not sent.** Upstream: not yet sent — needs maintainer approval.
  - The "Indexed bootcamp repositories (finding 5)" draft in `dry-run-2026-11-17` still
    reproduces on 2026-11-18 and is not sent by this run. One detail in it is now out of date:
    it says one of the two `multi-source` results has provenance 'official', and on
    2026-11-18 both do. The corrected text, **not sent — needs maintainer approval**:
    "The example and docs corpus includes Senzing bootcamp plugin repositories (server 1.46.1,
    docs index 2026-11-14). `find_examples(query='multi-source')` returns only two results,
    both CHANGELOG.md files from those repositories, both with provenance 'official'.
    `find_examples(query='orchestrator load multiple data sources')` returns bootcamp helper
    scripts among its results, and `search_docs(query='NEED_REEVALUATION how entity final
    state')` ranks a bootcamp helper script first. These are teaching-plugin housekeeping
    files, not Senzing SDK examples, and a client that treats this server as its source of
    Senzing facts can be handed its own text. Suggest excluding these repositories, or at
    least their changelogs and non-SDK scripts."
- **Follow-up, drafted and not filed.** None. The adjacent stale rationale above is #38's.
- **Invariants.** The register is not edited here (INV-365). The rule this change ships is a
  hard rule with a ⛔; it cites INV-080 at its line, and the block below drafts it, because
  INV-080 makes the MCP tools the source of Senzing facts and does not say which of their
  results is not one. INV-209, INV-213, INV-219, INV-300 and INV-346 are applied and not
  changed. Beyond the one block the change establishes no new invariant.

- **DEFERRED INVARIANT (resolved INV-434, registered by the maintainer 2026-11-18).** An MCP result from a bootcamp repository is not a Senzing source. The rule already shipping, quoted:
    - ⛔ **A result from a bootcamp repository is not a Senzing source (INV-080).** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  Enforced by `tests/test_bootcamp_repository_results_are_not_senzing_sources.py`
  (`TheShippedTextIsClean`, `EachCheckReportsItsCase`).

  **Why it is not an existing invariant:** INV-080 says every Senzing fact comes from the
  Senzing MCP tools and never from training data. It treats whatever those tools return as
  the source, and says nothing about a result that is the bootcamp's own text served back by
  the server. INV-300 governs where the rule is stated, not what it says. INV-213 governs how
  an absence claim names its owner, not which hits count.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — An MCP result that names its repository MUST NOT be used as a Senzing source when that repository's name contains `bootcamp`, compared without regard to case. The guide reads the repository from the `repo` field of a `find_examples` hit, and from the `title` and `source_url` of a `search_docs` hit, which has no `repo` field; a `search_docs` hit whose `source_url` is not a repository's address is not covered. The rule is a property of the name and MUST NOT be stated as a list of repositories or of tools, so a bootcamp repository added or renamed later is covered with no edit. When some hits are disregarded the rest are used as before. When every hit is, the call counts as having returned no Senzing example, the step continues on its existing fallback, and the guide MUST NOT tell the bootcamper about the disregarded hits. The rule is stated once, in `skills/bootcamp-onboarding/ground-rules.md` → "MCP-first invariant (absolute precedence)", and no shipped file names a bootcamp repository whose name holds an assistant's name. Observed on MCP server 1.46.1 (docs index 2026-11-14 17:44 UTC), 2026-11-17 and 2026-11-18: `find_examples(query='multi-source')` returned only two bootcamp repositories' changelogs, and `search_docs(query='NEED_REEVALUATION how entity final state')` ranked a bootcamp script first (`dry-run-2026-11-17`, finding 5). Enforced by `tests/test_bootcamp_repository_results_are_not_senzing_sources.py`, which reads Markdown and calls no server; it **cannot** establish that a live guide disregards such a hit, or which repositories the server indexes. (Source: `the-senzing-mcp-server-returns-the-bootcamps-own-repositories-as-senzing-examples`, GitHub issue #37, 2026-11-18.)

- **Commit:** uncommitted

## the-flags-reference-reply-changed-shape-and-now-points-at-a-topic-the-bootcamp-never-names

- **Implemented:** 2026-11-18 (issue #36)
- **Files changed:** `source/skills/bootcamp-onboarding/ground-rules.md`,
  `source/skills/module-06-data-processing/phaseD-validation.md`,
  `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`,
  `source/skills/module-07-query-visualize-discover/phase2-discover.md`,
  `source/skills/module-07-query-visualize-discover/phase2b-discover.md`,
  `tests/test_flags_lookup_reads_the_reply_that_holds_the_field.py` (new),
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** server 1.46.1, docs index built 2026-11-14 17:44 UTC, 2026-11-18 — server
  now contradicts the plugin, as the issue recorded on 2026-11-17, and in one respect
  differently from what the issue expected (the third item of "Differs from the issue" below).
  Tools: `get_capabilities`, `get_sdk_reference`, `search_docs`, read-only; `search_docs` at the
  default result count. `submit_feedback` and `download_resource` were not called. Every call
  was made before any file was changed, except the two marked "after" below, which were made
  to write a citation as the exact call and changed no decision.
  - `get_capabilities()` gives `"server_version":"1.46.1"`. The index build is not in that
    reply. It is in the `search_docs` reply: `"index_built":"2026-11-14 17:44 UTC"`,
    `"documents_indexed":13404`.
  - **The compact list.** `get_sdk_reference(topic='flags', filter='export_json_entity_report')`
    returns `"method":"export_json_entity_report"`, `"default_flags":"SZ_EXPORT_DEFAULT_FLAGS"`,
    `"detail":"Full definitions and response paths: get_sdk_reference(topic='flag_details',
    filter='export_json_entity_report'), or filter by one flag name."`, and a `data` array of
    strings: group headers such as `# export`, and one line per flag. Among them:
    `SZ_EXPORT_INCLUDE_MULTI_RECORD_ENTITIES (default) — Include only resolved entities that
    contain…`, the same cut-short text for `SZ_EXPORT_INCLUDE_SINGLE_RECORD_ENTITIES`,
    `# fallback:java-sdk-SzFlag-enum` followed by `SZ_EXPORT_ALL_FLAGS — All export flags
    combined — includes all…`, and `SZ_INCLUDE_MATCH_KEY_DETAILS =
    SZ_ENTITY_INCLUDE_ALL_RELATIONS`. `SZ_ENTITY_INCLUDE_RECORD_SUMMARY` appears only inside
    the `SZ_ENTITY_DEFAULT_FLAGS = …` line. The same call with `language='python'` returns the
    same `data` array, and `method_signatures` holding the Python signatures only. The
    top-level `caution` and `method_signatures` are in both replies.
  - **The same shape for other single methods.** `filter='why_records'`,
    `filter='get_entity_by_record_id'`, `filter='how_entity_by_entity_id'`,
    and, with `language='python'`, `filter='find_network_by_entity_id'`,
    `filter='find_path_by_entity_id'`, `filter='how_entity'` and `filter='search_by_attributes'`
    each return the compact list with a `detail` field. The `get_entity_by_record_id` reply
    holds both `SZ_INCLUDE_MATCH_KEY_DETAILS = SZ_ENTITY_INCLUDE_ALL_RELATIONS` and
    `SZ_ENTITY_INCLUDE_RECORD_JSON_DATA = SZ_RECORD_DEFAULT_FLAGS`. The `why_records` reply
    holds `SZ_WHY_RECORDS_DEFAULT_FLAGS = SZ_INCLUDE_FEATURE_SCORES`. The
    `find_network_by_entity_id` reply's `caution` is, word for word, the text
    `phase1-query-visualize.md` quotes.
  - **The row form from `flag_details`.**
    `get_sdk_reference(topic='flag_details', filter='export_json_entity_report')`, asked with
    `language='python'` and without (after), returns each flag as an object, for example
    `"name":"SZ_EXPORT_INCLUDE_MULTI_RECORD_ENTITIES","description":"Include only resolved
    entities that contain more than one record. …","applies_to":["export_json_entity_report",
    "export_csv_entity_report"],"source_file":"docs-flags-4-flags_export.md"`, and
    `SZ_EXPORT_ALL_FLAGS` with `"source_file":"fallback:java-sdk-SzFlag-enum"`. It holds no row
    for `SZ_ENTITY_INCLUDE_RECORD_SUMMARY`; that name is in `SZ_ENTITY_DEFAULT_FLAGS`'s
    `composite_members`.
  - **The row form from a flag name.** `filter='SZ_EXPORT_ALL_FLAGS'` returns that row with the
    same `source_file`. `filter='SZ_INCLUDE_MATCH_KEY_DETAILS'` returns a row with `name`,
    `description`, `applies_to`, `source_file` and `response_paths`, whose description opens
    "The SZ_INCLUDE_MATCH_KEY_DETAILS flag is dependent on using one of the following flags:
    SZ_ENTITY_INCLUDE_ALL_RELATIONS , SZ_ENTITY_INCLUDE_POSSIBLY_SAME_RELATIONS , …".
    `filter='SZ_ENTITY_INCLUDE_RECORD_JSON_DATA'` returns a row whose description is "Member of
    SZ_RECORD_DEFAULT_FLAGS." `filter='SZ_WHY_RECORDS_DEFAULT_FLAGS'` returns "The default
    recommended flags for why_records. Equivalent to: SZ_INCLUDE_FEATURE_SCORES." with
    `"composite_members":["SZ_INCLUDE_FEATURE_SCORES"]`. `filter='SZ_INCLUDE_FEATURE_SCORES'`
    returns `applies_to` naming `search_by_attributes`, `how_entity_by_entity_id`,
    `why_entities`, `why_records`, `why_record_in_entity` and `why_search`.
    `filter='SZ_ENTITY_INCLUDE_RECORD_SUMMARY'` (after) returns "Include the record summary of
    the entity." `filter='SZ_FIND_PATH_INCLUDE_MATCHING_INFO'` and
    `filter='SZ_FIND_NETWORK_INCLUDE_MATCHING_INFO'` return `applies_to` of the two
    `find_path_*` and the two `find_network_*` methods, and each default composite's
    `composite_members` holds its own matching-info flag.
  - **Three filters return the row form directly.** `filter='find_network'` and
    `filter='find_path'`, and `filter='get_entity'` with `language='python'`, return objects
    with `applies_to`, and no `method`, `default_flags` or `detail` key. The issue expected the
    compact list for the first two. What decides the shape was not established: the three
    names each cover a by-entity-ID and a by-record-ID method, and that is an observation about
    three filters, not a rule the server states.
  - **The binding's own flag reference.**
    `search_docs(query='senzing.szengineflags SzEngineFlags SZ_EXPORT_DEFAULT_FLAGS')` returns
    as hit 1 the Python `szengineflags` section, whose excerpt runs from
    `SZ_ENTITY_INCLUDE_REPRESENTATIVE_FEATURES` directly to `SZ_EXPORT_DEFAULT_FLAGS`. The
    owner clause of the corrected marker rests on this call. The second marker in that
    paragraph, stamped 1.37.16, is #38's and is not re-dated here.

  Three statements above are absence claims, so (INV-213):
  owner-checked: `get_sdk_reference(topic='flag_details', filter='export_json_entity_report')`
  is the route the compact list's own `detail` field names for the fields the list lacks — it
  returned every flag of the method as an object with `applies_to` and `source_file`, and
  `composite_members` and `response_paths` on the composites.
  owner-checked: `get_sdk_reference(topic='flags', filter='SZ_INCLUDE_MATCH_KEY_DETAILS')` is
  the route that carries that flag's fields — it returned no `depends_on` and no
  `composite_members`, and its description states the dependency. The field does exist on
  other rows: `filter='SZ_ENTITY_INCLUDE_RELATED_ENTITY_NAME'` returns a row with
  `"depends_on"` naming the relations flags.
  owner-checked: `get_sdk_reference(topic='flags', filter='SZ_ENTITY_INCLUDE_RECORD_JSON_DATA')`
  is the route that carries that flag's fields — it returned no `composite_members`, and
  `SZ_RECORD_DEFAULT_FLAGS`, in the same reply, carries
  `"composite_members":["SZ_ENTITY_INCLUDE_RECORD_JSON_DATA"]`.
- **Summary:** A method's flags lookup no longer returns flag entries with fields, and shipped
  steps still read fields from it (`dry-run-2026-11-17`, findings 6 and 7). Each step now makes
  a call whose reply holds what it reads, and shipped text names `flag_details`.
  - **The rule.** `ground-rules.md`, under the "Flags" bullet, gains the passage "Reading a
    flags reply". It describes the two shapes and how to tell them apart, then says: "Choose
    flags from the compact list. Before reading a field or a full description, call the row
    form: by flag name for one flag, or by `topic='flag_details'` for a method." The fallback
    is the next sentence: when the compact list carries no `detail` pointer, or
    `topic='flag_details'` fails, the flag-name row, saying which route produced what is
    presented (INV-125). The passage is in that one file. The four other files point at it
    with `ground-rules.md` → "Reading a flags reply", and none holds a copy.
  - **The sites.** The scope is every method-filter `topic='flags'` call in `source/`. A scan
    that reads across line wraps finds 15, in five files: the 12 the issue counted and three it
    missed (first item of "Differs from the issue").
    - `phaseD-validation.md`: the sentence that said "only its `source_file` … shows the Java
      origin" now says the reply is the compact list, that the Java origin shows only in the
      group header above the flag's line, `# fallback:java-sdk-SzFlag-enum`, and that the
      flag's own row carries the same value as its `source_file`. Its marker is corrected to
      say the same and stamped server 1.46.1, 2026-11-18. "does not narrow that list by
      binding" still holds and is kept.
    - `ground-rules.md`, the entity-as-text "Rank" step: the export's flags are named by the
      compact list, and the step reads the full descriptions from `topic='flag_details'` and
      each entity flag from its own row before choosing. The dated note on `method_signatures`
      in "Parameter shapes" is re-confirmed on 1.46.1.
    - `phase1-query-visualize.md`: the flags paragraph points at the rule; the dependency
      lookup names `get_sdk_reference(topic='flags', filter='SZ_INCLUDE_MATCH_KEY_DETAILS')`
      and its `description`; the `caution` quotation is kept and re-confirmed word for word;
      the `applies_to` of `SZ_INCLUDE_FEATURE_SCORES` is cited to that flag's own row.
    - `phase2-discover.md`: the `get_entity_by_record_id` and `why_records` lookups point at
      the rule; the equivalence of `SZ_WHY_RECORDS_DEFAULT_FLAGS` is cited to that composite's
      own row; the `how_entity_by_entity_id` lookup confirms the two flag names from the
      compact list and the relations dependency from the flag's row.
    - `phase2b-discover.md`: the `find_network` and `find_path` lookups say which shape each
      filter returned; the sentence that reads `applies_to` says it reads the row form; the
      export lookup says its reply is the compact list; and the step that finds the
      relationship flags says they are named inside a composite's line.
  - **The dated note.** Beside the dependency lookup, `phase1-query-visualize.md` says, dated
    server 1.46.1, 2026-11-18, that in the compact list `=` also marks "depends on" and
    "member of", gives the two lines above as returned, and says "a line `A = B` is not proof
    that `A` is a composite".
  - **Three markers.** The corrected one in `phaseD-validation.md`, and two new ones, because
    the rule and the note are dated statements of what a reply lacks: one under the rule and
    one under the note. `coverage_reports.py negatives` parses all three and reports no
    census-shaped or enumerated rationale; `unmarked` reports none.
  - **Every assistant.** The changed passages sit outside every host marker and name no
    assistant. `python3 -m tools.bootcamp_build check` passes, and a build of all five
    packages was read: each holds the rule once, the pointer in four files, and the note.
  - **Differs from the issue.**
    - The issue counts 12 calls. Three more are corrected: the `why_records` call in
      `phase1-query-visualize.md` that read `applies_to`, the `how_entity_by_entity_id` call in
      `phase2-discover.md`, and the dated `find_network_by_entity_id` note in `ground-rules.md`.
      The first two are split across a line break, and the third is not written as a full
      call.
    - The criterion asks for a DEFERRED INVARIANT block for INV-132. INV-132 is in force, so
      the block below is a PROPOSED AMENDMENT, the shape `review-invariants` → "Writing one"
      gives for a change to an invariant in force.
    - The issue says a method filter returns the compact list. Three filters return the row
      form (above). The rule therefore tells the guide to see which shape came back, and does
      not say a method filter always returns the compact list.
    - `flag_details` for the export method has no row for a member entity flag, so the "Rank"
      step names the flag's own row for it as well.
    - Two markers are added beyond the one the issue names.
  - **Tests.** `tests/test_flags_lookup_reads_the_reply_that_holds_the_field.py`, 19 tests. One
    function, `problems()`, reads every Markdown file under `source/` and reports: the rule
    held by no file or by more than one; a rule that does not say to choose from the compact
    list, does not send the reader to the row form by flag name or by `flag_details`, or
    states no fallback with INV-125; a file that makes a method-filter call and does not point
    at the rule; a list item or paragraph that makes such a call, names one of the five fields
    and names no row-form route; a missing or undated `=` note, or one with no dependency
    lookup beside it; and a Module 6 marker whose version, date or origin token differs from
    its paragraph's. The sites are found by scanning (INV-246). The shipped files give none.
    - Negative controls run on every pass, on in-memory copies: a second copy of the rule,
      the rule without `flag_details`, without its INV-125 citation or without its first
      sentence, a site with no pointer, the Module 6 sentence as it shipped until this issue,
      a note without "member of" or without its date, a dependency lookup that names no row,
      and a marker re-dated or naming another origin are each reported; the retired sentence
      with its row named is not.
    - Run once against the five files as they stand on `b077397`: seven problems, among them
      `phaseD-validation.md:487 reads ['source_file'] beside a method-filter topic='flags'
      call and names no row-form route`.
    - It asserts properties and no server wording (INV-219), reads prose through
      `_wrapped_text` (INV-346) and imports nothing from `source/` (INV-108).
    - Two existing guards shaped the wording and are unchanged:
      `tests/test_how_call_requests_the_breakdown_it_promises.py` fails a sentence that names
      `SZ_INCLUDE_MATCH_KEY_DETAILS` and `depends_on` together, so the lookup names the
      description and not the missing field; `tests/test_module07_why_flags.py` wants every
      mention of that flag to carry its relations dependency, so the note says "relations
      flags".
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. Nothing here shows what a live guide does with either
    reply. The test reads Markdown and calls no server: it cannot show which shape a filter
    returns on a later server, or that `flag_details` still exists. A failing
    `topic='flag_details'` call was not produced, so the fallback is stated and not exercised.
    Verified on Linux only, with Python 3.12.3. The change is Markdown text and a
    standard-library test with no branch on the platform (INV-001), and it names no
    programming language's own mechanism (INV-002).
  - **Not changed.** Sites that filter `topic='flags'` by a flag name, and the dated
    statements about `topic='flags'` that name no filter (the INV-179 paragraph in
    `ground-rules.md`, the composite-membership section and the `find_network` coverage note
    in `phase1-query-visualize.md`, the binding-type note in `phase2-discover.md`): their
    replies are the row form, which did not change, and re-dating them is #38. The second
    marker in the `phaseD-validation.md` paragraph (#38). The `/auto-test` probe baseline
    (#50).
  - **Waited for #50.** `tests/test_auto_test_harness.py` checks every literal MCP call in
    `source/` against `.claude/skills/auto-test/baseline/mcp-snapshot.json`. Captured from
    server 1.40.10, that baseline had no `flag_details` in `get_sdk_reference`'s topic set, so
    the two `topic='flag_details'` calls this change ships were reported as BREAKING and the
    full suite was red. #50 refreshed the baseline from 1.46.1 (merged as `f0dd599`), and this
    change was rebased onto it unchanged: the test passes, with neither the baseline nor the
    guard edited here.
- **Upstream, drafted and not sent.** Upstream: not yet sent — needs maintainer approval.
  - The message about the `=` rendering is the "Flags list (finding 7)" draft in
    `dry-run-2026-11-17`. It still reproduces on 2026-11-18 and is not sent by this run.
  - A second message, drafted here, **not sent — needs maintainer approval**:
    "`get_sdk_reference(topic='flags', filter=<method>)` returns two different shapes
    depending on the filter (server 1.46.1). `find_network_by_entity_id`,
    `find_path_by_entity_id` and `get_entity_by_record_id` return the compact list with a
    `detail` field; `find_network`, `find_path` and `get_entity` return full flag objects
    and no `detail` field. The tool description says a method filter returns one line per
    flag. Also, in the compact list for `why_records`, `default_flags` is
    `SZ_WHY_ENTITIES_DEFAULT_FLAGS` and that line carries `(default)`, while
    `SZ_WHY_RECORDS_DEFAULT_FLAGS` does not; and for `get_entity_by_record_id`,
    `default_flags` is `SZ_ENTITY_BRIEF_DEFAULT_FLAGS` while the Python signature in the same
    reply defaults to `SZ_ENTITY_DEFAULT_FLAGS`. A caller cannot tell which default to trust."
- **Follow-up, drafted and not filed.** One issue, **not filed**: "The compact flags list
  marks a default that the binding's signature does not use." For `why_records` and
  `get_entity_by_record_id` the compact list's `default_flags` and `(default)` marks name a
  different composite from the one the Python signature in the same reply defaults to (the
  second upstream draft above). Shipped text tells the guide to corroborate a default with
  `method_signatures` only inside Module 7's composite-membership section; the new "Reading a
  flags reply" passage does not mention `(default)`. Proposed: one sentence there saying the
  binding's default is read from `method_signatures`. Left out of this change because the
  issue's scope is the routing of field reads.
- **Invariants.** The register is not edited here (INV-365). The lines this change adds or
  edits under `source/` carry no ⛔ and no bold MUST or NEVER, and
  `conformance.py since --since-last-audit` reports none from this change. INV-132 says that
  under a method filter "flag entries additionally carry `composite_members`, `depends_on` and
  `response_paths`", which the server no longer returns for most method names, and the block
  below proposes the dated correction. INV-080, INV-125, INV-169, INV-209, INV-213 and INV-219
  are applied and not changed. INV-300 is not engaged: no site says the rule is stated once,
  and the pointers name their file and section. Beyond the one block the change establishes
  no new invariant.

- **DEFERRED INVARIANT (resolved INV-435, registered by the maintainer 2026-11-18).** How the guide reads a flags reply. Split at review from the INV-132 amendment below, whose draft carried these MUSTs inside a dated note; the maintainer made them their own invariant. The rules already shipping, quoted:
    - ⛔ **Choose flags from the compact list. Before reading a field or a full description, call the row form: by flag name for one flag, or by `topic='flag_details'` for a method.** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **When the compact list carries no `detail` pointer, or `topic='flag_details'` fails, fall back to the flag-name row, `get_sdk_reference(topic='flags', filter='<flag name>')`, and say which route produced what you present** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **a line `A = B` is not proof that `A` is a composite** — in `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`

  Enforced by `tests/test_flags_lookup_reads_the_reply_that_holds_the_field.py`.

  **Why it is not an existing invariant:** INV-132 governs reading a tool's parameter shape from
  the server; it says nothing about which of two reply shapes holds a flag's fields, or how the
  guide must tell them apart.

  **INV-435** — Before reading a reply to `get_sdk_reference(topic='flags', …)`, the guide MUST tell which shape it has: the compact list (lines under group headers) or the row form (one entry per flag with its fields). It MUST choose flags from the compact list, and MUST call the row form before reading a flag's field or its full description: by flag name for one flag, or `topic='flag_details'` for a method. Where the compact list carries no `detail` pointer, or `topic='flag_details'` fails, it MUST fall back to the flag-name row and say which route produced what it presents (INV-125). In the compact list `=` also marks "depends on" and "member of", so a line `A = B` MUST NOT be read as proof that `A` is a composite. The rule is stated once, in `skills/bootcamp-onboarding/ground-rules.md` → "Reading a flags reply", and every shipped file that makes a method-filter `topic='flags'` call MUST hold it or point at it. Enforced by `tests/test_flags_lookup_reads_the_reply_that_holds_the_field.py`, which reads Markdown and calls no server; it **cannot** establish that a live guide reads the shape first. (Source: `the-flags-reference-reply-changed-shape-and-now-points-at-a-topic-the-bootcamp-never-names`, GitHub issue #36, 2026-11-18.)

- **PROPOSED AMENDMENT to INV-132 — applied 2026-11-18 by the maintainer.**
    - ⛔ **Choose flags from the compact list. Before reading a field or a full description, call the row form: by flag name for one flag, or by `topic='flag_details'` for a method.** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **When the compact list carries no `detail` pointer, or `topic='flag_details'` fails, fall back to the flag-name row, `get_sdk_reference(topic='flags', filter='<flag name>')`, and say which route produced what you present** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **a line `A = B` is not proof that `A` is a composite** — in `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`

  INV-132, as corrected on 2026-07-30, says a `flags` result already in hand answers the
  parameter shape and that "flag entries additionally carry `composite_members`,
  `depends_on` and `response_paths`, which is what a flag family selects". The first half
  still holds: `method_signatures` comes back with both shapes. The second half is false for
  the compact list, which is what most method filters now return. Left as it is, the
  registered wording tells a guide, and the next editor, that those fields are in a reply
  that does not hold them, which is the failure the 2026-07-30 correction itself names
  (telling the guide that data is where it is not). The shipped text and
  `tests/test_flags_lookup_reads_the_reply_that_holds_the_field.py` already say otherwise, so
  without the note below the register and its shipped rule disagree.
  Enforced by `tests/test_flags_lookup_reads_the_reply_that_holds_the_field.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-132** — (⚠️ **Dated note, 2026-11-18 (#36): the clause on flag entries holds for the row form only; the parameter-shape rule above is unchanged.** On MCP server 1.46.1 (docs index 2026-11-14 17:44 UTC), `get_sdk_reference(topic='flags', filter='<method>')` returned, for several methods, a compact list: lines of text under group headers, with a `detail` field naming `topic='flag_details'`, and none of `composite_members`, `depends_on`, `response_paths`, `applies_to` or `source_file`. Those fields are in the row form, which a flag-name filter returns for one flag and `topic='flag_details'` returns for every flag of a method. So "flag entries additionally carry `composite_members`, `depends_on` and `response_paths`" holds for the row form only. The `method_signatures` block came back with both shapes, so a `flags` result in hand still answers the parameter shape. How the guide reads a flags reply is INV-435. Which filters return which shape is an observation on that server, recorded with its date, and not a rule (INV-169).)

  **Amended at review, 2026-11-18:** the maintainer split this draft. Its MUSTs on reading a
  flags reply became INV-435 (the block above), and this note keeps only the factual
  correction.

- **Commit:** uncommitted

## re-read-the-mcp-servers-changed-prose-and-refresh-the-probe-baseline

- **Implemented:** 2026-11-18 (issue #50)
- **Files changed:** `.claude/skills/auto-test/baseline/mcp-snapshot.json`,
  `tests/test_mcp_call_contracts.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** server 1.46.1, docs index built 2026-11-14 17:44 UTC, 2026-11-18 — server
  now contradicts the plugin, at one place no open issue covers (C1 below). Tools: the probe
  `.claude/skills/auto-test/mcp_probe.py` (`check`, `snapshot`, `update`; read-only calls only,
  `submit_feedback` and `download_resource` blocked in code by `NEVER_CALL`), then
  `get_capabilities()`, `search_docs(query='one mapping_workflow over all related source files or tables together joins relationships')`
  at the default result count, and
  `sdk_guide(topic='configure', platform='linux_apt', language='python')`. `get_capabilities`
  gives `"server_version":"1.46.1"`; the index build is in the `search_docs` reply's
  `metadata`: `"index_built":"2026-11-14 17:44 UTC"`, `"documents_indexed":13404`. The server
  is the version the issue was written against, and the probe reported the same eight changed
  texts the issue names, so the change is what the issue asks for.
- **Summary:** The `/auto-test` probe baseline was captured from server 1.40.10. It is
  refreshed from 1.46.1, after every changed server text was re-read against shipped text and
  each contradiction recorded below, and the static contract in
  `tests/test_mcp_call_contracts.py` is re-verified and re-dated. No file under `source/` or
  `hosts/` changes.
  - **Probe summary line before the refresh** (`mcp_probe.py check`, 2026-11-18, exit 0):
    `14 INFO, 10 WATCH`. The WATCH findings: `content` (`get_capabilities`), `contract-stale`
    (`CONTRACT_VERIFIED_ON is 2026-08-12 (98 days old, limit 90)`), six `description`
    (`find_examples`, `get_sdk_reference`, `mapping_workflow`, `reporting_guide`, `sdk_guide`,
    `search_docs`), `instructions`, and `silent-accept` on `search_docs.category`. No BREAKING,
    no `static-contract-wrong`, no `static-contract-drift`, no conformance violation.
  - **Probe summary line after the refresh** (`mcp_probe.py update`, exit 0, "baseline
    written: .claude/skills/auto-test/baseline/mcp-snapshot.json (13 tools)", then `check`,
    exit 0): `9 INFO, 1 WATCH`. The one WATCH finding is `silent-accept` on
    `search_docs.category`, which the issue leaves in place. No `instructions`, `description`,
    `content` or `contract-stale` finding remains. The refreshed baseline lists `flag_details`
    in `get_sdk_reference`'s declared `topic` enum and in its probed accepted values.
  - **The eight texts re-read**, each against the old baseline's copy, before `update`
    overwrote it:
    - Server `instructions`: the `## NETWORK ACCESS` section moved below the others, unchanged
      in wording; two routing lines were added ("Database/warehouse tables (e.g. Snowflake) →
      export a sample of each table to CSV, then ONE mapping_workflow over the related tables",
      and a Databricks line naming `mapping_workflow` with `environment="databricks"`).
    - `find_examples`: "51 indexed Senzing GitHub repositories" became "53".
    - `get_sdk_reference`: the `flags` topic with a method filter now returns "one line per
      applicable flag … under group headers", and a new topic, "'flag_details' (the full
      definitions and response paths for a method filter)".
    - `mapping_workflow`, `reporting_guide`, `sdk_guide`: each gained an optional
      `environment` ("one of snowflake, aws_lambda, azure_functions, kafka, spark,
      databricks"), whose response "then opens with `environment_note`"; for
      `mapping_workflow`, "dotted DB.SCHEMA.TABLE source labels … infer
      environment=snowflake".
    - `search_docs`: "~2175 chunks" became "~13.5k chunks", and "A result from a Senzing
      whitepaper is one section, dated by `as_of` (last reviewed): act on it, then follow its
      `next`".
    - `get_capabilities` response: the version, "461 codes" to "462", "51 GitHub repositories"
      to "53", the tool entries above, and two `suggested_workflows` steps: C1 below, and the
      "Deploy Senzing" step, now "for production, install the senzingsdk-runtime package on
      your own hardened, CVE-patched base (as the official senzing/ Dockerfiles do);
      senzing/senzingsdk-runtime as a base image is for development and evaluation".
  - **Contradictions with shipped text, for the maintainer to file (not filed):**
    - **C1, no open issue covers it.** `get_capabilities` → `suggested_workflows` →
      "Analyze Data with Senzing (End-to-End)", step 1: "Phase 1 — Map ALL data sources: ONE
      mapping_workflow (steps 1-4) over all the related source files or tables together, so
      joins and relationships between them are seen (produces mapped JSONL). Use a separate
      workflow only for genuinely independent sources." On 1.40.10 the same step read
      "mapping_workflow steps 1-4 for EACH source file". The server `instructions` add the
      same for tables: "ONE mapping_workflow over the related tables". Shipped text runs one
      workflow per source with no exception for related sources:
      `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md:234` ("This module
      runs one workflow **per source**"), `:460` ("## Workflow (per data source)"), `:473-478`
      ("**Per-source mapping requirement:** Each data source **must** complete its own full
      `mapping_workflow` run … Every source gets its own independent `mapping_workflow`
      execution") and `:41` ("a full `mapping_workflow` run, as Step 8's per-source
      requirement demands"). This is the contradiction the issue named, confirmed; the issue
      quoted it at `:233`, which is now `:234`.
    - **C2, no open issue covers it.**
      `source/skills/bootcamp-onboarding/ground-rules.md:655-661` gives as "the live
      illustration" that "`search_docs`' declared description sizes the corpus in chunks, while
      every `search_docs` response carries `metadata.documents_indexed`, a different figure."
      On 1.46.1 the description says "~13.5k chunks" and the reply above carries
      `"documents_indexed":13404`: the two figures now agree to the description's rounding, so
      the passage's illustration no longer shows a disagreement. The rule above it (INV-280)
      is not affected.
    - **Covered by open issue #36.** The `get_sdk_reference` change: the `flags` reply's new
      shape and the `flag_details` topic, which no shipped text names yet.
  - **Read and found consistent with shipped text:** the moved `NETWORK ACCESS` section (no
    shipped text quotes the server `instructions`); the new `environment` parameter, which the
    bootcamp never passes — and
    `sdk_guide(topic='configure', platform='linux_apt', language='python')` still returns the
    `environment` response block with `default_paths` and `engine_config` that
    `source/skills/module-02-sdk-setup/SKILL.md:2275-2281` relies on; the `as_of` and `next`
    fields of a whitepaper result (no file under `source/` or `hosts/` names `as_of`, `next` or
    a whitepaper); the "Deploy Senzing" step, which matches Module 2's container route, a plain
    `debian:bookworm-slim` container with the `linux_apt` packages installed in it
    (`module-02-sdk-setup/SKILL.md:788-791`); and the error-code and repository counts, which
    no file under `source/` or `hosts/` states.
  - **`CONFABULATIONS`.** The live `llm_instructions.common_confabulations` is identical to the
    1.40.10 baseline's, item for item, so `mcp_probe.py` is not edited.
  - **The static contract, re-verified 2026-11-18.** `mcp_probe.py check` reported no
    `static-contract-wrong`, `static-contract-drift` or BREAKING finding. Against the live
    schemas: the 13 live tool names equal `MCP_TOOLS`; every `REQUIRED_PARAMS` entry is in its
    tool's `required` array, and `mapping_workflow`'s two are in its description ("REQUIRED on
    action='start': `file_paths` AND `workspace_dir`"); the four tools classed as conditional
    or requiring nothing declare no required parameter; the `mapping_workflow` `action` enum
    is `start`, `advance`, `back`, `status`, `reset` (plus null); `get_capabilities` reports
    `tool_count` 13. `CONTRACT_VERIFIED_ON` is now `2026-11-18` and `MCP_SERVER_VERSION`
    `1.46.1`, and the comment above them says what was checked. The `MCP_TOOLS` comment's
    tool-count date moves with them, because the count was read again today.
  - **Spelling waiver.** The baseline still holds the server's word the waiver in
    `tests/test_us_english_spelling.py` names, and that test passes, so the waiver stays.
  - **Tests.** No test is added: the change is a re-verified constant and a machine-written
    baseline. `tests/test_mcp_call_contracts.py` and the auto-test tests pass on the refreshed
    baseline, and so do `python3 -m tools.bootcamp_build check` and the full suite.
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. No package's content changes. Verified on Linux only,
    with Python 3.12.3; the change is data and a dated constant, with no branch on the
    platform (INV-001) and no programming language's own mechanism (INV-002).
- **Invariants.** The register is not edited here (INV-365). INV-080 is applied, not changed.
  The change adds no ⛔ line and no bold MUST or NEVER, and ships no new rule: it establishes
  no new invariant.
- **Commit:** uncommitted

## two-module-2-claims-about-the-senzing-mcp-server-no-longer-hold

- **Implemented:** 2026-11-18 (issue #35)
- **Files changed:** `source/skills/module-02-sdk-setup/SKILL.md`,
  `tests/test_record_limit_route_names_no_ranking.py` (renamed from
  `test_record_limit_negative_is_rescoped.py`), `tests/test_prescribed_search_queries.py`,
  `tests/test_sdk_update_offer.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** server 1.46.1, docs index built 2026-11-14 17:44 UTC, 2026-11-18 — server
  now contradicts the plugin, on both claims, as the issue recorded on 2026-11-17. Tools:
  `get_capabilities`, `search_docs`, `sdk_guide`, read-only. Every `search_docs` call was made
  at the default result count, with no `max_results` and no `category`. The server version
  and the index build are the ones the issue was refined against, and each reply matches what
  the issue records, so the change is what the issue asks for. The calls, re-asked before any
  file was changed:
  - `get_capabilities()` gives `"server_version":"1.46.1"`. The index build is not in that
    reply. It is in each `search_docs` reply: `"index_built":"2026-11-14 17:44 UTC"`,
    `"documents_indexed":13404`.
  - **Record limit.**
    `search_docs(query='evaluation license record limit how many records without a license')`
    returns as hit 1 the FAQ "What is the 500 record limit and how do I work around SENZ9000":
    "Without a license, Senzing operates in evaluation mode limited to 500 Distinct Source
    Records (DSRs)." The EULA sections "B. Senzing Production License", "A. Senzing
    Non-Production License" and "End User License Agreement" are hits 6, 7 and 8. So the
    shipped sentence, "its top-ranked hits are EULA grant-of-license prose that states no
    figure, and the figure sits in a lower-ranked FAQ", was false, and so was its marker.
  - **The route Step 5 keeps.**
    `sdk_guide(topic='load', language='python', platform='linux_apt', record_count=1000)`
    returns as the first `compatibility_notes` entry: "LICENSE REQUIRED: You have 1000 records,
    which exceeds the default Senzing license limit of 500 Distinct Source Records." The route
    is unchanged. What the passage now says of `search_docs` is the tool's own description as
    the server gives it: "Full-text BM25 search across all indexed Senzing documentation …
    Returns ranked results with excerpts."
  - **Scoop.** `search_docs(query='scoop-senzingsdk update scoop update senzingsdk')` returns as
    hit 1 the `senzing/scoop-senzingsdk` README, whole. It opens with the heading
    "scoop-senzingsdk" and the line "Scoop bucket for installing the Senzing SDK on Windows."
    (link markup left out here), and carries "### Update" with `scoop update senzingsdk`. Hits
    2 to 7 are its CHANGELOG and its `docs/` pages.
  - **Homebrew, the relay's own query.**
    `search_docs(query='homebrew-senzingsdk preview release unsupported tap install cask')`
    returns three sections titled `senzing/homebrew-senzingsdk`: "Install" (hit 1), "Synopsis"
    (hit 7: "A Homebrew tap to publish the Senzing SDK for macOS.", link markup left out here)
    and "Upgrade" (hit 10). All three were read. The other hits are the tap's
    `docs/` pages, its CHANGELOG and the macOS quickstart. The record this query had named a
    section "homebrew-senzingsdk" as its top hit; no section of that name came back.
  - **Homebrew, the update route.**
    `search_docs(query='homebrew-senzingsdk upgrade cask brew upgrade senzingsdk')` returns as
    hit 1 the FAQ "What are the exact steps to migrate from V3 to V4?" and as hit 2
    `senzing/homebrew-senzingsdk` section "Upgrade": `brew update`, then
    `brew upgrade --cask senzingsdk`. The README's "Install" and "Uninstall" sections are hits
    7 and 9. The record's band, `ON TARGET BELOW AN ADJACENT TOP HIT`, still holds.
  - **The notice's own words.**
    `search_docs(query='Preview Release Unsupported provided as-is with no warranty and is not supported')`
    returns EULA warranty sections, two support FAQs and other pages, and no document from
    `senzing/homebrew-senzingsdk` or `senzing/scoop-senzingsdk`.

  That neither README carries the notice is an absence claim, so (INV-213):
  owner-checked: `search_docs` is the route that carries both READMEs, and the route the relay
  itself named — it returned the Scoop README whole and the Homebrew README's Install,
  Synopsis, Upgrade and Uninstall sections, and none of them holds the words "preview",
  "unsupported" or "warranty". `sdk_guide(topic='install', platform='macos_arm')` and
  `sdk_guide(topic='install', platform='windows')` were asked too: their `install_commands`
  call them "the official Senzing Homebrew tap" and "the official Senzing Scoop bucket", and
  where those replies say "unsupported" it is of the Python SDK off Linux and of
  `senzing-garage` repositories, not of the tap or the bucket.
  The limit of that check: the Homebrew README is served in sections, and only the sections
  those calls returned were read. The file was not read whole. No shipped text now says the
  notice is absent, and no marker says so, as the issue decides.
- **Summary:** Module 2 said two things about the Senzing MCP server that the server does not
  return (`dry-run-2026-11-17`, findings 2 and 3). Both are corrected to the calls above, and
  neither passage now depends on which `search_docs` hit ranks where.
  - **Step 5, the record limit.** The fallback still fills `{record limit}` from
    `sdk_guide(topic='load', …, record_count=1000)`. Its reason now reads: "`sdk_guide` states
    the figure in a fixed field, `compatibility_notes`, while `search_docs` results are
    ranked." The sentences saying which hits rank where and that the top hit has no figure
    are removed, with the `MCP-NEGATIVE` marker for the record-limit query. The passage keeps
    "Never substitute a hardcoded or remembered figure" with its INV-080 citation, and
    carries no figure and no date. The ⛔ line above it is not edited.
  - **Step 2, the preview relay.** Removed for both platforms: the two parentheticals in the
    platform list, which now read "(Homebrew cask)" and "(Scoop)"; the ⚠️ paragraph, with its
    prescribed query and its pointer to "The update command"; and the clauses in routing
    rules 3 and 4. Rule 3 still resolves to `platform='macos_arm'` and rule 4 to
    `platform='windows'`. Nothing replaces the relay. Step 1b's statement of the update route
    is not edited.
  - **`VERIFIED_QUERIES`.** Two records are removed, because no shipped file prescribes their
    query now: the record-limit query and the Homebrew preview query. The two update-route
    records are re-measured and stamped server 1.46.1, docs index 2026-11-14 17:44 UTC,
    2026-11-18. Neither describes the notice, and the Scoop record's `sections` is `("Update",)`.
    The Homebrew record keeps its band.
  - **What a bootcamper is told changes.** On macOS Apple Silicon and on Windows with Scoop,
    the guide no longer says the install route is an unsupported preview release.
  - **Every assistant.** The changed passages sit outside every host marker and name no
    assistant. `python3 -m tools.bootcamp_build check` passes, and a build of all five
    packages was read: each carries the corrected Step 5 sentence, and none carries the
    relay or either removed query.
  - **Differs from the issue's wording, not from what it asks.** The record-limit test file is
    renamed, which the issue allows. The class `StepTwoRelaysThePreviewStatus` is renamed
    `StepTwoStatesNoPreviewClaim`, because it now asserts the opposite. One `search_docs`
    call beyond the three the issue names was made, of the notice's own words, at the default
    result count.
  - **Tests.**
    - `tests/test_record_limit_route_names_no_ranking.py`, 16 tests where the file it replaces
      had 13. One function, `problems()`, reads the Step 5 passage and reports a rank claim,
      an absence claim about `search_docs`, a marker for a `search_docs` query, the retired
      query, a `search_docs` sentence that does not say "ranked", and a passage that no longer
      names `search_docs` at all. The shipped passage must give none. The file also holds the
      fill route, the fixed-field reason, no figure, no date and no "active license" claim,
      that no Markdown file under `source/` names the retired query, and that
      `VERIFIED_QUERIES` has no record for it.
    - Its negative controls run on every pass: the passage as it shipped until this issue is
      reported for its rank claim, its absence claim and its marker; the passage as it read
      before it was first rescoped, in 2026-09, is reported for its absence claim; the
      corrected passage with only a marker put back, with a rank claim in a second sentence,
      or with the `search_docs` half deleted is reported for that alone; and the corrected
      passage is clean.
    - `tests/test_sdk_update_offer.py`: `StepTwoStatesNoPreviewClaim`, 8 tests where the class
      it replaces had 2. `preview_claims()` reports the word "preview" anywhere in Step 2,
      comments included, and any sentence that names the tap, the bucket or its package
      manager and gives it a support status. Step 2 must give none; the module must not hold
      the retired query or the notice's title; Step 2 must not point at "The update command";
      Step 1b must still state both update routes; and the platform list and rules 3 and 4
      must still name both native routes. Negative controls on every pass: each of the five
      retired pieces is reported, three rewordings without the word "preview" are reported,
      and Step 2's own corrected lines are not.
    - `tests/test_prescribed_search_queries.py` gains no test. Its
      `test_the_allowlist_has_no_dead_entries` is what required the two removals.
    - Negative control run once, in a throwaway clone of `0d1b82f` holding only the two
      rewritten test files: each gives `FAILED (failures=3)`.
    - Prose is matched with whitespace collapsed (INV-346). The marker check reads lines and
      says why at the read.
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. Nothing here shows what a live guide says at Step 2 or
    Step 5. The tests read Markdown and call no server: they cannot show what either README
    says on a later index. Verified on Linux only, with Python 3.12.3. The change is Markdown
    text and standard-library tests with no branch on the platform (INV-001), and it names no
    programming language's own mechanism (INV-002).
  - **Not changed.** The other dated markers and quotations in the same file, the Step 1b
    marker stamped server 1.37.14 among them (#38). How the Windows-with-Python route is
    chosen (#40). The `/auto-test` probe baseline (#50). `specs/mcp-coverage.jsonl`, whose
    2026-10-15 and 2026-10-19 rows record the preview claim as it then stood: it is a dated
    record written by its own command.
- **Invariants.** The register is not edited here (INV-365). INV-080, INV-194, INV-213, INV-219
  and INV-291 are not changed. The lines this change adds or edits under `source/` carry no ⛔
  and no bold MUST or NEVER, and `conformance.py since --since-last-audit` reports none from
  this change. The
  change ships one hard-rule line, in the docstring of
  `tests/test_record_limit_route_names_no_ranking.py`, and the block below covers it (INV-309).
  The Step 2 guard is not drafted as an invariant: it holds the text to what the server
  returned on the dates above, and the issue itself says the relay returns if a README
  carries the notice again, so it is INV-080 applied to one fact and not a standing rule about
  previews. Beyond the one block the change establishes no new invariant.

- **DEFERRED INVARIANT (resolved INV-436, registered by the maintainer 2026-11-18).** Module 2 Step 5's record-limit fallback says of `search_docs` only that its results are ranked. The rule already shipping, quoted:
    - ⛔ **Step 5's record-limit fallback says of `search_docs` only that its results are ranked: it never says which hit ranks where, never says that a query lacks the figure, and carries no `MCP-NEGATIVE` marker for a record-limit query.** — in `tests/test_record_limit_route_names_no_ranking.py`
    - `source/skills/module-02-sdk-setup/SKILL.md` — ⛔ Step 5's fallback gives as its reason for naming `sdk_guide` that it states the figure in a fixed field, `compatibility_notes`, while `search_docs` results are ranked, and says nothing else of `search_docs`

  Enforced by `tests/test_record_limit_route_names_no_ranking.py`.

  **Why it is not an existing invariant:** INV-080 says where a Senzing fact comes from, and
  the sentence it would have caught here was sourced: it was measured, dated and carried a
  marker, and an index rebuild made it false. INV-194 scopes a negative finding to the tool
  and parameters asked, which the retired marker did. INV-291 has an inline route record a
  rank band and a read-past note, and so permits a statement of which hit ranks where at a
  route the guide runs; this passage runs no `search_docs` route, so no band applies to it.
  INV-219 binds how a test reads such a claim, not whether shipped text makes one. So the
  ranking sentence could be written back, with a fresh date, and contradict no registered
  wording.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — Module 2 Step 5's fallback, which fills `{record limit}` from `sdk_guide(topic='load', …, record_count=<above the default limit>)`, MUST give as its reason for naming that tool that `sdk_guide` states the figure in a fixed field, `compatibility_notes`, and MUST say of `search_docs` only that its results are ranked. The passage MUST NOT say which `search_docs` hit ranks where, MUST NOT say that a `search_docs` query lacks the figure, and MUST NOT carry an `MCP-NEGATIVE` marker for a record-limit `search_docs` query; no shipped file prescribes such a query and `VERIFIED_QUERIES` records none. Observed: the passage's statement about `search_docs` was made false twice by a rebuild of the docs index while the route it justified kept working. It first said the query returned no figure, and the index built 2026-09-24 carried an FAQ that states it. It then said the top-ranked hits state no figure and the FAQ ranks lower, and by 2026-11-17 (server 1.46.1, docs index 2026-11-14 17:44 UTC) the FAQ was the top hit. A reason that names a fixed field holds whichever hit comes first; a reason that describes a ranking is true of one build of the index. This binds one passage. It does not bind a route the guide runs, whose record carries a rank band and a read-past note under INV-291. (Relates to INV-080, INV-194 and INV-291.) Enforced by `tests/test_record_limit_route_names_no_ranking.py`. (Source: `two-module-2-claims-about-the-senzing-mcp-server-no-longer-hold`, 2026-11-18.)

- **Commit:** uncommitted

## the-packager-omits-symlinked-directories-unnamed-skips-utf-16-text-and-shares-the-feedback-file

- **Implemented:** 2026-11-18 (issue #46)
- **Files changed:** `source/scripts/package_bootcamp.py`,
  `source/skills/bootcamp-onboarding/packaging.md`, `source/commands/package-bootcamp.md`,
  `tests/test_package_bootcamp.py`, `tests/test_open_me_first_matches_the_manifest.py`,
  `tests/test_packaging_consent_gate_ships.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-18 against the change itself:
  it changes which of the bootcamper's own files the packager walks, scans and carries, and
  what the bootcamp's own text says about that. The three secret classes, the Senzing license
  payload among them, are read from `secret_patterns.py`, which does not change. That Windows
  PowerShell 5.1 writes UTF-16 from a `>` redirect is a statement about PowerShell, taken
  from the issue, and was not checked on a Windows machine here. Nothing says anything about
  Senzing or about what the Senzing MCP server serves. No absence claim about the server is
  made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** Four gaps between what `package_bootcamp.py` does and what its manifest and the
  consent question say are closed (`dry-run-2026-11-17`, finding 12, and a fourth gap found
  when the issue was refined). The file was read on `main` at `4486c25`, after #25, #28, #30,
  #31 and #45 changed it, and the new tests fail on that commit (see **Tests**).
  - **Symlinked directories.** `collect()` does not enter a symlinked directory, wherever it
    points, and lists it in `excluded` as `<path>/` with the reason "a symlinked directory;
    not followed, so nothing under it is packaged". Before, a link inside a walked tree was in
    neither the archive nor `excluded`, and a candidate root that was itself a link was walked,
    because `os.walk` follows the directory it starts on. A candidate root is now checked
    before the walk, and so is each directory above it inside the project: with `data` a link,
    `data/exports` is not entered and `data/` is named. A rule that matches the link's own
    path is reported first, as `excluded by rule: <rule>`, as before. The reason does not name
    the link's target. A root that is a link is not reported on the dry run's `absent:` line,
    which lists only roots that are not in the project.
  - **Windows directory junctions.** A junction is treated as a symlinked directory. It is
    read from the reparse tag `os.lstat` reports (`IO_REPARSE_TAG_MOUNT_POINT`), because
    `os.path.islink` does not report one and `os.path.isjunction` needs Python 3.12. No
    junction was created and nothing ran on Windows: one test gives the check a stand-in
    `lstat` result.
  - **Symlinked files.** A link that resolves inside the project is also checked against the
    exclusion rules by its resolved project-relative path. A match excludes it with the reason
    `excluded by rule: <rule> (the rule matches the path this link resolves to)`. So
    `docs/x.csv -> ../data/raw/customers.csv` is left out on both profiles, and a link named
    `notes.txt` that resolves to a `.db` file is left out of `share`. A link to a path no rule
    matches is packaged under the link's path, and a link that resolves outside the project
    keeps the reason `resolves outside the project root; not packaged`, both as before.
  - **UTF-16 text.** `_scan()` decodes each block as UTF-8, UTF-16 little-endian and UTF-16
    big-endian (`SCAN_ENCODINGS`) and applies the same patterns to each, so a secret is found
    in either byte order, with or without a byte-order mark. The decoders are incremental and
    each encoding carries its own tail, so a secret that straddles a scan-block boundary is
    found. The reason is unchanged: `excluded: content matched a secret pattern (<class>)`.
    No other encoding is read. `secret_patterns.py` and `write-gate.py` do not change, as the
    issue decides, so the write gate still reads UTF-8 only.
    The scan costs more, because each block is now decoded and searched three times.
    Measured once on the machine that did this work, on a 100 MiB file: 1.24 s before and
    2.09 s after for random bytes, and 0.33 s before and 0.59 s after for JSON lines.
  - **The feedback file and the in-progress recap.** `docs/feedback` and `docs/progress` are
    new `share`-only rules, so they match at any depth and appear in
    `exclusion_rules_applied.share_only`. `transfer` carries both directories.
  - **`OPEN_ME_FIRST.md`.** On `share`, the "What is NOT here, and why" list gains a bullet
    naming `docs/feedback/` and `docs/progress/`. On `transfer`, a sentence of its own after
    the profile paragraph names `docs/feedback/SENZING_BOOTCAMP_FEEDBACK.md` and
    `docs/progress/recap_checkpoint.md`, each only when the manifest's `included` list carries
    it. The profile paragraph and the "To resume" paragraph are byte for byte what they were,
    and a package with neither file reads as before.
  - **The consent question.** Option 2 reads as the issue gives it: "the above plus your
    database backup, saved bootcamp feedback, in-progress recap, config and mappings, …". The
    two new items sit on its first lines. Its last two physical lines are unchanged, and so
    is `tests/test_quoted_sizes_say_what_they_missed.py`, whose controls anchor on them.
    Options 1 and 3 are unchanged.
  - **Step 4 and the command.** The guarantee list in `packaging.md` Step 4 names the two
    paths as dropped by `share` and carried by `transfer`, and says that a symlinked directory
    is never followed and is named, that a symlinked file is checked by the path it resolves
    to, and that the content scan reads UTF-16 text. The profile summary in
    `source/commands/package-bootcamp.md` names the two paths as dropped by `share` and
    carried by `transfer`. No line carrying a ⛔ was edited.
  - **Compatibility.** No command-line option changes. `PACKAGE_MANIFEST.json` keeps
    `"schema": 1` and its keys.
  - **Not changed.** Other content under `docs/` that `share` carries. `SECRET_PATTERN` and
    the write gate's secret check. Step 5 of `packaging.md`. The `absent:` report.
  - **Every assistant.** Every changed passage sits outside every host marker and names no
    assistant, so all five packages get the same text. `python3 -m tools.bootcamp_build check`
    passes.
  - **Tests.** 51 new tests in three existing files.
    - `tests/test_package_bootcamp.py` gains four classes, 32 tests. Eleven read symlinked
      directories: a link that resolves inside the project and one that resolves outside it,
      on both profiles; a candidate root that is a link, inside and outside; a root below a
      linked directory; a rule matching the link's own path; the written archive and its
      manifest; the reason's wording and that the manifest names no target; the control
      below; a real directory and a linked file, which are not linked directories; and the
      junction stand-in. Seven read symlinked files, the first of them from the members of a
      written `share` archive. Seven read UTF-16: four forms of each of the three secret
      classes, a secret straddling a block boundary in each form, an odd block length, the
      written archive, and clean UTF-16 text that still travels. Six read the two new rules,
      on written `share` and `transfer` archives, and one more reads the consent question
      against the rules.
    - `tests/test_open_me_first_matches_the_manifest.py` gains three classes, 10 tests: both
      files named, one, the other and neither; a partial package; a file on disk that the
      secret scan excludes and that is therefore not named; and the `share` list.
    - `tests/test_packaging_consent_gate_ships.py` gains three classes, 9 tests: option 2
      word for word, its last two physical lines, options 1 and 3, the Step 4 list and the
      command's summary.
    - A test that needs a symlink skips, with its reason, where the platform cannot create
      one. None skipped on the machine that ran them.
    - Every secret-shaped string the new cases use is put together when the test runs, from a
      pattern's fixed prefix and characters drawn from a seeded generator. None is written
      in a file whole.
    - Negative controls that run on every pass (INV-265): with the link check switched off,
      a link inside a walked tree is in neither list and a linked root is walked; with the
      scan reading UTF-8 only, all twelve UTF-16 fixtures are packaged; a link's own path
      matches no rule; and the text a complete package carries fails each `OPEN_ME_FIRST.md`
      case.
    - Negative control run once, in a throwaway clone of `4486c25` holding only the three
      test files: `tests/test_package_bootcamp.py` gives `FAILED (failures=42, errors=13)`,
      `tests/test_open_me_first_matches_the_manifest.py` gives
      `FAILED (failures=6, errors=1)` and `tests/test_packaging_consent_gate_ships.py` gives
      `FAILED (failures=8, errors=1)`. That run was made before the odd-block-length test
      was added.
    - Thirteen small changes to the script were each tried once in that clone, with the
      whole change applied, and each turns at least one of the three files red: a walked link not named, a linked root
      followed, no resolved-path check, UTF-8 only, no big-endian read, no carried tail,
      either rule dropped, the `transfer` sentence dropped, the `share` bullet dropped, the
      sentence built from something other than `included`, the junction tag ignored, and a
      decoder that is not incremental.
    - Prose is matched with whitespace collapsed (INV-346).
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. Nothing here shows what a live guide asks or says.
    Verified on Linux only, with Python 3.12.3: no run on macOS or on Windows happened, no
    Windows junction was created, and no file written by Windows PowerShell 5.1 was read. The
    script uses the standard library only and has no branch on the platform (INV-001), and
    nothing in the change is specific to a programming language (INV-002).
  - **Drafted, not filed.** One finding outside this issue's scope, for the maintainer to
    file or drop. It was seen on `4486c25` and is unchanged by this work.
    - *Title:* The packager stops with a traceback on a symlink loop.
    - *Body:* `collect()` in `source/scripts/package_bootcamp.py` calls `Path.resolve()` on
      each member and catches `OSError`. On Python 3.12.3, a link that loops (`docs/a -> b`,
      `docs/b -> a`) makes `resolve()` raise `RuntimeError: Symlink loop from …`, which is not
      caught, so `--dry-run` and the write both end in a traceback and no archive is written.
      Expected: the link is listed in `excluded` with a reason and the run goes on, as it does
      for an unreadable member. Seen by running the script on a scratch directory holding one
      file and the two links.
- **Invariants.** The register is not edited here (INV-365). INV-109, INV-135 and INV-410 are
  not changed. The change ships three hard-rule lines, all in the docstring of
  `tests/test_package_bootcamp.py`. `since` does not report them, because `tests/` is not a
  rule home. The lines this change adds or edits under `source/` carry no ⛔ and no bold MUST
  or NEVER. The three blocks below cover the three rules (INV-309). Beyond them the change
  establishes no new invariant.

- **DEFERRED INVARIANT (resolved INV-437, registered by the maintainer 2026-11-18).** The packager never follows a link into a path it would leave out, and names what it did not enter. The rule already shipping, quoted:
    - ⛔ **The packager never enters a symlinked directory and always names it, and it checks a symlinked file by the path it resolves to.** — in `tests/test_package_bootcamp.py`
    - `source/scripts/package_bootcamp.py` — ⛔ `collect()` checks each candidate root and each directory the walk lists, names a linked one in `excluded`, and checks a member's resolved path against the exclusion rules
    - `source/skills/bootcamp-onboarding/packaging.md` — ⛔ Step 4's "Symlinks resolved, then compared" bullet says a symlinked directory is never followed and is named, and a symlinked file is checked by the path it resolves to

  Enforced by `tests/test_package_bootcamp.py` (`ASymlinkedDirectoryIsNeverEnteredAndIsNamed`,
  `ASymlinkedFileIsCheckedByThePathItResolvesTo`).

  **Why it is not an existing invariant:** INV-410 says that `share` carries none of the
  loader inputs wherever they sit, that an exclusion rule matches its segments at any depth,
  and that each excluded path is named with its rule. It reads a path's own segments, and a
  link's own path matches no rule, so it did not stop `docs/x.csv` from carrying a file under
  `data/raw/`. It also binds the loader inputs on `share`, not every rule on both profiles,
  and says nothing about a directory the walk does not enter. INV-200 governs where the
  bootcamp writes; the packager's check for a link that leaves the project borrows its
  resolve-then-compare and is not stated by it. The packaging feature's own invariant, Draft
  1 of `the-bootcamp-cannot-leave-the-machine-it-was-built-on`, names symlink resolution and
  has been held since 2026-08-27. The maintainer may fold this wording into Draft 1 when
  registering it; that is a different act and is not drafted here.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — `package_bootcamp.py` MUST NOT enter a symlinked directory, whether it resolves inside or outside the project, and whether it is found during the walk, is a candidate root itself or is a directory above a candidate root inside the project. A Windows directory junction counts as a symlinked directory. Each one MUST be listed in `PACKAGE_MANIFEST.json`'s `excluded` list as `<path>/`: with the rule, when an exclusion rule matches the link's own path, and otherwise with a reason saying it is a symlinked directory that was not followed. That reason MUST NOT name the link's target, because the manifest travels with the archive and a target can hold a user name or a path outside the project. A symlinked file that resolves inside the project MUST be checked against the profile's exclusion rules by its resolved project-relative path as well as by its own path; a match on either MUST exclude it, and the reason MUST name the rule. A link that resolves to a path no rule matches is packaged under the link's path, and a link that resolves outside the project is excluded and named as resolving outside the project root. Observed (`dry-run-2026-11-17`, finding 12, and the refinement of issue #46): a symlinked directory was in neither the archive nor `excluded`, and on `share` a link under `docs/` to a file under `data/raw/` was packaged under the link's name. Enforced by `tests/test_package_bootcamp.py`, which builds the links in fixture projects and skips, with its reason, where the platform cannot create one; it was run on Linux only, creates no junction (the junction case is a stand-in `lstat` result), and **cannot** establish what a live packaging run on a Bootcamper's project excludes. (Source: `the-packager-omits-symlinked-directories-unnamed-skips-utf-16-text-and-shares-the-feedback-file`, GitHub issue #46, 2026-11-18.)

- **DEFERRED INVARIANT (resolved INV-438, registered by the maintainer 2026-11-18).** The packager's secret scan reads UTF-16 text as well as UTF-8. The rule already shipping, quoted:
    - ⛔ **The packager's secret scan reads every member as UTF-16 text as well as UTF-8.** — in `tests/test_package_bootcamp.py`
    - `source/scripts/package_bootcamp.py` — ⛔ `_scan()` decodes each block in every encoding in `SCAN_ENCODINGS` and applies the secret patterns to each
    - `source/skills/bootcamp-onboarding/packaging.md` — ⛔ Step 4's "Content-scanned" bullet says the scan reads each member as UTF-8 and as UTF-16 text, in either byte order, with or without a byte-order mark

  Enforced by `tests/test_package_bootcamp.py` (`Utf16TextIsScannedForSecrets`).

  **Why it is not an existing invariant:** INV-109 names the three secret classes the write
  gate must detect. It binds `write-gate.py`, and it says nothing about the packager or about
  the encoding a file is read in. `tests/test_secret_patterns_are_shared.py` holds the two
  pattern strings equal and says itself that equal patterns do not establish equal
  application. Draft 1 of `the-bootcamp-cannot-leave-the-machine-it-was-built-on`, held since
  2026-08-27, covers a byte-level scan with no file-type allowlist and names no encoding. So
  the scan could go back to reading UTF-8 only and contradict no registered wording. The
  maintainer may fold this into Draft 1 instead.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — `package_bootcamp.py`'s content scan MUST apply the secret patterns to every member read as UTF-8 text and as UTF-16 text, little-endian and big-endian, with or without a byte-order mark, and MUST find a pattern that straddles a scan-block boundary in each of them. A member that matches in any of those readings MUST be excluded and named in `PACKAGE_MANIFEST.json` with the secret's class, and the manifest MUST NOT echo the matched text. No other encoding is read. This binds the packager only: the write gate's secret check (INV-109) is not changed by it. Observed (`dry-run-2026-11-17`, finding 12): a UTF-16 file holding a synthetic secret-shaped id was packaged, because the scan decoded it as UTF-8; Windows PowerShell 5.1 writes UTF-16 from a `>` redirect. Enforced by `tests/test_package_bootcamp.py`, which writes each of the three secret classes in the four UTF-16 forms from strings put together at run time; it was run on Linux only, reads no file that PowerShell wrote, and **cannot** establish that a secret in some other encoding is found. (Source: `the-packager-omits-symlinked-directories-unnamed-skips-utf-16-text-and-shares-the-feedback-file`, GitHub issue #46, 2026-11-18.)

- **DEFERRED INVARIANT — awaiting the maintainer's sign-off; NOT minted.** The saved bootcamp feedback and the in-progress recap travel on `transfer` only, and each profile's text says so. The rule already shipping, quoted:
    - ⛔ **The saved bootcamp feedback and the in-progress recap travel on `transfer` only, and each profile's text says so.** — in `tests/test_package_bootcamp.py`
    - `source/scripts/package_bootcamp.py` — ⛔ `SHARE_EXCLUDE` holds `docs/feedback` and `docs/progress`, and `open_me_first()` names the two files on `transfer` from the manifest's `included` list and lists both directories on `share` among what is not there
    - `source/skills/bootcamp-onboarding/packaging.md` — ⛔ option 2 of the pinned question names the saved bootcamp feedback and the in-progress recap and option 1 does not, and Step 4's "Never packaged on `share`" bullet names both paths and says `transfer` carries them
    - `source/commands/package-bootcamp.md` — ⛔ the profile summary says both paths are dropped by `share` and carried by `transfer`

  Enforced by `tests/test_package_bootcamp.py` (`TheWorkingNotesTravelOnTransferOnly`),
  `tests/test_open_me_first_matches_the_manifest.py` and
  `tests/test_packaging_consent_gate_ships.py`.

  **Why it is not an existing invariant:** INV-410 binds the loader inputs on `share` and how
  a rule matches, not the feedback file or the recap checkpoint. INV-015 says where feedback
  is captured, and nothing about whether it travels in a package. INV-388 binds the size an
  option quotes, and INV-051 and INV-056 the form and pinning of the question, not which
  files an option names. The deferred rule that `OPEN_ME_FIRST.md` says only what the
  manifest includes (issue #321, held 2026-10-02) covers how the `transfer` sentence is
  built, and does not say which profile carries these two files. So `share` could carry the
  bootcamper's own feedback text again, or option 2 could stop naming it, and contradict no
  registered wording.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — The packaged `share` profile MUST carry nothing under `docs/feedback/` or `docs/progress/`, wherever in the project tree they sit: the saved bootcamp feedback and the in-progress recap are the Bootcamper's working notes, in their own words, and not results. Each MUST be an exclusion rule of that profile, named in `PACKAGE_MANIFEST.json`'s `excluded` list where it applied and listed in `exclusion_rules_applied.share_only`, and `OPEN_ME_FIRST.md` on `share` MUST list both among what is not there. The `transfer` profile MUST carry both, and its `OPEN_ME_FIRST.md` MUST name `docs/feedback/SENZING_BOOTCAMP_FEEDBACK.md` and `docs/progress/recap_checkpoint.md` each only when the manifest's `included` list carries it. The pinned consent question in `packaging.md` MUST name the saved bootcamp feedback and the in-progress recap in the option that produces `transfer` and MUST NOT name them in the option that produces `share`, and `packaging.md` Step 4 and `source/commands/package-bootcamp.md` MUST say which profile carries them. A project with neither file packages without error. Observed (`dry-run-2026-11-17`, finding 12): `share` carried `docs/feedback/SENZING_BOOTCAMP_FEEDBACK.md` and `docs/progress/recap_checkpoint.md`, and neither the consent question nor `OPEN_ME_FIRST.md` named them. Enforced by `tests/test_package_bootcamp.py`, `tests/test_open_me_first_matches_the_manifest.py` and `tests/test_packaging_consent_gate_ships.py`, which read archives built from fixtures and the shipped wording; they **cannot** establish what a live guide asks, and they say nothing about other content under `docs/` that `share` carries. (Source: `the-packager-omits-symlinked-directories-unnamed-skips-utf-16-text-and-shares-the-feedback-file`, GitHub issue #46, 2026-11-18.)

  **HELD 2026-11-18:** held with the other packaging blocks,
  `the-bootcamp-cannot-leave-the-machine-it-was-built-on` (Draft 1) and
  `open-me-first-says-only-what-the-manifest-includes`, because it pins `OPEN_ME_FIRST.md`
  content in the same feature. Revisit after `dry-run` phase 3 has exercised packaging.

- **Commit:** uncommitted

## restated-rules-and-lists-in-shipped-text-have-drifted-from-their-source

- **Implemented:** 2026-11-17 (issue #45)
- **Files changed:** `source/skills/module-01-business-problem/phase2-document-confirm.md`,
  `source/skills/module-02-sdk-setup/SKILL.md`,
  `source/skills/module-03-system-verification/phase2-report-close.md`,
  `source/skills/module-03b-truthset-visualization/phase2-close.md`,
  `source/skills/module-04-data-collection/SKILL.md`,
  `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md`,
  `source/skills/bootcamp-onboarding/ground-rules.md`, `source/skills/graduation/SKILL.md`,
  `source/hooks/fallbacks/checkpoint-tick.md`, `source/scripts/package_bootcamp.py`,
  `tests/test_gate_options_have_handling_steps.py`,
  `tests/test_generated_scenario_marker_drop_is_exempt.py`,
  `tests/test_restatements_say_what_their_source_says.py` (new),
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it corrects seven places where the bootcamp's own text restates the bootcamp's own text, a
  register entry or a test file. The order in which Module 4 recommends CORD, the free-data
  catalog and generated data is the bootcamp's own recommendation, already stated in the file,
  and the offer's description of the catalog is unchanged. `docs/mapping/{source_name}_mapper.md`
  is a file the bootcamp defines. None of that says anything about Senzing or about what the
  Senzing MCP server serves. No absence claim about the server is made, so INV-213's
  `owner-checked:` clause is not owed.
- **Summary:** Seven restatements in shipped text now say what their source says. These are
  findings 15, 20, 21, 28 and 29 of `production-readiness-audit-2026-11-17`, and the two parts
  of finding 23 that #32 did not take. Each was read on `main` at `59025e1` first: none had
  been corrected by an earlier merge, and the new tests fail on that commit (see **Tests**).
  - **Module closes (finding 20).** The closes of Discover the Business Problem and SDK setup
    listed "update progress, append the recap section, present the end-of-module summary" and
    left out Step 0. Both now use the form Data collection, Data processing and Query,
    Visualize and Discover already use: its Step 0 checks, update progress, append the recap
    section, present the summary. The close of Data Quality, Mapping, and Transformation named
    Step 0, then the summary, then the recap, and no progress update. It now gives Step 0,
    progress, the recap section (INV-085), the summary (INV-032) and the completion line
    (INV-079), in that order. The closes of System verification and Truth Set visualization
    number the steps 1 to 4; each now says "Run Module Completion's Step 0 checks first, then:"
    before item 1. The numbered items are unchanged.
  - **Module 4's data hierarchy (finding 21).** The secondary offer, made when CORD is
    declined, gave "Free raw data" and "Synthesized test data" as two equal options. It is
    still one quote with both entries and no question. Its lead now says "I recommend free raw
    data next. If nothing in that collection fits, I can generate test data instead", the
    first entry opens "Recommended." and the second opens "The fallback, when nothing in that
    collection fits." The "Synthesized test data" entry under **Handling each answer** and
    the hierarchy under **Agent behavior** already gave that order and are unchanged. Both
    entry names are unchanged, so the handling entries keyed on them still match. The scope of
    "last resort" is unchanged.
  - **Two citations (finding 15).** The sentence above the stage table states two subjects,
    one row per stage (INV-140) and one level per row (INV-141), and cited INV-140 alone. It
    now cites both. The list of retired nudge rules named INV-141, which is in force: the
    register lists it in its group's main list, and its 2026-11-16 amendment keeps "exactly
    one effort level" per row. INV-141 is removed from that list. The other five ids are in
    the register's "Fully superseded" list for the group.
  - **The marker's readers (finding 23).** Graduation's Step 5b listed the readers of the
    generated-scenario marker by step number and left out Module 6 Phase C step 13. It now
    names them by module and phase: Module 4, Module 6 Phase C and Module 6 Phase D. The
    docstring of `tests/test_generated_scenario_marker_drop_is_exempt.py` repeated the list
    and is brought to the same form. The marker string is unchanged.
  - **The checkpoint fallback (finding 23).** `source/hooks/fallbacks/checkpoint-tick.md` said
    the checkpoint is refreshed "as `module-completion.md` describes". The rule is the
    "In-progress recap checkpoint" rule in `ground-rules.md`, and the fallback now points
    there, in the form `failed-run-net.md` uses for "Worked steers". The rule itself is
    unchanged.
  - **The packager's comment (finding 28).** The comment above `DATABASE_BACKUP_ROOT` named
    `tests/test_package_bootcamp.py` as the test that pins the constant to the tuple. That
    file does not read the constant; `tests/test_quoted_sizes_say_what_they_missed.py` does,
    and the comment now names it. No code changes.
  - **Module 5's per-source documents (finding 29).** Step 18 wrote
    `docs/mapping/mapping_[name].md` and `docs/mapping/{source_name}_mapper.md` for each
    source, and only `_mapper.md` is read. Step 18 no longer writes the first. The structure
    it gives for `_mapper.md` gains a `## How to run` section, between `## Quality Notes` and
    `## Record Type Check`, naming the transformation program (the shared one when it is
    shared) and the command that runs it on this source. That was the only content the
    dropped document had that `_mapper.md` lacked. The lead sentence now says `_mapper.md` is
    the source's one mapping document. The transformation lineage document and the
    `## Record Type Check` section are unchanged.
  - **Not changed.** The reader list of `bootcamp_complete()`, which #32 settled. The text of
    `specs/INVARIANTS.md`. The closes of Entity Resolution Concepts and Bootcamp preparation.
    The "In-progress recap checkpoint" rule. The other ids in the retired list, and whether
    that list is complete. A `docs/mapping/mapping_[name].md` already in a project from an
    earlier run: no step deletes, migrates or reads it.
  - **Every assistant.** Every changed passage sits outside every host marker and names no
    assistant, so all five packages get the same text. `python3 -m tools.bootcamp_build check`
    passes.
  - **Tests.** `tests/test_restatements_say_what_their_source_says.py` is new, with 35 tests
    in five classes, and `tests/test_gate_options_have_handling_steps.py` gains
    `Module4StatesOneDataHierarchy`, with 5 tests.
    - Ten read the module closes. The order of the steps is read from the opening of
      `module-completion.md` and checked against that file's `## Step N:` headings. A close
      is found by scanning `source/skills/` for the phrase "standard **Module Completion**
      process" (INV-246), and every module directory but Entity Resolution Concepts' must
      have one that lists the steps. Each close must name Step 0 first and keep the order.
    - Six read the two citations. The retired list is compared with the "Fully superseded"
      lists read from the index of `specs/INVARIANTS.md`, and the register's own entries for
      INV-140 and INV-141 must state the two subjects and be in force.
    - Eight read the marker's readers. A reader is any file under `source/skills/` that
      contains the marker's text and is neither Module 1's writer nor `graduation/SKILL.md`.
      Its name in the list is read from its path, and a marker that wraps across a line is
      still found. The marker test's docstring must repeat graduation's list.
    - Four read the fallback's pointer and the packager's comment: the pointer names a rule
      that `ground-rules.md` opens by that name, and the comment names a test file that
      exists and reads the constant.
    - Seven read Module 5: no file under `source/` names a `docs/mapping/mapping_…`
      document, step 18 names one mapping document beside the lineage, and the structure has
      `## How to run` and `## Record Type Check`.
    - Five read Module 4: the offer's order and the word each entry carries, no 👉 in the
      offer, "last resort" in the handling entry, and the three steps of the hierarchy under
      **Agent behavior** in order.
    - Negative controls run on every pass (INV-265): each close as it shipped, the order
      changed in `module-completion.md` (every close then fails), INV-141 put back in the
      retired list, either citation dropped, a reader left out of the list, a new reader not
      listed, the old pointer, a comment naming a test that does not read the constant, the
      dropped document put back, the structure without its section, the offer as it shipped,
      its entries swapped and a question added to it.
    - Negative control run once, in a throwaway clone of `59025e1` holding only the two test
      files: 21 of the 35 new tests fail (`FAILED (failures=21, errors=2)`), and 3 of the 5
      Module 4 tests fail (`FAILED (failures=3)`).
    - Prose is matched with whitespace collapsed (INV-346). Two reads are by line on purpose
      and say why: the register's index, and the headings inside the fenced structure.
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. Nothing here shows that a live guide runs Step 0 at a
    close, recommends free raw data before generated data, or writes a `## How to run`
    section. Verified on Linux only, with Python 3.12.3. The change is Markdown, one Python
    comment and tests that use `pathlib` and read UTF-8, with no branch on the platform and
    nothing specific to a programming language (INV-001).
- **Invariants.** The register is not edited here (INV-365). INV-140 and INV-141 are
  unchanged: this change corrects two citations of them, not their text. The change ships
  three hard-rule lines, two in the docstring of
  `tests/test_restatements_say_what_their_source_says.py` and one in the docstring of
  `tests/test_gate_options_have_handling_steps.py`. `since` does not report them, because
  `tests/` is not a rule home. The lines this change adds or edits under `source/` carry no ⛔
  and no bold MUST or NEVER. The three blocks below cover the three rules that govern what the
  guide does or says: the order of a module close, Module 4's data hierarchy and Module 5's
  one mapping document (INV-309). The other four corrections establish no new invariant. Each
  is a reference, not a rule: a citation and a list of retired ids that restate the register,
  a list of the marker's readers, a pointer at a ground rule and a comment naming a test.
  What each restates is owned by the place it names, and the new tests hold each one to that
  place under INV-003.

- **DEFERRED INVARIANT (resolved INV-439, registered by the maintainer 2026-11-18).** A module close that lists Module Completion's steps lists them in its order, Step 0 first. The rule already shipping, quoted:
    - ⛔ **A module close that lists the steps of Module Completion names its Step 0 first, then progress, recap and summary, in the order `module-completion.md` fixes.** — in `tests/test_restatements_say_what_their_source_says.py`
    - `source/skills/module-01-business-problem/phase2-document-confirm.md` — ⛔ the close lists Module Completion's Step 0 checks, the progress update, the recap section and the summary, in that order
    - `source/skills/module-02-sdk-setup/SKILL.md` — ⛔ the close lists Module Completion's Step 0 checks, the progress update, the recap section and the summary, in that order
    - `source/skills/module-03-system-verification/phase2-report-close.md` — ⛔ the close says to run Module Completion's Step 0 checks first, before its numbered item 1
    - `source/skills/module-03b-truthset-visualization/phase2-close.md` — ⛔ the close says to run Module Completion's Step 0 checks first, before its numbered item 1
    - `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md` — ⛔ the close lists Step 0's checks, the progress update, the recap section, the summary and the completion line, in that order

  Enforced by `tests/test_restatements_say_what_their_source_says.py`.

  **Why it is not an existing invariant:** INV-032 requires the end-of-module summary, INV-085
  the name-based recap section and INV-413 the fields Step 1 writes, and INV-413's dated note
  says Step 0 runs before Step 1's write. Each binds `module-completion.md` or one step of
  it. None says that a module close which restates the steps names all of them, or names them
  in that order. INV-300 binds a site that claims a rule is stated once, and a close claims
  nothing of the kind. So a close could again leave out Step 0, or put the summary before the
  recap, and contradict no registered wording. The maintainer may prefer a dated note on
  INV-413; that is a different act and is not drafted here.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — A module close that lists the steps of Module Completion MUST name its Step 0
  checks first, then updating progress, appending the module's recap section and presenting the
  end-of-module summary, in the order the opening of `module-completion.md` fixes. A close that
  names two or more of those steps MUST name all four. A close MAY instead point at the process
  and list no step. Entity Resolution Concepts runs the process step by step and departs from it
  on purpose, and is not bound by this. Observed (`production-readiness-audit-2026-11-17`,
  finding 20): two closes listed the steps without Step 0, one put the summary before the recap,
  and two numbered the steps 1 to 4 and left Step 0 out, while Step 0's filings run in every
  module. ⚠️ Limits: the enforcer reads `source/`, finds a close by the phrase "standard
  **Module Completion** process", reads it up to the module's transition question and takes the
  first mention of each step. It reads the order from the opening of `module-completion.md`. It
  **cannot** establish that a live guide runs Step 0 at a module close. Enforced by
  `tests/test_restatements_say_what_their_source_says.py`. (Source:
  `restated-rules-and-lists-in-shipped-text-have-drifted-from-their-source`, GitHub issue #45,
  2026-11-17.)

  **Amended at review, 2026-11-18:** the maintainer struck the sentence that listed the eight
  closes by name, so the rule states the property only.

- **DEFERRED INVARIANT (resolved INV-440, registered by the maintainer 2026-11-18).** Module 4 states one data hierarchy, and its three statements of it agree. The rule already shipping, quoted:
    - ⛔ **Module 4 states one data hierarchy: CORD first, then free raw data, then synthesized test data.** — in `tests/test_gate_options_have_handling_steps.py`
    - `source/skills/module-04-data-collection/SKILL.md` — ⛔ the secondary offer gives "Free raw data" first as the recommended choice and "Synthesized test data" second as the fallback, in one quote with no question

  Enforced by `tests/test_gate_options_have_handling_steps.py`.

  **Why it is not an existing invariant:** INV-284 requires a handling step for every option
  a pinned gate offers, and its enforcer already reads this offer's two entries. It does not
  say in what order the bootcamp recommends data. INV-197 requires a recommended resource's
  known limits to be stated wherever it is recommended. It does not rank one resource against
  another. The hierarchy itself is stated under **Agent behavior** and cites no invariant. So
  the offer could again give generated data beside the catalog as an equal choice, and
  contradict no registered wording.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — For a Bootcamper who has no data, has no bootcamp-generated scenario and did not choose option 5 of the provision question, Data collection MUST state one data hierarchy: CORD first, then free raw data from the free-data catalog, then synthesized test data. Its three statements of that order MUST agree. The secondary offer, made when CORD is declined, MUST give "Free raw data" first as the recommended choice and "Synthesized test data" second as the fallback when nothing in the catalog fits, as one offer in one turn with no 👉. The "Synthesized test data" entry under **Handling each answer** calls it the last resort. The hierarchy under **Agent behavior** lists the three in that order. The offer's two entry names MUST stay as they are, since the handling entries are keyed on them (INV-284). "Last resort" is not a judgment on `provenance: synthesized` from the Business Case Offer, nor on option 5 of the provision question. Observed (`production-readiness-audit-2026-11-17`, finding 21): the offer gave synthesized data beside free raw data with no order, while two other passages of the same file called it a last resort. ⚠️ Limits: the enforcer reads the three passages of `source/skills/module-04-data-collection/SKILL.md` and asserts what they state. It **cannot** establish what a live guide recommends. Enforced by `tests/test_gate_options_have_handling_steps.py`. (Source: `restated-rules-and-lists-in-shipped-text-have-drifted-from-their-source`, GitHub issue #45, 2026-11-17.)

- **DEFERRED INVARIANT (resolved INV-441, registered by the maintainer 2026-11-18).** Module 5 writes one per-source mapping document, and how to run the transformation is in it. The rule already shipping, quoted:
    - ⛔ **Module 5 writes one per-source mapping document, `docs/mapping/{source_name}_mapper.md`, and its structure has a `## How to run` section.** — in `tests/test_restatements_say_what_their_source_says.py`
    - `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md` — ⛔ step 18 names no mapping document but `_mapper.md` beside the transformation lineage, and the structure it gives has a `## How to run` section

  Enforced by `tests/test_restatements_say_what_their_source_says.py`.

  **Why it is not an existing invariant:** INV-177 requires source-qualified names for
  per-source artifacts and names the `{source_name}_` form of `_mapper.md` as the one to
  use. It does not say there is one mapping document per source. INV-335 and INV-336 govern
  the `## Record Type Check` section of `_mapper.md` and when Phase 2 reads it. They do not
  say what else the file holds. INV-042 and INV-043 require the transformation code and its
  output, not a record of how to run it. So a second per-source document could be written
  again, or `## How to run` dropped, and contradict no registered wording.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — Data Quality, Mapping, and Transformation MUST write one per-source mapping document, `docs/mapping/{source_name}_mapper.md`, and no file under `source/` may name a `docs/mapping/mapping_…` document. The structure step 18 gives for `_mapper.md` MUST have a `## How to run` section that names the transformation program, the shared program when one serves several sources, and the command that runs it on that source. The file stays per-source when the program is shared. The `## Record Type Check` section Phase 1 writes is kept as written (INV-335). `docs/mapping/transformation_lineage_[name].md` is a separate document and is not bound by this. A `docs/mapping/mapping_[name].md` left in a project by an earlier run is left alone: nothing deletes, migrates or reads it. Observed (`production-readiness-audit-2026-11-17`, finding 29): step 18 wrote two overlapping per-source documents, and only `_mapper.md` was read. ⚠️ Limits: the enforcer reads `source/` and the fenced structure in step 18. It **cannot** establish that a live guide writes the section, or what it writes there. Enforced by `tests/test_restatements_say_what_their_source_says.py`. (Source: `restated-rules-and-lists-in-shipped-text-have-drifted-from-their-source`, GitHub issue #45, 2026-11-17.)

- **Commit:** uncommitted

## selected-modules-is-kept-in-two-files-and-the-text-disagrees-on-which-is-read

- **Implemented:** 2026-11-17 (issue #44)
- **Files changed:** `source/skills/bootcamp-preparation/SKILL.md`,
  `source/skills/bootcamp-onboarding/module-completion.md`,
  `source/skills/module-00-entity-resolution-concepts/SKILL.md`,
  `source/skills/module-03-system-verification/phase2-report-close.md`,
  `source/skills/module-03b-truthset-visualization/phase2-close.md`,
  `.claude/skills/dry-run/scaffold_project.py`,
  `tests/test_selected_modules_is_kept_in_one_file.py` (new),
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it changes which of the bootcamp's own two state files holds the module selection, and what
  five steps say about that. None of that says anything about Senzing or about what the
  Senzing MCP server serves. No absence claim about the server is made, so INV-213's
  `owner-checked:` clause is not owed.
- **Summary:** The module selection, `selected_modules`, is now kept in one file,
  `config/bootcamp_preferences.yaml`. This is finding 14 of
  `production-readiness-audit-2026-11-17`.
  - **Bootcamp preparation.** Step 6 wrote the list twice: in its consolidated preferences
    write, and again into `config/bootcamp_progress.json`, where it said module completion and
    the journey map read it. The second write now sets `current_module` to the first content
    module and nothing else. Its paragraph says the selection is kept in the preferences file,
    which the consolidated write has already written and which module completion and the
    journey map read. The consolidated write, Step 0's rule for a saved selection and the line
    telling the Bootcamper to edit the preferences file are unchanged.
  - **The four readers.** Four steps set `current_module` to the next module in
    `selected_modules` inside a write to the progress file, and named no file for the list.
    Each now names `config/bootcamp_preferences.yaml` as the file it is read from: module
    completion's Step 1 and the closes of Entity Resolution Concepts, System verification and
    Truth Set visualization. Module completion's bullet keeps "next module in
    `selected_modules`" and "unconditionally", which
    `tests/test_module_completion_step1_lists_every_write.py` requires.
  - **The dry-run scaffold.** `PROGRESS` no longer holds a `selected_modules` key, so no mode
    writes one to the progress file. `PREFERENCES`, the mid-bootcamp fixture, gains the same
    eleven tokens in the same order. `SEEDED_PREFERENCES` is unchanged.
  - **Not changed.** The other mentions of `selected_modules` that name no file. A
    `selected_modules` key already in the progress file of a bootcamp in progress: nothing
    reads it and nothing removes it. What happens when the selection is edited so that
    `current_module` is no longer in the list. No hook, shipped script or bootcamper-facing
    text changes, and no script read the key.
  - **Every assistant.** The five passages sit outside every host marker, so every package
    gets the same text. `python3 -m tools.bootcamp_build check` passes.
  - **Tests.** `tests/test_selected_modules_is_kept_in_one_file.py` is new, with 23 tests.
    - Eight read Bootcamp preparation's Step 6. Its one write to the progress file sets
      `current_module`, points at the first content module and does not name the list, and
      its preferences write carries the list.
    - Eight read the readers. Each of the four recorded files, and any file under `source/`
      with such a step, names the preferences file beside the list in the same sentence. No
      item under `source/` names the list beside the progress file without that.
    - Seven build the scaffold in all three modes. No progress file carries the key, the mid
      preferences file carries the list in the order of Bootcamp preparation's own Core list
      (INV-246), and that list holds the module the progress fixture is on.
    - Negative controls run on every pass (INV-265): the paragraph as it shipped, the list put
      back into the progress write, a write with no `current_module`, each of the four sites
      with the progress file, another file or no file named, a site reworded so it is no
      longer found, a file named in another sentence or for another key, and a progress file
      holding the key.
    - Negative control run once, in a throwaway clone of `227b0ca` holding only the new test
      file: 11 of the 23 tests fail (`FAILED (failures=23)`).
    - Text is matched one list item or paragraph at a time with whitespace collapsed
      (INV-346).
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. Nothing here shows that a live guide reads the list from
    the preferences file. Verified on Linux only, with Python 3.12.3. The change is Markdown,
    one Python fixture and a test that uses `pathlib` and reads UTF-8, with no branch on the
    platform and nothing specific to a programming language (INV-001).
- **Invariants.** The register is not edited here (INV-365). INV-076 is unchanged: it does not
  say where the list is stored. The change ships two hard-rule lines, both in the docstring of
  `tests/test_selected_modules_is_kept_in_one_file.py`. `since` does not report them, because
  `tests/` is not a rule home. The lines this change adds under `source/` carry no ⛔ and no
  bold MUST or NEVER. The block below covers the rule (INV-309). It is one block because it has
  one subject: which file holds the module selection.

- **DEFERRED INVARIANT (resolved INV-442, registered by the maintainer 2026-11-18).** The module selection is kept in one file, and a step that reads it names that file. The rule already shipping, quoted:
    - ⛔ **`selected_modules` is kept in one file, `config/bootcamp_preferences.yaml`, and nothing writes it to `config/bootcamp_progress.json`.** — in `tests/test_selected_modules_is_kept_in_one_file.py`
    - ⛔ **A step that sets `current_module` to the next module in `selected_modules` names `config/bootcamp_preferences.yaml` as the file the list is read from.** — in `tests/test_selected_modules_is_kept_in_one_file.py`
    - `source/skills/bootcamp-preparation/SKILL.md` — ⛔ Step 6's write to the progress file sets `current_module` to the first content module and no other key, and says the selection is kept in the preferences file
    - `source/skills/bootcamp-onboarding/module-completion.md` — ⛔ Step 1's `current_module` bullet says to read the list from the preferences file
    - `source/skills/module-00-entity-resolution-concepts/SKILL.md` — ⛔ Step 2's progress write names the preferences file as where the list is read from
    - `source/skills/module-03-system-verification/phase2-report-close.md` — ⛔ the close's progress update names the preferences file as where the list is read from
    - `source/skills/module-03b-truthset-visualization/phase2-close.md` — ⛔ the close's progress update names the preferences file as where the list is read from

  Enforced by `tests/test_selected_modules_is_kept_in_one_file.py`.

  **Why it is not an existing invariant:** INV-076 says the Bootcamper chooses a path and
  which modules run. It does not say where the list is stored. INV-058 batches the
  administrative writes and asks for one consolidated preference write; it does not say which
  file holds which key, and the second copy was written under it. INV-133 says a preference
  saved in the preferences file is honored; it does not forbid a second copy elsewhere.
  INV-413 says module completion's Step 1 sets `current_module` to the next module in
  `selected_modules`; it does not say which file the list is read from. INV-029's dated note
  gives the journey map one row per `selected_modules` entry and names no file. So the
  progress copy could be written again, or a step could again read the list with no file
  named, and contradict no registered wording. The maintainer may prefer a dated note on
  INV-076 or INV-413; that is a different act and is not drafted here.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — The module selection, `selected_modules`, MUST be kept in one file,
  `config/bootcamp_preferences.yaml`. Bootcamp preparation writes it there in its consolidated
  preference write (INV-058), and the bootcamp MUST NOT write it to
  `config/bootcamp_progress.json`: Bootcamp preparation's write to the progress file sets
  `current_module` to the first content module and does not name the list. A step that sets
  `current_module` to the next module in `selected_modules` MUST name
  `config/bootcamp_preferences.yaml` as the file the list is read from. The dry-run scaffold
  MUST NOT write a `selected_modules` key to the progress file in any mode, and its mid-bootcamp
  preferences MUST carry the ordered list. A `selected_modules` key already in the progress file
  of a bootcamp begun before this rule is left in place and is never read. ⚠️ Limits: the
  enforcer reads `source/` and the scaffold, and takes the list and the preferences file to be
  tied when they are neighboring backticked names in one sentence. It **cannot** establish that
  a live guide reads the list from the preferences file. It does not check a mention of
  `selected_modules` that names no file and sets no `current_module`, and it does not say what
  happens when the selection is edited so that `current_module` is no longer in the list.
  Enforced by `tests/test_selected_modules_is_kept_in_one_file.py`. (Source:
  `selected-modules-is-kept-in-two-files-and-the-text-disagrees-on-which-is-read`, GitHub issue
  #44, 2026-11-17.)

  **Amended at review, 2026-11-18:** the maintainer struck the sentence that listed the four
  steps by name, so the rule states the property only.

- **Commit:** uncommitted

## install-pages-and-interface-lists-are-uneven-across-assistants

- **Implemented:** 2026-11-17 (issue #43)
- **Files changed:** `hosts/copilot/fragments/site-install.html`,
  `hosts/chatgpt/fragments/site-install.html`, `hosts/copilot/fragments/site-tips.html`,
  `hosts/chatgpt/fragments/site-tips.html`, `hosts/antigravity/fragments/site-tips.html`,
  `hosts/kiro/fragments/site-tips.html`, `hosts/copilot/host.json`,
  `tests/test_install_pages_cover_what_the_package_names.py` (new),
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it changes what four install pages say about an assistant's interfaces and about updating
  and uninstalling the bootcamp's package, and one name in a sentence about hooks. None of
  that says anything about Senzing or about what the Senzing MCP server serves. No absence
  claim about the server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** Each assistant's install page now names every interface its package names, and
  every page has one tip about updating and uninstalling. These are findings 13, 25 and 27 of
  `production-readiness-audit-2026-11-17`.
  - **Interfaces without steps.** The GitHub Copilot package names VS Code and the ChatGPT
    package names the Codex CLI, and neither page mentioned it. Each page now has one
    paragraph below its steps, with the id `vs-code` or `codex-cli`. It says the assistant also
    runs there, that the bootcamp has not been run there, and that the page has no verified
    install steps for it. Neither says the bootcamp supports the interface. The GitHub Copilot
    page's first paragraph, which says "Choose one path", also says the page has no steps for
    VS Code and links to that paragraph.
  - **Update and uninstall tips.** All five `site-tips.html` fragments now have one tip with
    the id `update-uninstall`, headed "Update or uninstall".
    - Kiro and ChatGPT gain it. It says the page has no verified steps to update or uninstall,
      and where to look, by the name the page's install steps already use: Kiro's **Powers**
      panel, and the **Plugins** panel of the Codex desktop app.
    - Antigravity's heading was "Update". Its two update commands and the sentence above them are
      unchanged. One sentence is added below them: those steps update the plugin, and the page
      has no verified steps to uninstall it.
    - Claude's tip is unchanged. Copilot's changes by the app's name only.
  - **The Copilot name.** "the Copilot app" is now "the GitHub Copilot app" in `hooks.note` of
    `hosts/copilot/host.json` and in the Copilot tip. The package's own naming table
    (`hosts/copilot/fragments/interface-naming.md`) requires that name.
  - **What a build changes.** Compared by building `6fe4627` and this change into two
    directories: the install pages for GitHub Copilot, ChatGPT, Antigravity and Kiro differ, and so
    does one file in one package, `skills/bootcamp-onboarding/host-rules.md` in the GitHub
    Copilot package, by the one sentence. Nothing else differs. The Claude page, the Claude
    package and the other three packages are the same byte for byte, and no file under
    `hosts/claude/` is changed.
  - **No naming table is changed**, and no step is written from an assistant vendor's
    documentation.
  - **Tests.** `tests/test_install_pages_cover_what_the_package_names.py` is new, with 15
    tests. It takes the assistants from the build's own list (INV-246) and builds the install
    pages from the current files.
    - Five tests read each assistant's naming table and look for every name in its "Say"
      column, without the leading article, in the visible text of that assistant's built page.
      Text in the page's head, in a script and in a tag's attributes is not visible text. They
      fail when a table yields no name, and they hold the names the five tables give today.
    - Three tests hold the two paragraphs: each names its interface, says the bootcamp has not
      been run there, says the page has no verified install steps, and does not use the word
      "support".
    - Three tests read all five tips fragments: one tip with the id, the heading "Update or
      uninstall", and both "update" and "uninstall" in the tip's text below the heading. They
      also require the id exactly once on each built page.
    - Four tests hold the Copilot name: no file under `hosts/copilot/`, no file in the built
      GitHub Copilot package and not the built GitHub Copilot page has "Copilot app" without
      "GitHub " in front of it. They fail when no file names the app at all.
    - Negative controls run on every pass (INV-265): each name taken off its real page is
      reported missing; a name present only in the head, a script or an attribute is reported
      missing; a tip that is missing, has another heading or speaks of only one of the two is
      reported, on fixtures and on each real fragment; the two sentences this change corrects
      are reported, and the full name is not, also when it wraps over two lines.
    - Negative control run once, in a throwaway clone of `6fe4627` holding only the new test
      file: 9 of the 15 tests fail (`FAILED (failures=21)`).
    - Text is matched with whitespace collapsed (INV-346).
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. The pages now say what they do not cover; nothing here
    shows that a step they do give works. Antigravity's update steps have no recorded run, as the
    issue records, and the page's generated preview note already says its steps follow the
    documentation. Verified on Linux only, with Python 3.12.3. The change is HTML, one JSON
    string and a test that uses `pathlib` and reads UTF-8, with no branch on the platform
    (INV-001).
  - **Found and not changed, as out of scope.** Two drafts for the maintainer, neither filed.
    1. **Not filed.** *The Claude install page says the bootcamp supports two interfaces no
       recorded run covers.* `hosts/claude/fragments/site-install.html` says of the Claude web
       app and the Claude IDE extensions: "The bootcamp supports those." Both records in
       `hosts/claude/checks.json` name Claude Code 2.1.325, started with `--plugin-dir`. The
       issue's goal is that a page claims nothing no recorded run backs, and its scope leaves
       Claude's page out. The question for the maintainer is whether that sentence should
       become the statement the other two pages now make.
    2. **Not filed.** *The update and uninstall commands on the Claude and GitHub Copilot
       pages have no recorded run.* No record in either assistant's `checks.json` mentions an
       update, an uninstall or the removal of a marketplace. The tips give the commands
       without a qualifier, while the Kiro and ChatGPT tips now say they have no verified
       steps. The question is whether those commands should be run and recorded, or the tips
       should say they follow the documentation.
- **Invariants.** The register is not edited here (INV-365). The change ships four hard-rule
  lines, all in the docstring of `tests/test_install_pages_cover_what_the_package_names.py`.
  `since` does not report them, because `tests/` is not a rule home. The three blocks below
  cover them (INV-309). They are three blocks because they have three subjects: which
  interfaces a page names, the update and uninstall tip, and one assistant's name for its
  desktop application. The lines this change adds under `hosts/` carry no ⛔ and no bold MUST
  or NEVER.

- **DEFERRED INVARIANT (resolved INV-443, registered by the maintainer 2026-11-18).** An install page names every interface its package names, and says so where it has no steps for one. The rule already shipping, quoted:
    - ⛔ **An install page names every interface its assistant's package names.** — in `tests/test_install_pages_cover_what_the_package_names.py`
    - ⛔ **An install page that has no steps for an interface says the bootcamp has not been run there and that the page has no verified install steps for it.** — in `tests/test_install_pages_cover_what_the_package_names.py`

  Enforced by `tests/test_install_pages_cover_what_the_package_names.py`.

  **Why it is not an existing invariant:** INV-158 says which names the bootcamp uses for
  Claude's interfaces and that the install documents cover the two primary ones. It says
  nothing of another assistant, and nothing of an interface a package names and its page
  leaves out. INV-003 says the bootcamp is consistent, coherent and complete, and names no
  site. INV-428 and INV-429 say what an install page may say about a model and an effort.
  None of them says that a page and its package's naming table name the same interfaces, so
  a table could again gain an interface the page never mentions and contradict no registered
  wording.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — Each assistant's built install page MUST name, in text a reader sees, every
  interface in the "Say" column of that assistant's naming table
  (`hosts/<assistant>/fragments/interface-naming.md`), by the name the table gives without its
  leading article. Where the page gives no install steps for an interface it names, it MUST say
  that the bootcamp has not been run in that interface and that the page has no verified install
  steps for it, and MUST NOT say the bootcamp supports it. An interface is added to a table and
  to its page in the same change; the page moves to the table, and an interface is not taken out
  of a table to make a page pass. ⚠️ Limits: the enforcer finds a name on the page, and holds
  the statement by name for VS Code on the GitHub Copilot page and the Codex CLI on the ChatGPT
  page. It **cannot** tell steps from a disclaimer for any other interface, and it cannot
  establish that steps a page gives were ever followed: only a record in
  `hosts/<assistant>/checks.json` shows that. The Claude page's statement about the Claude web
  app and the Claude IDE extensions predates this rule and is not held to its second sentence.
  Enforced by `tests/test_install_pages_cover_what_the_package_names.py`, which builds every
  assistant's page and reads the tables as they are. (Source:
  `install-pages-and-interface-lists-are-uneven-across-assistants`, GitHub issue #43,
  2026-11-17.)

  **Amended at review, 2026-11-18:** the maintainer struck the dated sentence that listed the two
  interfaces with no steps; the Limits now names them, since that is what the test checks.

- **DEFERRED INVARIANT (resolved INV-444, registered by the maintainer 2026-11-18).** Every install page has one tip about updating and uninstalling, under one id. The rule already shipping, quoted:
    - ⛔ **Every install page has one tip with the id `update-uninstall`, headed "Update or uninstall", whose text speaks of both updating and uninstalling.** — in `tests/test_install_pages_cover_what_the_package_names.py`

  Enforced by `tests/test_install_pages_cover_what_the_package_names.py`.

  **Why it is not an existing invariant:** INV-158 requires install documents for Claude and
  says nothing of updating or uninstalling. INV-003 names no site. INV-428 and INV-429 govern
  the model and the effort on an install page. None of them says that a page tells a
  bootcamper how to update or remove what it told them to install, so a new assistant's page
  could again say nothing and contradict no registered wording.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — Each assistant's tips fragment (`hosts/<assistant>/fragments/site-tips.html`) MUST hold exactly one tip with the id `update-uninstall`, headed "Update or uninstall", and the tip's text below the heading MUST speak of both updating and uninstalling. For each of the two the tip gives the steps, or says the page has no verified steps for it and names where in the assistant to look, by a name the page's install steps already use. A tip MUST NOT give steps written from an assistant vendor's documentation as though they had been followed. The id is the same on every page and MUST NOT change, because other text links to `#update-uninstall`. ⚠️ Limits: the enforcer finds the tip, its heading and the two words. It **cannot** establish that steps a tip gives work or were ever run; on 2026-11-17 no record in any `hosts/<assistant>/checks.json` covers an update or an uninstall. Enforced by `tests/test_install_pages_cover_what_the_package_names.py`, which reads all five fragments and requires the id exactly once on each built page. (Source: `install-pages-and-interface-lists-are-uneven-across-assistants`, GitHub issue #43, 2026-11-17.)

  **Amended at review, 2026-11-18:** the maintainer struck the dated sentence saying no
  `checks.json` record covered an update or an uninstall.

- **DEFERRED INVARIANT (resolved INV-445, registered by the maintainer 2026-11-18).** Text for GitHub Copilot uses the name its own naming table gives the desktop application. The rule already shipping, quoted:
    - ⛔ **Text written for GitHub Copilot calls its desktop application "the GitHub Copilot app".** — in `tests/test_install_pages_cover_what_the_package_names.py`

  Enforced by `tests/test_install_pages_cover_what_the_package_names.py`.

  **Why it is not an existing invariant:** INV-158 fixes the names of Claude's four
  interfaces and retires one Claude name. It names no other assistant's interface. The
  naming table in `hosts/copilot/fragments/interface-naming.md` states the name and ships in
  the package, but no registered wording holds the package's own text to it, and two
  sentences under `hosts/copilot/` used the short name. The maintainer may prefer a dated
  note on INV-158 that extends it to each assistant's table; that is a different act and is
  not drafted here.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — Text written for GitHub Copilot MUST call its desktop application "the GitHub Copilot app", the name its naming table (`hosts/copilot/fragments/interface-naming.md`) gives, and MUST NOT shorten it to "the Copilot app". This holds in every file under `hosts/copilot/`, in the built GitHub Copilot package and on its built install page. "The Copilot CLI" is the table's own name for the terminal interface and is not affected. ⚠️ Limits: the enforcer reports the words "Copilot app" with no "GitHub " in front of them, on text with whitespace collapsed. It does not check any other name in the table, and it reads no other assistant's text. Enforced by `tests/test_install_pages_cover_what_the_package_names.py`. (Source: `install-pages-and-interface-lists-are-uneven-across-assistants`, GitHub issue #43, 2026-11-17.)

- **Commit:** uncommitted

## hook-matchers-the-kiro-hooks-disclosure-and-a-catalog-category-each-take-one-source

- **Implemented:** 2026-11-17 (issue #34)
- **Files changed:** `tools/bootcamp_build/emit.py`,
  `hosts/kiro/files/skills/bootcamp-onboarding/scripts/install_hooks.py`,
  `hosts/kiro/files/skills/bootcamp-hooks-setup/SKILL.md`,
  `tests/test_bootcamp_build_emit.py`, `tests/test_bootcamp_build_hosts.py`,
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it changes which of an assistant's tool names a hook is limited to, what one skill tells the
  bootcamper about five hook files, and where a catalog entry takes its category. None of
  that says anything about Senzing or about what the Senzing MCP server serves. No absence
  claim about the server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** Three things in host configuration had two sources each, and the two disagreed.
  Each now has one. These are findings 17, 18 and 26 of
  `production-readiness-audit-2026-11-17`.
  - **Matchers.** On an assistant whose hooks go through the hook adapter and are limited to
    named tools, a matcher now holds every name `options.adapter.tool_categories` maps to a
    category the hook covers, in the map's order. Two places build one and both changed.
    `adapter_tool_names()` in `tools/bootcamp_build/emit.py` builds it for a package that
    carries a hook file (ChatGPT). `matcher()` in the Kiro installer builds it when the hooks
    are installed, from the copy of the map the build already writes into
    `bootcamp_host.json`. Neither reads `hooks.tools` any more.
  - **A patch tool.** A name the map calls `patch` joins the matcher of every hook that covers
    `write` or `edit`, because the adapter turns a patch into write and edit calls. A hook
    that covers only `shell` does not get it.
  - **The four matchers, read from a build of this change.** They are the ones the issue
    lists.

    - ChatGPT `PreToolUse`: `apply_patch|Write|Edit|Bash|shell`. It was `Write|Edit|Bash`.
    - ChatGPT `PostToolUse`: `Bash|shell`. It was `Bash`.
    - Kiro `PreToolUse`: `fs_write|write|str_replace|fs_append|execute_bash|shell`. It was
      `fs_write|str_replace|fs_append|execute_bash`.
    - Kiro `PostToolUse`: `execute_bash|shell`. It was `execute_bash`.

    The Kiro matchers are what the built installer prints for `plan` in a scratch workspace.
  - **What stays as it was.** `hooks.tools` stays in every profile and `host_tools` stays in
    `bootcamp_host.json`, as the issue decides. An assistant with no adapter (Claude) still
    builds its matcher from `hooks.tools`. An assistant whose profile sets `"matchers": false`
    (Copilot, Antigravity) still has none. No name was removed from an adapter map.
  - **A value the profile cannot supply.** When a hook covers a category the adapter map gives
    no tool, the build stops with a `BuildError` that names the assistant and
    `options.adapter.tool_categories`. The Kiro package carries no hook file, so its matchers
    are first built at install time, when nothing can stop a build. `_emit_host_file()`
    therefore makes the same check while it writes `bootcamp_host.json`. A `codex` catalog
    whose profile has no category stops the build the same way, naming
    `options.manifest.interface.category`. Neither case exists today.
  - **The Kiro disclosure.** "What to tell the bootcamper" in
    `hosts/kiro/files/skills/bootcamp-hooks-setup/SKILL.md` had two summary bullets that
    covered three of the five hooks. It now has one bullet for each hook file the installer
    writes. Each begins with the file name as the installer prints it, then says when the
    hook runs and what it does. "Say this much, and no more", the bullet on what is written
    into `.kiro/hooks/` and the bullet that every hook does nothing outside a bootcamp project
    are unchanged.
  - **What each bullet was written from.** The scripts each hook runs, as the built
    `bootcamp_host.json` lists them, and each script's own code. The session-start bullet
    names both files that hook writes and its container report. The prompt-submit bullet
    covers all four of its scripts. The post-tool-use bullet names the file it writes,
    `config/steer_observations.json`. The stop bullet says the hook changes nothing on Kiro.
    That was run, not only read: in a scratch bootcamp project, the built `stop-nudge.py`
    printed its block for a turn that ended without a question, and the built adapter, given
    the same payload for `stop`, printed nothing and exited 0.
  - **The category.** `write_catalogs()` takes the `codex` catalog's category from
    `options.manifest.interface.category`, the key the manifest already takes it from. No
    category literal is left in `emit.py`. The built `.agents/plugins/marketplace.json` now
    says "Developer Tools", as the built `.codex-plugin/plugin.json` does. It said
    "Productivity".
  - **Three assistants' packages are unchanged.** A build of `d987dc9` and a build of this
    change were compared with `diff -r`. The Claude, Copilot and Antigravity packages are
    identical, and so are the two other catalogs, the site and the public pages. Four files
    differ: the ChatGPT hook file, the ChatGPT catalog, and in the Kiro package the
    disclosure and the installer.
  - **Tests.** `tests/test_bootcamp_build_hosts.py` goes from 14 tests to 18, and
    `tests/test_bootcamp_build_emit.py` from 24 to 32.
    - Four tests read the real profiles and the five built packages. One takes each matcher
      from the built ChatGPT hook file and from the files the built Kiro installer writes into
      a scratch workspace, and requires exactly the names the assistant's adapter map gives
      the hook's categories. It takes the assistants from the profiles (INV-246), and fails
      when it read none of them or when a package has neither a hook file nor an installer
      (INV-265). One runs the installer and requires one bullet in the disclosure for each
      file it wrote, each file name as the installer printed it, and no bullet for a file it
      did not write. One compares the built catalog's category and the built manifest's with
      the profile key.
    - Negative controls run on every pass. The matcher check reports a matcher with any one
      mapped name taken out, a name the map does not give, and a name given twice. The
      disclosure check reports a bullet taken away, a hook file added, and a bullet for a file
      that is not written.
    - Eight tests build a miniature repository. An adapter map whose names differ from
      `hooks.tools` shows which of the two a matcher was built from. A patch tool is matched
      for a write or an edit and not for a shell command alone. An assistant with no adapter
      keeps its `hooks.tools` names, and one with no matchers keeps none. A category the map
      cannot name stops the build, for a package with a hook file and for one without. A
      catalog takes whatever category the profile gives, and a profile with none stops the
      build.
    - Negative control run once, on an export of `d987dc9` holding only the two changed test
      files: 9 of the 12 new tests fail (`FAILED (failures=15)`). The three that pass hold
      before and after the change: the matcher check's own control, an assistant with no
      adapter keeps its `hooks.tools` names, and an assistant with no matchers keeps none.
    - The disclosure check matches the file name that opens a bullet. It does not read whether
      a bullet's description is complete or true. That stays a reviewer's call.
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. The change makes each profile agree with itself. It does
    not show that `apply_patch`, `shell`, `write` or any other name in an adapter map is a
    tool name the assistant really sends, and those names stay recorded as not checked.
    Whether Codex accepts "Developer Tools" as a catalog category was not checked either; the
    manifest already ships that value. Verified on Linux only, with Python 3.12.3. The new
    code is standard library only and has no branch on the platform (INV-001).
  - **Compatibility.** A Kiro workspace with hooks already installed keeps the old matchers
    until `install` runs again, which overwrites the files. On ChatGPT the write gate and the
    failed-run check now also run for `apply_patch` and `shell`.
  - **Found and not changed, as out of scope. Each is drafted here and not filed.**
    1. **Not filed.** *The Kiro installer writes a stop hook whose result the adapter always
       discards.* On Kiro the adapter's result dialect is `text`, in which a stop cannot be
       held and no context is written for a stop. `stop-nudge.py` only ever asks for a hold.
       So `senzing-bootcamp-stop.json` runs two Python processes at the end of every turn and
       can change nothing, as the run above shows. The profile already lists `stop` as
       advisory. The question for the maintainer is whether the installer should write that
       file at all. The disclosure now says what it does.
    2. **Not filed.** *A failing check in `tests/test_bootcamp_build_hosts.py` is reported
       with generator errors beside it.* The file's `each()` helper yields inside
       `self.subTest`. When an assertion in the loop body fails, the generator is closed at
       that `yield` and the runner also prints `RuntimeError: generator ignored GeneratorExit`
       and `AttributeError` lines. Seen while running the new tests on `d987dc9`. The four new
       tests open `subTest` in the test body and report only their own failure; the eleven
       older loops still use the helper.
- **Invariants.** The register is not edited here (INV-365). The change ships two hard-rule
  lines, both in the docstring of `tests/test_bootcamp_build_hosts.py`. `since` does not
  report them, because `tests/` is not a rule home. The two blocks below cover them (INV-309).
  They are two blocks because they have two subjects: which tools a hook runs for, and what a
  bootcamper is told before agreeing to an install. No rule is drafted for the catalog
  category: it is one value read from one profile key, held by a test. The lines this change
  adds under `hosts/` and `tools/bootcamp_build/` carry no ⛔ and no bold MUST or NEVER.

- **DEFERRED INVARIANT (resolved INV-446, registered by the maintainer 2026-11-18).** A hook's matcher is derived from the adapter's own map of the assistant's tools. The rule already shipping, quoted:
    - ⛔ **On an assistant whose hooks go through the hook adapter, a hook's matcher names exactly the tools the adapter's map gives the categories the hook covers.** — in `tests/test_bootcamp_build_hosts.py`

  Enforced by `tests/test_bootcamp_build_hosts.py`.

  **Why it is not an existing invariant:** INV-003 says the bootcamp is consistent, coherent
  and complete, and names no site. INV-200 and INV-109 say what the write gate blocks, and
  not for which of an assistant's tools the gate is run. INV-052 says how a hook is invoked.
  INV-300 is about a rule that shipped guidance says is owned by one place. None of them says
  that a matcher and the adapter's map name the same tools, so a matcher could again leave out
  a tool the adapter would gate and contradict no registered wording.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — On an assistant whose hooks go through the hook adapter (`options.adapter` in `hosts/<assistant>/host.json`) and are limited to named tools (`hooks.matchers` is not `false`), each hook's matcher MUST name exactly the tools `options.adapter.tool_categories` maps to a category the hook covers, and no other name. A tool the map calls `patch` MUST be in the matcher of every hook that covers `write` or `edit`, because the adapter turns a patch into write and edit calls. Both places that build a matcher MUST derive it from that map and not from `hooks.tools`: the build, for a package that carries a hook file, and the package's hook installer, for a package that carries an installer instead, reading the copy of the map the build writes into `bootcamp_host.json`. When a hook covers a category for which the map gives no tool, the build MUST fail with an error that names the assistant and the key, for both kinds of package. An assistant with no adapter builds its matcher from `hooks.tools`, and an assistant whose profile sets `"matchers": false` has none; this rule changes neither. ⚠️ Limits: the rule makes a profile agree with itself. It does not establish that a name in the map is a tool name the assistant really sends; on 2026-11-17 no recorded run had checked that for any assistant. Enforced by `tests/test_bootcamp_build_hosts.py`, which reads the real profiles, the built hook file and the files the built installer writes, and by `tests/test_bootcamp_build_emit.py` on a miniature repository. (Source: `hook-matchers-the-kiro-hooks-disclosure-and-a-catalog-category-each-take-one-source`, GitHub issue #34, 2026-11-17.)

  **Amended at review, 2026-11-18:** the maintainer struck the dated clause saying no recorded
  run had checked the map's names for any assistant.

- **DEFERRED INVARIANT (resolved INV-447, registered by the maintainer 2026-11-18).** A package that installs its hooks tells the bootcamper about every hook file before asking. The rule already shipping, quoted:
    - ⛔ **A package that installs its hooks tells the bootcamper about every hook file it writes, in one bullet for each.** — in `tests/test_bootcamp_build_hosts.py`

  Enforced by `tests/test_bootcamp_build_hosts.py`.

  **Why it is not an existing invariant:** INV-211 says a consent disclosure is placed before
  its 👉 question, and not what the disclosure has to cover. INV-200 says where the bootcamp
  writes files, and not what a bootcamper is told before hook files are written into their
  project. INV-003 names no site. None of them says that the disclosure covers every hook the
  install adds, so it could again describe three of five and contradict no registered wording.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — Where an assistant's package installs the bootcamp's hooks into the bootcamper's project (on 2026-11-17 only the Kiro package, through `install_hooks.py`), the skill that asks for consent MUST tell the bootcamper about every hook file the installer writes, before it asks. Its "What to tell the bootcamper" list MUST hold exactly one bullet for each hook file the installer writes and no bullet for a file it does not write. Each bullet MUST begin with the hook file's name as the installer prints it, and then say in plain words when the hook runs and everything it does, including the files it writes and a hook whose result the assistant cannot act on. A change that adds, removes or renames a hook file, or changes what a hook's scripts do, MUST change the list in the same change. ⚠️ Limits: the enforcer matches the file name that opens each bullet; whether a bullet's description is complete and true is a reviewer's call. Enforced by `tests/test_bootcamp_build_hosts.py`, which runs the built installer in a scratch workspace and compares the files it writes with the bullets. (Source: `hook-matchers-the-kiro-hooks-disclosure-and-a-catalog-category-each-take-one-source`, GitHub issue #34, 2026-11-17.)

  **Amended at review, 2026-11-18:** the maintainer struck the dated parenthesis naming the
  one package that installs its hooks.

- **Commit:** uncommitted

## inv-427-is-written-for-every-file-the-guide-reads-and-ships-at-one-site

- **Implemented:** 2026-11-17 (issue #39)
- **Files changed:** `tools/bootcamp_build/emit.py`, `tools/bootcamp_build/validate.py`,
  `tests/test_ground_rules_are_read_to_the_end.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it adds one instruction about reading a file to its end to the built copy of each long
  Markdown file, and a number of characters that decides which files are long. Neither says
  anything about Senzing or about what the Senzing MCP server serves. No absence claim about
  the server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** The build now puts one read-to-the-end instruction at the top of every Markdown
  file over 30,000 characters, in every assistant's package. This is finding 5 of
  `production-readiness-audit-2026-11-17`. Until now the instruction shipped at one site, the
  onboarding step that names the ground rules.
  - **The instruction.** `READ_TO_THE_END_NOTE` in `tools/bootcamp_build/emit.py` is the one
    text. It says to read the file to its last line, that a read that reports it was cut short
    or truncated has not read it, to continue from where it stopped in as many reads as it
    takes, and to do so before acting on anything the file says. It cites INV-427 on its ⛔
    line and names no assistant. It is the same three lines in every package and every file.
  - **The cut.** `READ_CUT_CHARACTERS = 30_000`, in the same file, is the one definition. The
    build reads it and the test imports it. A file of 30,000 characters or fewer gets no
    instruction.
  - **What is measured.** `_add_read_to_the_end_notes()` runs last in `build_host()`, after the
    step that appends a skill's location and the step that writes `host-rules.md`. So the size
    is the file's size in characters as the package ships it, before the instruction is added,
    and each package is judged on its own files.
  - **Where it goes.** After the frontmatter where the file has one, otherwise first in the
    file. The instruction and one blank line go in front of the first line that is not blank,
    and nothing else in the file changes. A `SKILL.md` over the cut still starts with its
    frontmatter, and `tools.bootcamp_build check` still reports 0 skill frontmatter problems.
  - **The docs directory.** The build leaves every file under the package's docs directory
    alone. It reads the directory from the assistant's own layout: `docs/` in four packages
    and `skills/bootcamp-onboarding/docs/` in the Kiro package. The example recap there is
    52,069 characters and carries no instruction.
  - **Counted on 2026-11-17, at `834a961` plus this change.** Each of the five packages holds
    19 Markdown files over the cut. 18 carry the instruction: the ground rules, 13 phase and
    reference files, and four `SKILL.md` files (`bootcamp-preparation`, `graduation`,
    `module-02-sdk-setup`, `module-04-data-collection`). The 19th is the example recap. That is
    90 files in all.
  - **The issue's sizes are from an older commit.** It gives
    `skills/bootcamp-preparation/SKILL.md` as 30,708 characters in the Claude package and
    31,746 in the Kiro package, and `module-06-data-processing/phaseC-multi-source.md` as
    29,621. They are 30,659, 31,697 and 29,444 today. Each is on the same side of the cut as
    the issue says, so `phaseC-multi-source.md` gets no instruction.
  - **`source/` is unchanged.** No file under `source/` or `hosts/` carries the instruction, and
    a test holds that. The onboarding step keeps its own sentence and "before the first
    reply". The eleven "Follow … throughout" lines are not reworded.
  - **One regular expression moved.** `FRONTMATTER_RE` moves from `validate.py` to `emit.py`,
    and `validate.py` imports it. `validate.py` already imports from `emit.py`, so defining it
    in `emit.py` keeps one copy and no import cycle.
  - **Tests.** `tests/test_ground_rules_are_read_to_the_end.py` goes from 3 tests to 30. Its
    three existing tests are unchanged and pass.
    - Nine tests read all five built packages, taking the assistants from the build's own list
      (INV-246). They find every Markdown file over the cut outside the docs directory and
      require the instruction as its first body text. They fail when a package yields no file
      over the cut, and they require the ground rules and at least one `SKILL.md` among the
      files found (INV-265). They also hold that the text is the same in every file, that each
      file carries it once, that a file at or under the cut carries none, and that no file in
      the docs directory carries it.
    - Four tests read the instruction itself: it says every part, it fails with any part
      removed, it names no assistant by id, name, product or any profile's foreign term, and
      no file under `source/` or `hosts/` carries it.
    - Six tests build a miniature repository: one character over the cut gets the instruction
      and the cut itself does not; a file with frontmatter gets it after the frontmatter; one
      source file is over the cut in one package and exactly at it in the other; a file that
      grows gets it and one that shrinks loses it; the docs directory is left alone under
      either layout; a long script is left alone.
    - Eight negative controls run on every pass. The check reports a long file without the
      instruction, a real ground-rules file with the instruction taken out (in each package),
      a skill with frontmatter and no instruction, an instruction placed below the heading,
      and an instruction with a part missing. It reports nothing for a file at the cut or in
      the docs directory, and a second check reports an instruction on a file under the cut.
    - Negative control run once, in a throwaway clone of `834a961` holding this change with
      the one call to `_add_read_to_the_end_notes()` removed: 10 of the 30 tests fail
      (`FAILED (failures=197)`).
    - The instruction is compared with the build's text, line wraps included, because the
      build writes it. What it says is checked with whitespace collapsed (INV-346).
  - **Not observed.** No run on a real assistant was made, so no record is added to any
    `hosts/<assistant>/checks.json`. The test shows that each package carries the instruction.
    It does not show that an assistant reads on when told to. Verified on Linux only, with
    Python 3.12.3. The new build code is standard library only, measures decoded text and has
    no branch on the platform (INV-001). A checkout that converts line endings to CRLF would
    count each carriage return; the build already needs LF there, because it requires a
    command to start with `---` and a line feed.
  - **Found and not changed, as out of scope.** Two cases the issue does not decide, neither of
    which occurs today. The build would add the instruction to a Markdown file over the cut
    under a `vendor/` directory, which it otherwise copies byte for byte; no package holds
    one. And a command over the cut, built as a skill, would gain two lines that
    `test_a_command_turned_into_a_skill_keeps_its_instructions` in
    `tests/test_bootcamp_build_hosts.py` does not expect; the largest command is 2,352 bytes.
- **Invariants.** Establishes no new invariant (INV-309), and proposes a change to one in
  force. The register is not edited here (INV-365). The change adds one hard-rule line, the
  instruction's ⛔ line in `tools/bootcamp_build/emit.py`, and it cites INV-427 on that line:
  `conformance.py since --since-last-audit` reports it outside the corpus, cited. INV-427 as
  registered says "before its first reply" and its enforcer checked one step, so the block
  below drafts the dated note the issue asks for. Until the maintainer applies it, the
  register's wording is narrower than what the packages carry.

- **PROPOSED AMENDMENT to INV-427 — applied 2026-11-18 by the maintainer.**
    - ⛔ **(INV-427) Read this file to its last line.** — in `tools/bootcamp_build/emit.py`

  INV-427's first clause covers every file the bootcamp tells the guide to read before acting.
  Its last clause says "before its first reply", and its enforcer checked only the onboarding
  step that names the ground rules. So the rule can be read as binding the first turn alone,
  while each package holds 17 more files of instructions over the size at which the observed
  read was cut. Since #39 the build states the rule at the top of each of them, and
  `tests/test_ground_rules_are_read_to_the_end.py`, the enforcer the invariant names, checks
  every built package. Without the note below the register says less than its enforcer holds:
  a later change could take the instruction off a phase file, or raise the cut, and
  contradict no registered wording.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-427** — (⚠️ **Dated note, 2026-11-17 (#39): the rule covers every long file of instructions in every assistant's package, and the build states it at the top of each; the rule above is unchanged.** The rule is not about the ground rules alone, nor about the first turn alone. Every Markdown file of instructions over the cut, in every assistant's package, MUST carry the read-to-the-end instruction as its first body text: after the frontmatter where the file has one, otherwise first in the file. The cut is 30,000 characters, the size at which the read observed above was cut. It is measured on the file as built for that package, before the instruction is added, and a file of 30,000 characters or fewer carries none. The build adds the instruction: `READ_TO_THE_END_NOTE` in `tools/bootcamp_build/emit.py` is its one text and `READ_CUT_CHARACTERS` there is the one definition of the cut. No file under `source/` carries it by hand, so a file that grows past the cut gets it at the next build. The instruction MUST be the same text in every package and every file, MUST name no assistant, and MUST say all of: read the file to its last line; a read that reports it was cut short or truncated has not read the file; continue from where it stopped, in as many reads as it takes; do so before acting on anything the file says. Where the rule above says "before its first reply", read, for a file the guide reads after the first turn: before acting on anything the file says. The onboarding step that names the ground rules keeps "before the first reply", which is right for the first turn. A file under the package's docs directory is not a file of instructions and carries none: the example recap there is a model of the bootcamper's own recap and ships as a pair with a PDF. Observed (`production-readiness-audit-2026-11-17`, finding 5): the instruction shipped at one site while each package held 17 other files of instructions over the cut, four of them `SKILL.md` files that are loaded with no hand-over sentence. Enforced by `tests/test_ground_rules_are_read_to_the_end.py`, which reads the cut from the build and reads every built package; it **cannot** establish that a live turn obeys the instruction, and no run on a real assistant was made for #39.)

- **Commit:** uncommitted

## shared-text-names-one-assistants-files-ids-and-mechanisms-in-other-packages

- **Implemented:** 2026-11-17 (issue #30)
- **Files changed:** `hosts/claude/host.json`, `hosts/copilot/host.json`,
  `hosts/kiro/host.json`, `hosts/chatgpt/host.json`, `hosts/antigravity/host.json`,
  `source/skills/bootcamp-onboarding/onboarding-flow.md`,
  `source/skills/bootcamp-onboarding/feedback.md`, `source/skills/graduation/SKILL.md`,
  `source/skills/module-03b-truthset-visualization/visualization-api-reference.md`,
  `source/scripts/failed_run.py`, `source/scripts/feedback-capture.py`,
  `source/scripts/package_bootcamp.py`, `tools/bootcamp_build/validate.py`,
  `tools/bootcamp_build/emit.py`, `README.md`,
  `tests/test_shared_text_holds_in_every_package.py` (new),
  `tests/test_bootcamp_build_emit.py`, `tests/test_scripts_report_the_built_version.py`,
  `tests/test_viz_server_process_handle.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it changes which of the package's own files a message names, the wording of four passages
  about the package and the guide, one host value, and the letter case the build's check
  matches. The MCP failure message keeps the address `https://mcp.senzing.com/mcp` as it was,
  and a test now compares it with the address the package's own MCP file registers, which is
  a fact about the package and not about what the server serves. No absence claim about the
  Senzing MCP server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** Six passages that were true in one assistant's package and shipped in all five
  now hold in each, and `tools.bootcamp_build check` reports another assistant's name in any
  letter case. These are findings 7, 8, 12, 16, 19 and 24 of
  `production-readiness-audit-2026-11-17`. #26, #27, #28, #29 and #31 merged first and touched
  nearby text. Each of the six was read at `2442646` before it was changed, and **none was
  already corrected**: all six still read as the issue quotes them.
  - **1. The MCP file.** The MCP failure message in `onboarding-flow.md` said the server
    "ships with this plugin's .mcp.json" in every package. The Copilot and Kiro packages ship
    `mcp.json` and the Antigravity package `mcp_config.json`. Every `hosts/*/host.json` now carries
    `mcp_file`, and the message takes the name from it. The build still writes each file under
    the name its emitter holds; a test reads each built package and holds the two together.
  - **2 and 4. The package noun.** The same line takes its noun from the existing
    `package_noun` value: "this Power's" in the Kiro package, "this plugin's" in the other
    four. The build adds one sentence to `host-rules.md` for an assistant whose noun is not
    "plugin", which today is Kiro alone: `In the bootcamp's files, "plugin" means this Power.`
    It is written by `host_rules()` in `tools/bootcamp_build/emit.py` from the noun, so it
    follows the profile and no host is named in the code. A sweep found the message was the
    only text shown word for word that said "plugin": on 2026-11-17 the Kiro package holds 44
    `text` display blocks and 132 pinned 👉 questions, and none says it now.
  - **3. The skill's directory.** `onboarding-flow.md` said "The harness supplies that
    directory at invocation". It now says "That directory is the one this skill's files are
    read from", which holds whoever supplies it. The rest is kept: the skill's own directory,
    two levels up, the plugin whose files are running, and INV-185's fallback.
  - **4. The model example.** The `Model / effort` line of the feedback entry gave
    `"claude-opus-5-5[1m] / high"`. It now gives `"<model ID> / high"`, the same in all five
    packages.
  - **5. The graduation layout.** `graduation/SKILL.md` said the generator is "two levels up
    under `scripts/`". It now says the generator is in `{{host.scripts_relative}}/`, counted
    from `skills/graduation/`: `../../scripts/` in four packages and
    `../bootcamp-onboarding/scripts/` in the Kiro package. The stamps beside it (#27) are not
    touched.
  - **6. The handle that is not a pid.** The warning in `visualization-api-reference.md` named
    "the host's own background-task mechanism" and "the guide's own background-task feature".
    It now reads "A handle that names a task rather than a process is not a pid", for a server
    "started by something other than the shell forms in the table above". It still says to
    record no pid from it and to take the pid from the launch confirmation's port lookup.
    INV-223's 2026-11-10 note states the old sentence, so the first block below proposes a
    dated note.
  - **The check.** `_term_pattern` in `tools/bootcamp_build/validate.py` compiles with
    `re.IGNORECASE`, which both `lint_source` and `residue` use. `README.md` says so in one
    sentence. `tools/bootcamp_build/neutrality.json` is unchanged: source 0, each non-Claude
    package 1, and that one is still `CLAUDE_PROJECT_DIR` in the hook adapter. Measured at
    `2442646` with the match made case-insensitive and nothing else changed: 4 lines in
    `source/` and 5 in each non-Claude package, the ones the issue lists.
  - **Differs from the issue's expectation: #31 did not remove the manifest directory.** The
    issue says that if #31 merges first and the two script lines no longer spell Claude's
    manifest directory, only the comment in `failed_run.py` is left. #31 merged first and kept
    both lookups as they were, by its own decision, so all three lines are fixed here. The
    comment in `failed_run.py` names the transcript lint without its path. In
    `feedback-capture.py` and `package_bootcamp.py` the manifest path is now
    `{{host.manifest_path}}`, which the build fills in from the profile, so no package spells
    another assistant's directory. Each of the two lines carries a comment that cites
    `onboarding-flow.md`: INV-252's guard sweeps the Claude package for the manifest's path,
    which is now written whole there, and wants the rule cited where the path is written.
  - **What that changes in the two scripts.** Only the lookup that runs when
    `bootcamp_host.json` gives no version. In the Claude package nothing changes: the hook
    reads `../.claude-plugin/plugin.json`, and the packager `../plugin.json` and then that
    path. In the other packages the Claude path is replaced by the package's own: the hook
    reads `../plugin.json` in the Copilot, Antigravity and Kiro packages and
    `../.codex-plugin/plugin.json` in the ChatGPT package, and the packager reads
    `../plugin.json` and then the same path. In the Kiro package that lookup still finds
    nothing, as before, because its scripts sit two directories deeper than its manifest.
    This supersedes the "Unchanged, as the issue decides" bullet of #31's entry for the
    non-Claude packages. The copy of each script in `source/` holds the unfilled token and
    reports its unresolved value when run from there, which it already did: `source/` has no
    manifest beside it.
  - **Tests.** `tests/test_shared_text_holds_in_every_package.py` is new and holds 41 tests.
    It builds every assistant's package, taking the assistants from the build's own list
    (INV-246), and reads what each ships: the message against the one file at the package's
    root that registers an MCP server, found by reading the files; the noun; the `host-rules.md`
    sentence in the Kiro package and in no other; the skill-directory passage, identical in
    all five, and the manifest two levels up from a skill; the model example; the graduation
    path against the directory that holds `generate_recap_pdf.py`; the warning; and the real
    tree against the recorded ceilings. `tests/test_bootcamp_build_emit.py` gains 8 tests that
    plant a lowercase name in a miniature repository, in a package and in the source, and run
    `check` itself on it. `tests/test_scripts_report_the_built_version.py` goes from 24 to 30
    tests: its fallback cases now run copies from every built package and not from `source/`,
    it compares each built `plugin_version()` with the source's with only the manifest path
    filled in, and it checks that no copy reads a manifest at another assistant's path.
    `tests/test_viz_server_process_handle.py` pins the new wording, and its mutation test
    still fails when "is not a pid" is inverted. Text is read with whitespace collapsed
    (INV-346).
    Negative controls, run in a throwaway clone at `2442646` with only the four test files
    copied in: 17 of the 41 new tests fail (`FAILED (failures=52, errors=5)`), 6 of the 8 new
    build tests fail (`FAILED (failures=12)`), 5 of the 30 fail in the built-version module
    (`FAILED (failures=90)`), and the pinned warning fails (`FAILED (failures=1)`).
  - **Not observed.** No real assistant showed the failure message, read `host-rules.md` or
    acted on the warning, so no record is added to any `hosts/<assistant>/checks.json`.
    Whether GitHub Copilot, Kiro, ChatGPT or Antigravity has a background-task feature was not
    looked into, as the issue decides. Verified on Linux only, with Python 3.12.3. The two
    scripts join the manifest path with `os.path.join` and `pathlib`, with no branch on the
    platform; on Windows the joined path mixes separators, which Windows accepts, and no run
    there happened (INV-001).
  - **Found and not fixed, as out of scope.** The docstrings of both `plugin_version()`
    functions say the manifest is "above this file's directory", which is not where the Kiro
    package keeps it. `graduation/SKILL.md` still says the generator "ships with this plugin"
    in guide-facing prose, which the issue leaves as it is. In
    `tests/test_plugin_manifest_reads_resolve_inside_the_plugin.py`, three failure messages
    call `path.relative_to(REPO_ROOT)` on a path inside the built package, so a real finding
    there surfaces as a `ValueError` and not as the message. It was met while the two script
    lines had no comment, and is left alone.
- **Invariants.** The register is not edited here (INV-365). The change adds no hard-rule line
  under `source/`, `hosts/` or `tools/bootcamp_build/`, and `since` reports none. It rewords
  one sentence that INV-223's 2026-11-10 note states, and the first block below proposes the
  dated note. It ships two rules the register does not hold, each stated in one line of a
  test's docstring, which the second and third blocks cover (INV-309). No registered
  invariant quotes the skill-directory passage, the model example, the graduation passage or
  the MCP failure message: INV-252 and INV-185 give the resolution order and do not say who
  supplies a skill's directory.

- **PROPOSED AMENDMENT to INV-223 — applied 2026-11-18 by the maintainer.**
    - ⛔ **A handle that names a task rather than a process is not a pid.** — in `source/skills/module-03b-truthset-visualization/visualization-api-reference.md`

  INV-223's 2026-11-10 note says "A handle from the host's own background-task mechanism is
  not a pid." A background-task mechanism is a feature of one assistant, and the contract that
  carries the sentence ships to five. Since #30 the contract names no feature, and
  `tests/test_viz_server_process_handle.py`, the enforcer the note names, pins the new
  wording. Without the note below the register still states the old sentence, so the registry
  and its enforcer disagree, and the next editor writes one assistant's feature back into
  shared text.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-223** — (⚠️ **Dated note, 2026-11-17 (#30): the handle warning names no assistant's feature; the rule above and the rest of the 2026-11-10 note are unchanged.** Where the 2026-11-10 note says "A handle from the host's own background-task mechanism is not a pid", read: a handle that names a task rather than a process is not a pid. When the server is started by something other than the shell forms the contract's handle table gives, the id it returns names a task, not a process: the guide MUST record no pid from it and MUST take the pid from the launch confirmation's port lookup, and where that lookup names no single listener the checkpoint keeps no pid and teardown's missing-pid fallback applies. The warning MUST be the same text in every assistant's package and MUST name no assistant and no assistant's feature, because a background-task mechanism is a feature of one assistant and the contract ships to all of them. Enforced by `tests/test_viz_server_process_handle.py`, and in every built package by `tests/test_shared_text_holds_in_every_package.py`. Whether any assistant other than Claude has such a feature was not looked into when this note was drafted.)

- **DEFERRED INVARIANT (resolved INV-448, registered by the maintainer 2026-11-18).** The build's check for another assistant's name ignores letter case. The rule already shipping, quoted:
    - ⛔ **The build's check for another assistant's name matches it in any letter case, in `source/` and in every built package.** — in `tests/test_bootcamp_build_emit.py`

  Enforced by `tests/test_bootcamp_build_emit.py`.

  **Why it is not an existing invariant:** No registered invariant states the check at all.
  INV-430 says which source files may ship to some assistants and not others. INV-431 says
  which directories the maintainer tools read for rule text. INV-158 and INV-114 are about
  what the bootcamp tells the Bootcamper to do in an interface and which models it names.
  None of them says that shared text names no assistant, or in which letter case a name
  counts. The model ID in the feedback entry sat in all five packages because the match was
  case-sensitive.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — `python3 -m tools.bootcamp_build check` MUST report every term an assistant's profile lists in `foreign_terms` whatever its letter case, both in `source/` outside a host block for the assistants that term belongs to and in each built package. A model ID, a directory name, an environment variable and a comment are text like any other: a script gets no exemption, and the fix for a reported line is to remove the name or take it from a host value, never to split the string. The ceilings in `tools/bootcamp_build/neutrality.json` MUST only come down; when this rule was drafted they were 0 for `source/` and for the Claude package and 1 for each other package, the one being `CLAUDE_PROJECT_DIR` in the hook adapter. Observed (`production-readiness-audit-2026-11-17`, finding 12): the feedback entry's `Model / effort` example gave a Claude model ID in all five packages, and two bundled scripts and one comment spelled the Claude package's directories, and the check passed because it matched the capitalized name only. Enforced by `tests/test_bootcamp_build_emit.py`, which plants a lowercase name in a miniature repository and runs the check on it, and by `tests/test_shared_text_holds_in_every_package.py`, which holds the real tree to the recorded ceilings; neither can find a name put together at run time. (Source: `shared-text-names-one-assistants-files-ids-and-mechanisms-in-other-packages`, GitHub issue #30, 2026-11-17.)

  **Amended at review, 2026-11-18:** the maintainer struck the snapshot of the ceilings as they
  stood when the rule was drafted.

- **DEFERRED INVARIANT (resolved INV-449, registered by the maintainer 2026-11-18).** Text shown to the bootcamper word for word names the package by the assistant's own noun. The rule already shipping, quoted:
    - ⛔ **Text a package shows the bootcamper word for word names the package by its assistant's own noun.** — in `tests/test_shared_text_holds_in_every_package.py`

  Enforced by `tests/test_shared_text_holds_in_every_package.py`.

  **Why it is not an existing invariant:** INV-158 is about directing the Bootcamper to act in
  their interface. INV-252 and INV-185 are about where a bundled file is read from. INV-247 is
  about which questions the guide may ask. None of them says what a package calls itself to
  the bootcamper. `package_noun` was read by the certificate alone, so the Kiro package told
  its bootcamper about "this plugin's" file while Kiro calls the package a Power.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — Text a skill file tells the guide to show the Bootcamper word for word, a fenced `text` display block or a pinned 👉 question, MUST name the package by the assistant's own noun, taken from `package_noun` in `hosts/<assistant>/host.json`: "Power" in the Kiro package and "plugin" in the others when this rule was drafted. Where an assistant's noun is not "plugin", its `host-rules.md`, which the guide reads at the start of every session, MUST say once that "plugin" in the bootcamp's files means that noun, and no other package carries the sentence. This binds displayed text only: guide-facing prose, the identifiers `PLUGIN_ROOT` and `plugin.json`, the `plugin` routing value in a feedback entry and the `**Plugin version:**` label keep the word. Observed (`production-readiness-audit-2026-11-17`, finding 16): the MCP failure message said "this plugin's" in the Kiro package. Enforced by `tests/test_shared_text_holds_in_every_package.py`, which reads every `text` display block and every pinned 👉 question of each built package whose noun is not "plugin"; it **cannot** establish what a guide on a real assistant shows, and it does not read text a script prints. (Source: `shared-text-names-one-assistants-files-ids-and-mechanisms-in-other-packages`, GitHub issue #30, 2026-11-17.)

  **Amended at review, 2026-11-18:** the maintainer struck the dated list of each package's noun.

- **Commit:** uncommitted

## slash-commands-are-named-to-bootcampers-on-four-assistants-that-ship-no-command

- **Implemented:** 2026-11-17 (issue #28)
- **Files changed:** `hosts/claude/host.json`, `hosts/copilot/host.json`,
  `hosts/kiro/host.json`, `hosts/chatgpt/host.json`, `hosts/antigravity/host.json`,
  `source/commands/graduate.md`, `source/commands/start-bootcamp.md`,
  `source/scripts/session-start.py`, `source/scripts/feedback-capture.py`,
  `source/scripts/package_bootcamp.py`, `source/skills/bootcamp-onboarding/SKILL.md`,
  `source/skills/bootcamp-onboarding/feedback.md`,
  `source/skills/bootcamp-onboarding/ground-rules.md`,
  `source/skills/bootcamp-onboarding/notes.md`,
  `source/skills/bootcamp-onboarding/packaging.md`, `source/skills/graduation/SKILL.md`,
  `source/skills/module-07-query-visualize-discover/phase2-discover.md`,
  `source/skills/module-07-query-visualize-discover/phase2b-discover.md`,
  `tests/_invocations.py` (new),
  `tests/test_each_package_names_an_operation_in_its_own_form.py` (new),
  `tests/test_graduation_ending_surfaces.py`,
  `tests/test_a_finished_bootcamp_is_never_resumed.py`,
  `tests/test_generated_data_supports_its_success_criteria.py`,
  `tests/test_coherence_sweep_523.py`, `tests/test_resume_requires_a_recorded_module.py`,
  `tests/test_bootcamp_build_hosts.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it changes how the bootcamp's own text names the bootcamp's own five operations, replaces
  one value in each assistant's profile with six, and adds tests that read that text and
  those profiles. It asserts nothing about Senzing. No absence claim about the Senzing MCP
  server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** Each package now names a bootcamp operation in the form its own assistant is
  given. This is finding 3 of `production-readiness-audit-2026-11-17`, confirmed by execution
  in `dry-run-2026-11-17`. Before the change the shared text named `/start-bootcamp`,
  `/bootcamp-feedback`, `/bootcamp-note`, `/graduate` and `/package-bootcamp` on every
  assistant. Only the Claude package ships those as commands. The GitHub Copilot, Kiro,
  ChatGPT and Antigravity packages carry the same operations as skills, and their install pages
  tell the bootcamper to ask in plain English. Measured with the pattern the new test uses,
  each of those four packages held 28 lines with a slash form before the change and holds
  none after it. The Claude package holds 29 before and after.
  - **The approach.** Two implementations were raced from `a8b1e5c` and judged against a
    rubric written first. The one applied here uses two mechanisms the build already has: a
    host value for an inline mention, and a `host:only claude` / `host:except claude` block
    where the sentence itself must differ. The other used host values only, with one verb
    value, and left sentences such as `Reached by the "Back up the bootcamp" command.` in
    the four packages. No file under `tools/` changes.
  - **Applying it to `41f0f96`.** #47, #33, #32, #31, #26, #29 and #27 merged after the patch
    was cut. A three-way apply left four files in conflict, each where #29 had reworded a
    hook statement: `feedback.md`, `notes.md`, `packaging.md` and `graduation/SKILL.md`. Those
    four were taken as they are on `main` and the patch's edits were made again on the
    current wording by a script whose every anchor must match exactly once. Three blocks
    differ from the raced patch for that reason: the `feedback.md` block and the first
    `notes.md` block carry #29's "`feedback-capture.py` where a hook runs it on this
    assistant" in both halves, and the `notes.md` block spans two lines so the sentence stays
    whole. `packaging.md` keeps #29's text below its block. The other 22 files applied as
    raced.
  - **The host values.** `command_prefix` is removed from all five `host.json` files; nothing
    read it. In its place each profile declares six values under `vars`:

    | Value | Claude | GitHub Copilot, Kiro, ChatGPT, Antigravity |
    |---|---|---|
    | `invoke_start_bootcamp` | `/start-bootcamp` | `"Start the bootcamp"` |
    | `invoke_bootcamp_feedback` | `/bootcamp-feedback` | `"Bootcamp feedback"` |
    | `invoke_bootcamp_note` | `/bootcamp-note` | `"Make a note"` |
    | `invoke_graduate` | `/graduate` | `"Graduate"` |
    | `invoke_package_bootcamp` | `/package-bootcamp` | `"Back up the bootcamp"` |
    | `invoke_package_bootcamp_in_string` | `/package-bootcamp` | `'Back up the bootcamp'` |

    The first five are named after the files in `source/commands/`, so a test derives the
    names. The sixth is not in the issue's table. It exists because the message
    `session-start.py` prints sits inside a double-quoted Python string whose bytes must not
    change in the Claude package, and a double-quoted request placed there leaves a script
    that does not parse. A test holds the sixth equal to the fifth with `"` written as `'`.
  - **The source.** 35 tokens in 13 files. Nine block pairs in eight files, each pair with
    the same number of lines in both halves: the closing line of graduation, the
    finished-bootcamp reply, the Module 7 line the bootcamper is shown, the quote of the
    closing line in `commands/graduate.md`, and five sentences to the guide in `packaging.md`,
    `notes.md` (two), `feedback.md` and `ground-rules.md`. Inside a block the operation still
    comes from the host value, so each phrase has one home.
  - **What the four packages now say.** They render these lines identically; quoted from the
    built GitHub Copilot package.
    - Closing line of graduation: `Say "Back up the bootcamp" anytime to bundle your bootcamp
      results into one zip you can archive, move to another machine, or share with others.`
    - Finished-bootcamp reply: `> Your Senzing bootcamp is complete. Say "Back up the
      bootcamp" anytime to bundle your bootcamp results into one zip you can archive, move to
      another machine, or share with others.`
    - `session-start.py` on a finished project, run from the built package: `… say the
      bootcamp is complete, name 'Back up the bootcamp', and end on the one open question it
      pins, asking what they would like to explore.` The output is ASCII-only in all five
      packages.
    - Module 7: `You can report it by saying "Bootcamp feedback"."`
    - An inline mention is the request in code format, for example ``and suggest
      `"Bootcamp feedback"`.``
  - **The Claude package is unchanged, all of it.** Every package was built from `41f0f96`
    before the first edit and again from the final tree, with
    `python3 -m tools.bootcamp_build build --out <dir>`. `diff -r` of the two `plugins/claude`
    trees prints nothing, and a SHA-256 list of its 92 files is the same before and after; 45
    of them are `.md` and 26 are `.py`. The built `site/`, `public/` and the three catalogs
    are identical too. The 52 files that differ are 13 in each of the other four packages.
  - **Tests.** `tests/test_each_package_names_an_operation_in_its_own_form.py` is new and
    holds 31 tests in six classes; `tests/_invocations.py` is the helper it and the converted
    tests share. It builds every package and the site.
    - `NoRequestPackageNamesASlashCommand` reads every file of every package that ships no
      commands, with no exceptions list, a file that is not UTF-8 included. The names come
      from `source/commands/`, and the pattern is the one
      `tests/test_documented_commands_match_the_shipped_set.py` holds, so a name inside a path
      is not a match. Controls: the same scan finds all five in the Claude package, planted
      forms are found, path shapes are not, and a sixth name is covered.
    - `EveryAssistantDeclaresEachOperation` holds Claude's values to the slash commands and
      each other assistant's value to the phrase in the "Say" column of its own built install
      page, in the row for the same operation. Words are compared and the style of the
      quotation marks is not. It also holds that no profile declares `command_prefix`.
    - `TheClosingLineIsPinnedInBothForms` pins both forms of the closing line, the finished
      reply and the quote in the graduate operation, and that no package carries the other
      form.
    - `TheFinishedMessageIsAscii` runs each package's own built `session-start.py` on a
      finished project.
    - `AChangedSentenceReadsWhole` pins the Module 7 line in both forms and fails where a
      request is called a "command".
    - `TheSetsAreNotEmpty` fails when the commands, the assistants or the install-page rows
      come back empty (INV-265).
    - Negative control run once, in a throwaway clone of `41f0f96` holding only the two new
      files: 22 of the 31 tests fail (`FAILED (failures=54, errors=47)`).
  - **Six existing tests changed, and no case was retired.** Each pinned a slash form by
    reading `source/`, where the form is now a token or sits beside its other form in a
    block. Each now reads every built package and holds the form that package uses: the
    slash form on the Claude package and the request form on each of the other four. No test
    method was removed from any of the six; ten were added.
    `tests/test_graduation_ending_surfaces.py` (18 to 20 test methods),
    `tests/test_a_finished_bootcamp_is_never_resumed.py` (25 to 30, which now runs each
    package's built scripts), `tests/test_generated_data_supports_its_success_criteria.py`
    (35 to 36), `tests/test_coherence_sweep_523.py` (29 to 30) and
    `tests/test_resume_requires_a_recorded_module.py` (29 to 30).
    `tests/test_bootcamp_build_hosts.py` keeps its 14: its check that a command turned into a
    skill keeps its instructions now renders the command for the host before counting lines,
    because a command can hold a host block.
  - **Left as it is.** "Offer the command" in `packaging.md` stays shared: the issue puts the
    word "command" with no slash form out of scope. `source/hooks/README.md` still names the
    slash commands and ships in the Claude package only. The install pages and each
    `site.commands_note` are read by the new test and not changed. A later change of form for
    one assistant is values-only at the 19 token sites outside blocks, and moves that
    assistant across the nine block pairs; `test_one_assistant_ships_commands_and_the_others_do_not`
    fails first and says so.
  - **Two rendered sentences nest straight quotes.** `"… You can report it by saying
    "Bootcamp feedback"."` and `verbatim: "Say "Back up the bootcamp" anytime …"`. The
    closing line is pinned with straight double quotes, and both sites quote a line to say.
  - **Not observed.** No real assistant read the changed text. Whether saying a request, or
    typing `/name` or `$name`, reaches the operation on GitHub Copilot, Kiro, ChatGPT or
    Antigravity is still unverified, as the issue scopes it, and no record is added to any
    `hosts/<assistant>/checks.json`. Verified on Linux only, with Python 3.12.3. The change is
    text and host values: no script logic, path or encoding changes, the printed message
    stays ASCII, and the tests are stdlib `unittest` reading files as UTF-8 (INV-001).
- **Invariants.** Establishes no new invariant (INV-309), and proposes a change to one in
  force. The register is not edited here (INV-365). The change adds no hard-rule line and
  changes the wording of none. INV-057's 2026-11-10 note pins the closing line in the slash
  form with no assistant named, and the block below proposes the dated note that gives it per
  assistant. INV-102's 2026-11-10 note calls that line "its one `/package-bootcamp` line";
  the issue has the INV-057 note cover it, and it does. **One sentence of the drafted note
  goes beyond the issue, as an assumption:** INV-227, INV-239, INV-254 and INV-392 also name
  an operation by its slash command, and the note says the same reading applies to them. It
  is one block and not five so the maintainer rules once; the sentence can be struck, or
  made four notes, at review. INV-388 names the command only as where a defect was observed
  and is left alone. Until the maintainer applies the note, only the tests hold the request
  form. The docstring of `tests/test_each_package_names_an_operation_in_its_own_form.py`
  describes the amendment as drafted for `/review-invariants`; INV-386 wants it reworded when
  the note is registered.

- **PROPOSED AMENDMENT to INV-057 — applied 2026-11-18 by the maintainer.**
    - ⛔ **Render the terminal banner, verbatim, exactly once, then the one `{{host.invoke_package_bootcamp}}` line below it, verbatim.** — in `source/skills/graduation/SKILL.md`

  INV-057's 2026-11-10 note pins the closing line as "Run `/package-bootcamp` anytime to
  bundle your bootcamp results…" on every assistant. Only the Claude package ships that slash
  command. The other four packages carry the operation as a skill, and their install pages
  tell the bootcamper to ask for it in plain English. Since #28 each package shows the line
  in its own assistant's form, taken from that assistant's `invoke_package_bootcamp` host
  value, and `tests/test_graduation_ending_surfaces.py`, the enforcer the 2026-11-10 note
  names, pins both forms. Without the note below the register still reads as requiring the
  slash form everywhere, so the registry and its enforcer disagree, and the next editor
  writes the slash form back into shared text: a command nobody has run on those assistants,
  in the last line their bootcampers see.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-057** — (⚠️ **Dated note, 2026-11-17 (#28): the closing line names the packaging operation in the assistant's own form.** In a package that ships the slash command, which today is the Claude package alone, the line reads, verbatim, "Run `/package-bootcamp` anytime to bundle your bootcamp results into one zip you can archive, move to another machine, or share with others." In every other package it reads, verbatim, "Say "Back up the bootcamp" anytime to bundle your bootcamp results into one zip you can archive, move to another machine, or share with others.", which names the request that assistant's install page gives. Each assistant's form is its `invoke_package_bootcamp` value in `hosts/<assistant>/host.json`. The finished-bootcamp reply in `bootcamp-onboarding/SKILL.md` step 2 uses the same sentence in the same form. Where INV-102's 2026-11-10 note says "its one `/package-bootcamp` line", read the line in the assistant's own form. The rest of the 2026-11-10 note is unchanged: the line is shown exactly once, together with the banner, as a plain line outside its fence, on the normal path and after the production build's Abort alike, under every verbosity preset; it is a statement with no 👉 and no question, names no archive path, and nothing follows it (INV-251). Enforced by `tests/test_graduation_ending_surfaces.py` and `tests/test_each_package_names_an_operation_in_its_own_form.py`, which build every assistant's package. Neither establishes that saying the request reaches the operation on a real assistant; no such run was recorded when this note was drafted.)

- **Commit:** uncommitted

## every-package-states-one-assistants-shell-as-the-guides-shell

- **Implemented:** 2026-11-17 (issue #27)
- **Files changed:** `hosts/claude/host.json`, `hosts/copilot/host.json`,
  `hosts/kiro/host.json`, `hosts/chatgpt/host.json`, `hosts/antigravity/host.json`,
  `source/skills/bootcamp-onboarding/ground-rules.md`,
  `source/skills/bootcamp-onboarding/module-completion.md`,
  `source/skills/bootcamp-onboarding/packaging.md`,
  `source/skills/bootcamp-preparation/SKILL.md`, `source/skills/graduation/SKILL.md`,
  `source/skills/module-02-sdk-setup/SKILL.md`,
  `source/skills/module-03b-truthset-visualization/phase1-visualization.md`,
  `source/skills/module-03b-truthset-visualization/visualization-api-reference.md`,
  `source/skills/module-04-data-collection/SKILL.md`,
  `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`,
  `source/commands/package-bootcamp.md`, `source/hooks/fallbacks/session-start.md`,
  `source/hooks/fallbacks/checkpoint-tick.md`, `source/hooks/fallbacks/precompact-recap.md`,
  `source/hooks/fallbacks/session-end.md`,
  `tests/test_each_package_states_its_own_guide_shell.py` (new),
  `tests/test_guide_run_blocks_declare_their_shell.py`,
  `tests/test_build_and_run_statement.py`, `tests/test_container_route_build_and_run.py`,
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it rewords what the bootcamp's own guide text says about the guide's shell, adds two values
  to each assistant's profile, gives four commands that run the bootcamp's own scripts a
  second form, and adds tests that read that text and those profiles. It asserts nothing
  about Senzing. No absence claim about the Senzing MCP server is made, so INV-213's
  `owner-checked:` clause is not owed.
- **Summary:** Each package now states the guide-run rule for its own assistant. This is
  finding 2 of `production-readiness-audit-2026-11-17`. Before the change all five packages
  said a guide-run block runs "with its Bash tool" in "the guide's POSIX shell, which on
  Windows is Git Bash", and the line after every guide-run block repeated it. That describes
  one assistant: the other profiles name their shell tool `bash`, `execute_bash` and
  `run_command`, one of them lists a PowerShell tool as well, and no
  `hosts/<assistant>/checks.json` records a run on Windows.
  - **The approach.** Two implementations were raced from `1f7c4d9` and judged against a rubric
    written first. The one applied here states the values in each `host.json` and carries the
    wording that differs in a `host:only` and a `host:except` block. The other had the build
    derive the tool name from `hooks.tools.shell`, and changed `tools/bootcamp_build/` to do
    it. No file under `tools/` changes here. The patch applied to `ef44a02` without a
    conflict, after #25, #47, #33, #32, #31, #26 and #29 had merged, and was then read
    against their guards.
  - **The host values.** Each `hosts/<assistant>/host.json` gains two values under `vars`.
    `shell_tool` is a second copy of that profile's `hooks.tools.shell`, needed because a
    `{{host.…}}` token reads only `vars`; a test holds the two equal. `scripts_dir_powershell`
    is `scripts_dir` with the plugin-root variable read as `$env:NAME`. The issue names one
    value. The second exists because `"${PLUGIN_ROOT}/…"` in PowerShell reads a PowerShell
    variable, which is empty: the failure INV-167's #505 note records.
  - **The statement.** `ground-rules.md` → `#guide-run-blocks` stays the one statement
    (INV-300). Its guide-run bullet is now written twice in the source, once per host block.

    | Package | The tool it names | The shell it states |
    |---|---|---|
    | Claude | `Bash` | the guide's POSIX shell, which on Windows is Git Bash |
    | GitHub Copilot | `bash` | whichever shell that tool provides; on Windows unverified |
    | Kiro | `execute_bash` | whichever shell that tool provides; on Windows unverified |
    | ChatGPT | `Bash` | whichever shell that tool provides; on Windows unverified |
    | Antigravity | `run_command` | whichever shell that tool provides; on Windows unverified |

    The four packages below the first row also carry one more bullet, "Where the guide's shell
    is PowerShell": the guide translates a guide-run block to Windows PowerShell 5.1 with the
    table of 5.1 syntax limits in that section, runs the translation and treats the result as
    unverified in that shell. A translated block that fails follows its own site's failure
    rule. A PowerShell-only guide-run block is run directly, and the
    `powershell.exe -NoProfile -Command …` call and its quoting apply only from a POSIX shell.
    The Claude package's statement keeps its meaning. It differs from the earlier one in three
    places: the tool is written `` `Bash` `` from the host value, the quoted line is the new
    wording, and the PowerShell-only bullet opens "From a POSIX shell the guide runs it as one
    call".
  - **Three shared sentences are now conditions.** Each stated the guide's own shell as POSIX
    in every package: the project root's spelling ("In a POSIX shell it is written with
    forward slashes"), the native-Windows Build and Run call ("which from a POSIX shell is:")
    and the PowerShell-only bullet's runner ("From a POSIX shell the guide runs it as one
    call").
  - **The line after a guide-run block.** One wording, the same bytes in every package, which
    names no shell and no tool: "Guide-run; unverified on Windows: no test runs it there",
    then the link to `#guide-run-blocks`. The source holds it at 54 sites in 11 files, and
    the statement quotes it once in each host block. The issue counts 55: each package
    carries 54 sites and one quoted copy.
  - **The fallback commands.** `session-start.md`, `checkpoint-tick.md`, `precompact-recap.md`
    and `session-end.md` each keep their POSIX command, which ends in `< /dev/null`, and gain
    one sentence, "Where your shell is PowerShell, run this form instead:", and a `powershell`
    fence under the same heading: `$null | python3 "{{host.scripts_dir_powershell}}/<name>.py"`.
    No single form runs in both shells, because of the redirect and because of the
    plugin-root variable, so each command is given in both. The text #29 put around those
    commands is unchanged, and the new sentence names no hook. The fallback files stay exempt
    from the line after a guide-run block. The Claude package's `host-rules.md` carries no
    command, as before.
  - **Known gap: no PowerShell form was executed, by anyone, in any PowerShell.** This machine
    has no `pwsh`, `powershell` or `powershell.exe`. The 16 lines that are unexecuted are the
    four commands in each of the four packages:
    `$null | python3 "$env:PLUGIN_ROOT/scripts/<name>.py"` in the GitHub Copilot, ChatGPT and
    Antigravity packages and
    `$null | python3 "$env:PLUGIN_ROOT/skills/bootcamp-onboarding/scripts/<name>.py"` in the
    Kiro package, for `session-start`, `checkpoint-tick`, `precompact-recap` and
    `session-end`. They are checked by reading only: each follows its POSIX form under the
    same heading, runs the same script, takes the scripts directory from `$env:`, opens with
    `$null |`, and carries none of `&&`, `||`, `<`, inline `python -c`, a bare `$NAME` or
    `/dev/null`. Three things are assumed and not observed: that Windows PowerShell 5.1 runs
    the line as written, that `$null |` closes the script's input as `< /dev/null` does, and
    that the interpreter is named `python3` on Windows. The last is assumed by every hook
    command and by the POSIX forms too.
  - **A raced test class was left out.** The raced patch held a class, `ThePowerShellFormsRun`,
    that ran each PowerShell form where `pwsh` or `powershell` is on `PATH` and skipped
    elsewhere. It skipped where the patch was written and it skips here, so its first real
    run would have been in CI, on both legs, never seen to pass. Nothing in this repository
    runs a native command with `$null |` under `pwsh`, so reading could not establish that
    it would pass. It is not shipped. No other test was changed to make up for it. What the
    suite does run is each script on the input `$null |` is expected to hand it (no input, or
    one empty line), which runs the script and not PowerShell.
  - **Tests.** `tests/test_each_package_states_its_own_guide_shell.py` is new and holds 33
    tests in five classes. It builds all five packages.
    - `TheHostValueIsTheProfilesOwnTool` holds `vars.shell_tool` equal to `hooks.tools.shell`
      and `vars.scripts_dir_powershell` to `vars.scripts_dir`, through the loader and from the
      JSON on disk.
    - `EachPackageStatesItsOwnToolAndShell` reads each built statement: the tool is the
      profile's own, the shell sentence is the one for that assistant and appears once, the
      other one is absent, and the four packages carry the PowerShell rule with the 5.1 table
      above it. It scans every Markdown file of the four packages for a kind of shell or a
      shell tool stated as the guide's own that the profile does not declare. A condition
      ("in a POSIX shell, …") is not reported.
    - `TheLineAfterABlockIsOneWordingEverywhere` reads every line that links the statement, in
      every package: one wording, each link reaching that package's statement, and as many
      sites as `source/` holds, derived and not a literal count (INV-246).
    - `EveryFallbackCommandHasBothForms` reads each of the four built `host-rules.md` files as
      "Known gap" above describes, and requires the Claude package's to hold no command.
    - `ThePosixFormsRun` runs each POSIX form as written, with `sh`, from the built package,
      in a throwaway bootcamp project with the input left open. A control removes the
      redirect from the checkpoint command and sees it wait.
    - Negative controls that run on every pass: a drifted, a missing and a bare-variable host
      value; the Claude package read as each other assistant's and the reverse; the wording
      before #27; another profile's tool name; each phrase of the PowerShell rule removed; the
      5.1 table moved below the statement; a link that misses the statement; the PowerShell
      forms removed; each banned shape; and a PowerShell form under another heading.
    - Negative control run once, in a throwaway clone of `ef44a02` holding only the new test
      file: 12 of the 33 tests fail (`FAILED (failures=91, errors=6)`), in four of the five
      classes. `ThePosixFormsRun` passes there, since the POSIX forms did not change.
  - **Three existing tests changed, in the wording they pin and nothing else.**
    `tests/test_guide_run_blocks_declare_their_shell.py`: the `POINTER` constant is the new
    line, the pattern for the tool reads `` `{{host.shell_tool}}` `` where it read "Bash", the
    pattern for the PowerShell-only runner reads "From a POSIX shell the guide runs it as one
    call", and its docstring says what #27 changed. `tests/test_build_and_run_statement.py`
    and `tests/test_container_route_build_and_run.py` each hold their own copy of `POINTER`,
    updated to match. Every other pattern and every negative control in those files is as it
    was. `tests/test_windows_forms_at_hand_run_sites.py` imports `POINTER` and needed no edit.
  - **Left as it is.** "There is no PowerShell fallback" stays shared: in the four packages it
    still means a block that failed in the guide's shell is not retried through PowerShell.
    The preamble the build writes at the top of `host-rules.md` names the scripts directory
    in its POSIX spelling only. The docstrings of four other test modules still explain their
    checks with "the guide's POSIX shell, Git Bash on Windows"; the checks hold in any POSIX
    shell. Which assistants keep the POSIX statement is written in two places, the two marker
    lines in `ground-rules.md` and `POSIX_SHELL_KNOWN` in the new test.
  - **Not observed.** No real assistant read the reworded text, ran a guide-run block or
    translated one. Which shell any assistant gives the guide on Windows is still not known,
    for Claude as for the others: the Claude package keeps its statement because the issue
    decided so, not because a run was recorded. Verified on Linux only, with Python 3.12.3.
    No run on macOS, on Windows or on a real assistant happened, so no record is added to any
    `hosts/<assistant>/checks.json`. The new test reads files as UTF-8 through `pathlib`; its
    one class that starts a shell skips where there is no POSIX `sh` (INV-001).
- **Invariants.** Establishes no new invariant (INV-309), and proposes a change to one in
  force. The register is not edited here (INV-365). The change adds no hard-rule line:
  `conformance.py since --since-last-audit` reports none for the range. INV-167's #508, #596
  and #597 notes word the guide's shell as one assistant's, and the #508 note fixes the
  pointer line that this change rewords. The block below proposes the dated note that scopes
  them to the assistant. Until the maintainer applies it, only the tests hold the new
  wording. INV-163's wording does not change, so it gets no block: the line after a block
  still carries its disclosure. INV-300 is unchanged: the statement is still made once.

- **PROPOSED AMENDMENT to INV-167 — applied 2026-11-18 by the maintainer.**
    - ⛔ **It runs in whichever shell that tool provides, and which shell that is on Windows is unverified.** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **the guide translates a guide-run block to Windows PowerShell 5.1 with the table of 5.1 syntax limits above, runs the translation, and treats the result as unverified in that shell** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **Guide-run; unverified on Windows: no test runs it there** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-167's #508, #596 and #597 notes say a guide-run block runs "with its Bash tool" in "the
  guide's POSIX shell (Git Bash on Windows)", with no assistant named. That is one assistant's
  shell. The other four profiles declare other shell tools, one declares a PowerShell tool as
  well, and no `checks.json` records a run on Windows, so the registered wording asserts a
  shell nobody has observed for four of the five packages. Since #27 the statement and the
  pointer line say something the notes do not, and
  `tests/test_guide_run_blocks_declare_their_shell.py`, the enforcer the #508 note names, pins
  the new pointer wording. Without the note below the registry and its enforcer disagree.
  Enforced by `tests/test_each_package_states_its_own_guide_shell.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-167** — (⚠️ **Dated note, 2026-11-17 (#27): the guide's shell is stated per assistant, and the pointer line names no shell; the syntax rules above, the hand-run rule and the #505 note are unchanged.** The #508, #596 and #597 notes describe a guide whose shell tool is Bash and whose shell is POSIX, Git Bash on Windows. The Claude package keeps that statement by the maintainer's decision on #27, and a real run recorded in `hosts/<assistant>/checks.json` is what moves an assistant from one statement to the other. `ground-rules.md` `#guide-run-blocks` stays the one statement (INV-300) and MUST, in each assistant's package, name the guide's shell tool from that assistant's `shell_tool` host value, which MUST equal its `hooks.tools.shell`, and say which shell runs a guide-run block: the POSIX shell of those notes in a package that keeps that statement; in every other package whichever shell the assistant's tool provides, with that shell on Windows stated as unverified (INV-163). In a POSIX shell those notes bind as written. Where the guide's shell is PowerShell, the guide MUST translate a guide-run block to Windows PowerShell 5.1 with that section's table of 5.1 syntax limits, run the translation and treat the result as unverified in that shell; a translated block that fails follows its own site's failure rule; and a PowerShell-only guide-run block is run directly, the `powershell.exe -NoProfile -Command …` call and its quoting applying only from a POSIX shell. The pointer line after a guide-run block MUST name no shell and no tool, in one wording at every site and in every assistant's package: "Guide-run; unverified on Windows: no test runs it there", linking `#guide-run-blocks`. A command in a built `host-rules.md` whose package does not state a POSIX shell MUST be given in a POSIX form and in a Windows PowerShell 5.1 form that meets the syntax rules above and the #505 note. Enforced by `tests/test_each_package_states_its_own_guide_shell.py`, which builds every assistant's package, and by `tests/test_guide_run_blocks_declare_their_shell.py`. Neither establishes which shell an assistant gives the guide on Windows, and neither executes a PowerShell form: the PowerShell forms are checked by reading (INV-163).)

  **Amended at review, 2026-11-18:** the maintainer struck three snapshots: that no Windows run
  was recorded, that the Claude package alone keeps the POSIX statement, and that the
  PowerShell forms were unexecuted when the note was drafted.

- **Commit:** uncommitted

## the-fallback-rules-and-the-ground-rules-state-opposite-facts-about-the-same-hooks

- **Implemented:** 2026-11-17 (issue #29)
- **Files changed:** `source/hooks/fallbacks/write-gate.md`,
  `source/hooks/fallbacks/stop-nudge.md`, `source/hooks/fallbacks/precompact-recap.md`,
  `source/hooks/fallbacks/session-end.md`, `source/skills/bootcamp-onboarding/ground-rules.md`,
  `source/skills/bootcamp-onboarding/notes.md`, `source/skills/bootcamp-onboarding/feedback.md`,
  `source/skills/bootcamp-onboarding/packaging.md`,
  `source/skills/bootcamp-onboarding/module-completion.md`, `source/skills/graduation/SKILL.md`,
  `source/skills/module-02-sdk-setup/SKILL.md`,
  `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md`,
  `tests/test_hook_statements_hold_on_every_assistant.py` (new),
  `tests/test_claimed_hook_triggers_are_real.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it rewords what the bootcamp's own guide text says about the bootcamp's own hooks, and adds
  tests that read that text and each assistant's hook mapping. It asserts nothing about Senzing.
  No absence claim about the Senzing MCP server is made, so INV-213's `owner-checked:` clause
  is not owed.
- **Summary:** What a package says about a hook now holds on the assistant that reads it. This
  is finding 4 of `production-readiness-audit-2026-11-17`. Before the change, the Copilot,
  Kiro, ChatGPT and Antigravity packages said in `host-rules.md` that nothing checks a write,
  nothing re-opens a turn that ends without its question, and nothing runs when the
  conversation is compacted or a session ends. The ground rules in the same packages said
  without condition that a hook enforces the write gate, folds the recap and stops
  containers. The shared text also named Claude's hook events in every package.
  - **The approach.** Two implementations were raced from `e90d05a` and judged against a rubric
    written first. The one applied here chooses each fallback's wording with the `host:only`
    and `host:except` markers the source already has, and adds a test that compares the
    wording with each assistant's mapping. The other had the build choose the wording, and
    changed `tools/bootcamp_build/emit.py` to do it. No file under `tools/` changes here.
  - **The four fallbacks.** `write-gate.md`, `stop-nudge.md`, `precompact-recap.md` and
    `session-end.md` each hold two statements and one instruction. A `host:only` block holds
    "When it runs, a hook …, but it may not run here." A `host:except` block naming the same
    assistants holds "Nothing …". One "So …" instruction follows both, outside the markers.
    The lists name the assistants whose mapping has an event for the hook that is not
    advisory. What each package now carries:

    | Fallback | GitHub Copilot | Kiro | ChatGPT | Antigravity |
    |---|---|---|---|---|
    | `write-gate.md` | may not run | may not run | may not run | may not run |
    | `stop-nudge.md` | may not run | nothing does this | may not run | may not run |
    | `precompact-recap.md` | may not run | nothing does this | may not run | nothing does this |
    | `session-end.md` | may not run | nothing does this | may not run | nothing does this |

    The other six fallbacks say nothing about whether a hook runs and keep their text. The
    Claude package's `host-rules.md` is unchanged: its hooks are guaranteed, so it carries no
    fallback. `claude` is still named in each list, because the lists follow the mapping alone.
  - **The shared text.** Sixteen passages in eight files under `source/skills/` are reworded so
    that each holds whether or not a hook backs the rule: seven in `ground-rules.md` (worked
    steers, the working directory, file placement, the recap checkpoint, feedback, notes and
    closing questions), the trigger sentences of `notes.md` and `feedback.md`, the "no hook for
    this flow" sentence of `packaging.md`, Step 2d of `module-completion.md`, the terminal step
    of `graduation/SKILL.md`, three container passages in `module-02-sdk-setup/SKILL.md` and
    the write-gate sentence of `phase2-data-mapping.md`. The form is the one
    `phase3-test-load.md` already used: "whether or not a hook backs it on this assistant",
    with "where a hook runs it" or "where it runs" on the sentence that names what the hook
    does.
  - **Event names.** No Markdown file under `source/skills/` or `source/hooks/fallbacks/` holds
    a hook event name any more. A hook is named by what it does ("the write-gate", "the
    closing-question nudge") or by its script (`stop-nudge.py`, `feedback-capture.py`,
    `session-end.py`). `source/hooks/README.md` is not touched: it ships to the Claude package
    only and keeps Claude's event names.
  - **Built on #26, which merged first.** The issue says the `hooks/README.md` pointers are left
    as they are. #26 had already removed them when this change was applied, so three hunks of
    the raced patch did not apply to `ground-rules.md` and were redone by reading: the worked
    steers sentence and the file-placement bullet carry no pointer, the file-placement bullet
    keeps #26's "it also blocks a file write that holds an obvious hardcoded secret", and the
    bullet above #26's off-switch item no longer says "the plugin's `Stop` hook". The
    off-switch item itself is unchanged.
  - **Left as it is.** `bootcamp-onboarding/SKILL.md`, the resume step, still says which hooks
    stay silent before a module is recorded. It is not in the issue's list and the new scan
    does not report it. No `hosts/*/host.json`, no hook script and no build tool changes.
  - **Tests.** `tests/test_hook_statements_hold_on_every_assistant.py` is new and holds 30
    tests.
    - `FallbackWordingFollowsTheMapping` builds each package and compares what each section of
      its `host-rules.md` says with that assistant's `hooks` mapping. It requires each of the
      four fallbacks to make exactly one statement in each package that carries them, and no
      marker line to reach a package.
    - `TheMarkersNameTheMappedAssistants` reads the marker lists in the source: one
      `host:only` and one `host:except` block per fallback, both naming exactly the assistants
      the mappings give, for every assistant under `hosts/` including one whose package
      carries no fallback today. It also requires the two renderings to differ in the
      statement only.
    - `TheWordingRule` holds the rule on made-up mappings: no event, an advisory event, an
      event, and a hook on two events.
    - `NoRetiredSentenceIsBack` pins 21 sentences the issue retired, by file and passage, with
      whitespace collapsed (INV-346).
    - `NoUnconditionalHookStatement` scans every Markdown file under `source/skills/`
      (INV-246) for a sentence that says a hook acts and carries no condition.
    - `SharedTextNamesNoHookEvent` takes every event name from every mapping and searches
      `source/skills/` and `source/hooks/fallbacks/` for it. `APackageNamesOnlyItsOwnEvents`
      searches the Markdown of each built package for a name that is in another mapping and
      not in its own. `Stop` counts only in backticks or directly before "hook".
    - Negative controls that run on every pass: a mapping that loses an event, a mapping that
      gains one, a wording swapped, both wordings at once, a statement removed, each retired
      sentence put back, thirteen unconditional sentence shapes, every event name, `Stop` as a
      word against `Stop` as an event, and one package's Markdown read with another's mapping.
    - Negative control run once, in a throwaway clone of `ffe20a4` holding only the new test
      file: 11 of the 30 tests fail (`FAILED (failures=52, errors=1)`).
  - **One existing test changed.** `tests/test_claimed_hook_triggers_are_real.py` held the
    pattern "Triggered by the plugin's `UserPromptSubmit` hook", a sentence this issue retires.
    `CLAIMS_HOOK` now matches "Triggered by `feedback-capture.py` where a hook runs it", the
    script that test reads. Every assertion that used the pattern is kept, and its docstring
    says what changed. Two other tests were kept green by wording, not by editing them:
    `test_coherence_sweep_523.py` needs "write-gate blocks every write outside the project" on
    one line of `phase2-data-mapping.md`, and `test_recap_checkpoint_writer.py` needs "plugin
    creates the file" in `ground-rules.md`.
  - **Known limits.** The built-package event-name check reads Markdown only. The hook scripts
    and the hook adapter carry the canonical event names as protocol values in every package,
    and each hook configuration file carries its own assistant's names by design. The
    unconditional-statement scan knows a closed list of sentence shapes, taken from the
    sentences the audit found. A script named as the one that acts ("`session-end.py` stops
    recorded containers at close-out") is not counted, because it is true whether a hook or
    the guide runs the script. The mapping does not choose the wording by itself: when a
    mapping changes, the suite fails until the assistant's id is moved in or out of the two
    marker lines of the affected fallback.
  - **Not observed.** No real assistant read the reworded text or ran a hook. What is true for
    an assistant is taken from its mapping. Verified on Linux only, with Python 3.12.3. No run
    on macOS, on Windows or on a real assistant happened, so no record is added to any
    `hosts/<assistant>/checks.json`. The change is text and standard-library tests that read
    files as UTF-8 through `pathlib`, with no branch on the platform (INV-001).
- **Invariants.** The register is not edited here (INV-365). The change ships three hard-rule
  lines, in the new test module's docstring. `since` does not report them, because `tests/` is
  not a rule home. The three blocks below cover them, one rule each (INV-309). No
  `PROPOSED AMENDMENT` is written: INV-054, INV-101 and INV-420 name Claude's hook events in
  the register's own prose, which no package carries, and none of them requires shipped text
  to use an event name. INV-003 is the invariant the finding was filed under; its wording is
  not touched.

- **DEFERRED INVARIANT (resolved INV-450, registered by the maintainer 2026-11-18).** A fallback's statement about its hook follows the assistant's hook mapping. The rule already shipping, quoted:
    - ⛔ **A fallback says that nothing does a hook's job only where the assistant's mapping has no event for the hook or lists it as advisory, and says that the hook may not run where the mapping has one.** — in `tests/test_hook_statements_hold_on_every_assistant.py`

  Enforced by `tests/test_hook_statements_hold_on_every_assistant.py`.

  **Why it is not an existing invariant:** INV-003 says the bootcamp is consistent, coherent
  and complete, and does not say what a fallback states about its hook. INV-430 says which
  source files may ship to some assistants and not others, and nothing about what a shipped
  fallback says. INV-052 says how a hook is invoked. None of them ties the text of a fallback
  to `hooks.events` and `hooks.advisory`.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — A fallback under `source/hooks/fallbacks/` that says whether a hook does its job MUST say that nothing does it only in the package of an assistant whose `hooks.events` mapping in `hosts/<assistant>/host.json` has no event for that hook or lists the event in `hooks.advisory`. In the package of every other assistant that carries the fallback it MUST say that a hook does the job when it runs and that it may not run. A hook declared on more than one event has no event only when every one of them is null or advisory. Both wordings MUST be followed by the same instruction to the guide, and no package may carry both wordings for one hook. Observed 2026-11-17 (`production-readiness-audit-2026-11-17`, finding 4): four packages said "Nothing checks a write before it happens" although each of those assistants has an event for the write gate. Enforced by `tests/test_hook_statements_hold_on_every_assistant.py`, which builds each package and compares each fallback's statement in `host-rules.md`, and each `host:only` and `host:except` list in the source, with every assistant's mapping. It recognizes the two wordings by their shape and **cannot** establish that a hook runs on a real assistant. (Source: `the-fallback-rules-and-the-ground-rules-state-opposite-facts-about-the-same-hooks`, GitHub issue #29, 2026-11-17.)

- **DEFERRED INVARIANT (resolved INV-451, registered by the maintainer 2026-11-18).** Shared skill text states what a hook does only with a condition. The rule already shipping, quoted:
    - ⛔ **No file under `source/skills/` says without a condition that a hook does something.** — in `tests/test_hook_statements_hold_on_every_assistant.py`

  Enforced by `tests/test_hook_statements_hold_on_every_assistant.py`.

  **Why it is not an existing invariant:** INV-003 does not say how a rule that a hook backs
  on some assistants is to be worded. INV-200, INV-101 and INV-054 each say what one hook
  does, in the register's own prose, and none says how shipped text may speak of a hook on an
  assistant where it does not run.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — A Markdown file under `source/skills/` that says what a hook does MUST say it in a form that holds whether or not a hook backs the rule on the assistant reading it. The rule is stated as the guide's to keep, and the sentence that names the hook's action MUST carry its condition, for example "whether or not a hook backs it on this assistant", "where a hook runs it" or "where it runs". A script MAY be named as the one that acts, because that is true whether a hook or the guide runs it. Observed 2026-11-17 (`production-readiness-audit-2026-11-17`, finding 4): the ground rules said without condition that a hook enforces the write gate, folds the recap and stops containers, in four packages whose `host-rules.md` said that nothing does. Enforced by `tests/test_hook_statements_hold_on_every_assistant.py`, which pins each sentence #29 retired and scans every Markdown file under `source/skills/` for a sentence that says a hook acts and carries no condition. The scan knows a closed list of sentence shapes, so it **cannot** find an unconditional statement worded another way, and it cannot establish that a conditional sentence is true on a real assistant. (Source: `the-fallback-rules-and-the-ground-rules-state-opposite-facts-about-the-same-hooks`, GitHub issue #29, 2026-11-17.)

- **DEFERRED INVARIANT (resolved INV-452, registered by the maintainer 2026-11-18).** Shared text names no hook event, and a package's Markdown names only its own assistant's events. The rule already shipping, quoted:
    - ⛔ **Shared text names no hook event, and the Markdown of a built package names a hook event only when the event is in that assistant's own mapping.** — in `tests/test_hook_statements_hold_on_every_assistant.py`

  Enforced by `tests/test_hook_statements_hold_on_every_assistant.py`.

  **Why it is not an existing invariant:** INV-003 does not name hook events. INV-430 is about
  which files a package carries, and not about a name inside a file every package carries.
  INV-052 fixes how a hook is invoked, and not what shipped text may call its event. No
  registered invariant says that text every package carries may not use one assistant's event
  names.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — A Markdown file under `source/skills/` or `source/hooks/fallbacks/` MUST NOT hold a hook event name from any assistant's `hooks.events` mapping: shared text names a hook by what it does or by its script. A Markdown file in an assistant's built package MUST NOT hold an event name that is in another assistant's mapping and not in its own. The name `Stop` is also an ordinary word, and counts as an event name only in backticks or directly before "hook". `source/hooks/README.md` ships to the Claude package only and keeps Claude's event names. Observed 2026-11-17 (`production-readiness-audit-2026-11-17`, finding 4): shared text named `UserPromptSubmit`, `PreToolUse`, `PreCompact`, `SessionEnd`, `SessionStart` and `Stop` in every package, although the Copilot and Antigravity mappings spell some of those events differently and the Kiro and Antigravity mappings have no event for others. Enforced by `tests/test_hook_statements_hold_on_every_assistant.py`, which takes the names from the mappings on every run. It reads Markdown only, so it **cannot** see an event name in a hook script, the hook adapter or a hook configuration file, where the canonical names are protocol values or the assistant's own by design. (Source: `the-fallback-rules-and-the-ground-rules-state-opposite-facts-about-the-same-hooks`, GitHub issue #29, 2026-11-17.)

- **Commit:** uncommitted

## four-packages-point-at-hooks-readme-md-which-they-do-not-carry

- **Implemented:** 2026-11-17 (issue #26)
- **Files changed:** `source/skills/bootcamp-onboarding/SKILL.md`,
  `source/skills/bootcamp-onboarding/ground-rules.md`, `source/scripts/stop-nudge.py`,
  `source/scripts/feedback-capture.py`, `source/scripts/write-gate.py`,
  `tests/test_partial_shipping_has_a_reason.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it removes pointers at one of the bootcamp's own pages, states the two switches one of the
  bootcamp's own scripts reads, and says what the bootcamp's own write gate blocks. It asserts
  nothing about Senzing. No absence claim about the Senzing MCP server is made, so INV-213's
  `owner-checked:` clause is not owed.
- **Summary:** No shared text points at `hooks/README.md` any more, and the stop-nudge off
  switch is stated in the ground rules, which every package carries. This is finding 1 of
  `production-readiness-audit-2026-11-17`. Before the change, four prose sites and four script
  comment lines named the page in all five packages, while the Copilot, Kiro, ChatGPT and
  Antigravity layouts drop it. The page was also the only place the off switch was documented, so
  those four packages did not say how to turn the nudge off.
  - **The four prose sites.** Each pointer is removed in every package, the Claude package
    included, and no `host:only` block keeps one.
    - `bootcamp-onboarding/SKILL.md`, the resume step: the sentence that sent the reader to
      the page for "each hook's gate and why" now gives the reason. The onboarding preface
      creates the progress file empty, no module is recorded until Bootcamp preparation's
      final write, and each of the four hooks has work to do in that window.
    - `ground-rules.md`, the worked-steer trigger record: the pointer is dropped. The sentence
      already says what `failed-run-net.py` does.
    - `ground-rules.md`, the write-gate bullet under "File placement": "lists everything it
      blocks" pointed at the page. The bullet now says the gate also blocks a file write that
      holds an obvious hardcoded secret, which is the one thing the page said and the bullet
      did not. The rest of the bullet is unchanged, and #29 rewrites it.
    - `ground-rules.md`, the administrative-writes bullet under "Progress and state": the
      "(see …)" pointer is dropped and the line re-wrapped. The claim that no harness setting
      suppresses a write's inline diff keeps its wording. Whether it holds on assistants other
      than Claude was not checked: the issue puts that out of scope.
  - **The four comment lines.** `stop-nudge.py` (two), `feedback-capture.py` and `write-gate.py`
    no longer name the page. Three lose "(hooks/README.md, Gate column)". The fourth, on the
    opt-out gate, now reads "see nudge_disabled() below", the function that reads the two
    switches. No code changed. The issue cites `write-gate.py:35`; the line was at 55 on
    `a465a9f`, and it was found by its text.
  - **The off switch.** One new list item under "Closing questions" in `ground-rules.md`. It
    says the switches apply where the hook that re-opens a turn runs, so it does not say the
    nudge is active: on Kiro that hook runs only if the bootcamper installed the hooks. It
    names no hook event, because the event has no one name across the assistants. It gives
    both switches: the `SENZING_BOOTCAMP_DISABLE_STOP_NUDGE` environment variable set to `1`,
    `true`, `yes` or `on`, and the top-level key `disable_stop_nudge: true` in
    `config/bootcamp_preferences.yaml`. It says how to turn the nudge back on: unset the
    variable, or set the key to `false` or remove it. It cites INV-055.
  - **Left as it is.** `source/hooks/README.md`, every `hosts/*/host.json` and the page's
    `PARTIAL` entry are unchanged, so no package gains or loses a file. The bullet above the
    new item still calls the hook "the plugin's `Stop` hook", and the "File placement" bullets
    still say `PreToolUse`: those event names in shared text belong to #29.
  - **Tests.** `tests/test_partial_shipping_has_a_reason.py` goes from 25 tests to 38.
    - `dropped_references()` takes the partial files from the shipped sets, and for each one
      reads every file of every built package that drops it, looking in the file's bytes for
      the source path and for the path a carrying package uses. The test asserts that all five
      packages were built, that at least one partial file was checked, that the files checked
      are exactly the partial ones, that each is covered by a `PARTIAL` entry and each entry
      has a file checked, and that every dropping package was read in full (INV-265). Six
      partial files are checked today: the five under `commands/` and `hooks/README.md`.
    - A second test holds the issue's first criterion in all five packages: no file names
      `hooks/README.md` except the page itself where a package carries it.
    - Three tests read the ground rules of each built package: both switch names are there;
      one list item holds the variable, the key and its file, the four values and the way
      back; and that item is conditional, names no event from any assistant's mapping and does
      not name the page. The item is read through `tests/_wrapped_text.py` with whitespace
      collapsed (INV-346). A fourth holds the four values against `truthy()` in the script.
    - Negative controls that run on every pass: four on scratch packages (a pointer in a
      skill, a pointer in a script comment, the path a carrier uses, and nothing to report),
      one that writes a pointer into a copy of a built package for each partial file, and two
      for the event and item readers.
    - Negative controls run once, each in a throwaway clone: against `a465a9f` with only the
      new test file, 6 of the 38 tests fail (`FAILED (failures=27)`); with one change made at
      a time on this branch (each of the eight pointers put back, and nine changes to the new
      item), each of 17 mutations fails the module.
  - **Known limits.** The scan finds a path written out in full with forward slashes. It does
    not find a path put together at run time or a file named by its base name alone, and it
    is not the general check that every path a package names resolves inside that package,
    which the issue puts out of scope. The off-switch tests show the switches are named, not
    that a hook reads them on any assistant.
  - **Not observed.** No real assistant read the reworded text or ran the hook. Verified on
    Linux only, with Python 3.12.3. No run on macOS, on Windows or on a real assistant
    happened, so no record is added to any `hosts/<assistant>/checks.json`. The new test code
    is standard library only, compares package paths in posix form and adds no branch on the
    platform (INV-001).
- **Invariants.** Establishes no new invariant (INV-309), and proposes a change to two in
  force. The register is not edited here (INV-365). The change adds no hard-rule line that a
  `conformance.py` view reads: `conformance.py since --since-last-audit` reports none for the
  range. It adds one hard-rule line to the test's docstring, which the first block below
  quotes. INV-430 says which files may be partial and does not say that a package must not
  name one it drops. INV-055 says the opt-out is documented and does not say where, and until
  this change four packages did not document it. Until the maintainer applies the notes
  below, only the test holds either rule. INV-003 is the invariant the finding was filed
  under; its wording is not touched.

- **PROPOSED AMENDMENT to INV-430 — applied 2026-11-18 by the maintainer.**
    - ⛔ **No package names a partial source file it drops.** — in `tests/test_partial_shipping_has_a_reason.py`

  INV-430 requires a recorded reason for a file that ships to some assistants and not others,
  and says outright that its test "does not check that every path a package names resolves
  inside that package". A partial file is the one case where shared text is known to point at
  nothing: text outside a host marker reaches every package, and four packages told the guide
  to read a page they do not carry. Without the note below, a later edit can put such a
  pointer back and contradict no registered rule. Enforced by
  `tests/test_partial_shipping_has_a_reason.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-430** — (⚠️ **Dated note, 2026-11-17 (#26): a package MUST NOT name a partial source file it drops; the rule above is unchanged.** No file in an assistant's package may hold the path of a source file that ships to some assistants and not to that one: neither the file's path under `source/` nor the path a package that carries it uses. This binds Markdown and scripts alike, a comment included. `hooks/README.md` is the standing case and is held more tightly: it ships to the Claude package only, and no file in any package, the Claude package included, may name it except the page itself. Where shared text needs a fact such a file states, it states the fact. Observed (`production-readiness-audit-2026-11-17`, finding 1): four prose sites and four script comment lines named `hooks/README.md` in all five packages while four layouts dropped it. Enforced by `tests/test_partial_shipping_has_a_reason.py`, which takes the partial files from the shipped sets, requires each to be one a `PARTIAL` entry covers, and searches the bytes of every file in each built package that drops one; it fails when no partial file was checked or a package was not built. It **cannot** find a path put together at run time or a file named by its base name alone, and the limit stated above stands: it does not check that every path a package names resolves inside that package.)

- **PROPOSED AMENDMENT to INV-055 — applied 2026-11-18 by the maintainer.**
    - ⛔ **Where the hook that re-opens a turn to ask for a missing closing question runs, the bootcamper can turn it off with either of two switches** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-055 requires "a documented opt-out" and does not say where it is documented. The only
  place was `hooks/README.md`, which ships to the Claude package alone, so the Copilot, Kiro,
  ChatGPT and Antigravity packages carried the switches in a script and documented them nowhere.
  Without the note below, the item can be dropped from the ground rules, or moved back into a
  file only one package carries, and contradict no registered rule. The issue did not ask for
  this block: it is written because the change ships a test that holds more than INV-055
  says. Enforced by `tests/test_partial_shipping_has_a_reason.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-055** — (⚠️ **Dated note, 2026-11-17 (#26): where the opt-out is documented; the two switches above are unchanged.** Both switches MUST be stated in `skills/bootcamp-onboarding/ground-rules.md`, which every assistant's package carries, in one list item: the `SENZING_BOOTCAMP_DISABLE_STOP_NUDGE` environment variable with the values the script reads as on (`1`, `true`, `yes`, `on`), the top-level key `disable_stop_nudge: true` in `config/bootcamp_preferences.yaml`, and how to turn the nudge back on. That item MUST say it applies where the hook that re-opens a turn runs, because hooks do not run on every assistant, and MUST name no assistant's hook event, because the event has no one name. `hooks/README.md` documents the switches too and ships to the Claude package only, so it cannot be the only place. Enforced by `tests/test_partial_shipping_has_a_reason.py`, which reads the ground rules of all five built packages; it **cannot** establish that a hook reads the switches on any assistant. What the script does with each switch is held by `tests/test_stop_nudge_silence_and_opt_outs.py`.)

- **Commit:** uncommitted

## the-feedback-hook-and-the-packager-report-the-bootcamp-version-as-unknown-on-non-claude-packages

- **Implemented:** 2026-11-17 (issue #31)
- **Files changed:** `source/scripts/feedback-capture.py`, `source/scripts/package_bootcamp.py`,
  `source/skills/bootcamp-onboarding/onboarding-flow.md`,
  `tests/test_scripts_report_the_built_version.py` (new),
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it changes which file two bundled scripts read the bootcamp's own version from and what one
  sentence says about the steps that resolve it, and asserts nothing about Senzing. No absence
  claim about the Senzing MCP server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** The feedback hook and the packager now report the version of the package they
  ship in, in every assistant's package. This is finding 4 of `dry-run-2026-11-17` and
  finding 22 of `production-readiness-audit-2026-11-17`. Before the change each script read
  only a manifest path. The hook's path exists only in the Claude package, so in the Copilot,
  ChatGPT, Antigravity and Kiro packages it told the guide "the plugin version, which is Unknown --
  already resolved". The packager's two paths find no manifest in the ChatGPT and Kiro
  packages, so those archives recorded `"plugin_version": "unknown"`.
  - **The order, in both scripts.** `plugin_version()` reads `bootcamp_version` from the
    `bootcamp_host.json` beside the script first. The build writes that file beside both
    scripts in every package, with the version in `source/bootcamp.json`. Then comes the
    manifest lookup the script already had, then the unresolved value.
  - **When the file gives no version.** It is missing, cannot be read, is not valid JSON, is
    JSON that is not an object, or holds no non-empty string under `bootcamp_version`. None
    of these raises, and the script goes on to its manifest lookup.
  - **Unchanged, as the issue decides.** The hook's manifest lookup is still
    `<script dir>/../.claude-plugin/plugin.json`, and the packager's is still
    `<script dir>/../plugin.json`, then `<script dir>/../.claude-plugin/plugin.json`. The hook
    still reports "Unknown" and the packager "unknown". The `plugin_version` key of
    `PACKAGE_MANIFEST.json` keeps its name. Neither script searches for either file: every
    path is fixed from the script's own location (INV-252).
  - **Decided here, because the issue does not say.** A string that is only whitespace counts
    as no version, and a version is reported without the whitespace around it. The hook
    already treated the manifest's version that way.
  - **The sentence.** `onboarding-flow.md` said every other step resolves the version the same
    way as the WELCOME banner, "so all four report one version". It now says that the recap
    header and the recap's provenance block resolve the manifest the same way as the banner,
    and that the feedback entry reads `bootcamp_version` from `bootcamp_host.json` first and
    resolves the manifest only if that file cannot be read. That is what `feedback.md` already
    told the guide. `feedback.md`, `module-completion.md` and `graduation/SKILL.md` are not
    changed, so no other step changes how it resolves the version.
  - **What a bootcamper sees.** In the Copilot, ChatGPT, Antigravity and Kiro packages the hook's
    injected text carries the built version where it said "Unknown". In the ChatGPT and Kiro
    packages `PACKAGE_MANIFEST.json` and the last line of `OPEN_ME_FIRST.md` carry it where
    they said "unknown". Nothing changes in the Claude package. Measured on this branch on
    2026-11-17, by running both scripts from each freshly built package: all ten report the
    version in `source/bootcamp.json`.
  - **Found and not fixed.** A manifest that is valid JSON and not an object makes either
    script exit 1 with an `AttributeError` traceback, because each calls `.get` on what it
    loaded. Reproduced on 2026-11-17 with `[]` as the manifest, on this branch and at
    `257ac1e`. The issue leaves the manifest lookups as they are, so this is not changed. The
    lookup is now reached only when `bootcamp_host.json` gives no version. An issue is drafted
    in the run's handoff and is **not filed**.
  - **Tests.** The new module holds 24 tests. It builds every assistant's package from
    `source/`, taking the assistants from the build's own list (INV-246), and runs both
    scripts from each as their own processes in a scratch project. The hook's injected text,
    and the packager's `PACKAGE_MANIFEST.json`, `OPEN_ME_FIRST.md` and `--dry-run` output, must
    carry the version in `source/bootcamp.json`. The fallback cases run scratch copies of the
    two scripts: fifteen kinds of `bootcamp_host.json` that give no version, each with a
    manifest above the script and without one; the host file against both manifests; each
    script's own manifest lookup; and a `bootcamp_host.json` in six other places and a
    manifest in three, none of which may be read. Those cases hold for every package because
    the code of `plugin_version()` in each built copy is compared with the source's. The text
    checks read the reworded sentence and the three files it names, with whitespace collapsed
    (INV-346).
    Negative controls, each run in a throwaway clone: against `257ac1e` with only the new
    test file, 12 of the 24 tests fail (`FAILED (failures=19)`); with one line of the fix
    changed at a time, each of 18 mutations fails at least one test.
  - **Not observed.** No real assistant ran the hook or the packager. The hook is started
    directly in the tests, and not through an assistant or through the hook adapter that four
    of the packages use, so the tests show what each script writes and not what a guide then
    records. Verified on Linux only, with Python 3.12.3. No run on macOS or on Windows
    happened, so no record is added to any `hosts/<assistant>/checks.json`. The change is
    standard library only and adds no branch on the platform (INV-001).
- **Invariants.** The register is not edited here (INV-365). INV-105 and INV-252 are not
  changed, as the issue decides. The change ships one hard-rule line, in the new test module's
  docstring. `since` does not report it, because `tests/` is not a rule home. The block below
  covers it (INV-309).

- **DEFERRED INVARIANT (resolved INV-453, registered by the maintainer 2026-11-18).** A bundled script that reports the bootcamp's version reads it from the `bootcamp_host.json` beside it first. The rule already shipping, quoted:
    - ⛔ **A bundled script that reports the bootcamp's version reads `bootcamp_version` from the `bootcamp_host.json` beside it before any manifest.** — in `tests/test_scripts_report_the_built_version.py`

  Enforced by `tests/test_scripts_report_the_built_version.py`.

  **Why it is not an existing invariant:** INV-252 says a read of a bundled file resolves
  inside the plugin serving the run and is never found by a search, and gives the order for
  the manifest: the plugin root variable, the skill-relative fallback, then "Unknown". It does
  not name `bootcamp_host.json`, and it does not say which file a script takes the version
  from. INV-105 says the version is shown at the start and recorded in the recap, read from
  the manifest. It says nothing about the feedback hook or the packager. INV-185 is about
  running a bundled script. None of them says that a script reports the built version in every
  assistant's package, and a manifest path alone cannot: the assistants keep their manifests
  in different places.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — A bundled script that reports the bootcamp's version MUST read it first from `bootcamp_version` in the `bootcamp_host.json` the build writes beside that script, so that it reports the built version in every assistant's package. Two scripts report it: `feedback-capture.py`, in the text it injects when the bootcamper asks to give feedback, and `package_bootcamp.py`, as `plugin_version` in `PACKAGE_MANIFEST.json` and on the last line of `OPEN_ME_FIRST.md`. When that file gives no version (it is missing, cannot be read, is not valid JSON, or holds no string under `bootcamp_version` that is more than whitespace) the script MUST NOT raise and MUST go on to its own manifest lookup, at paths fixed from the script's location, and then report its unresolved value ("Unknown" from the hook, "unknown" from the packager), never a guess. A script MUST NOT search the filesystem for either file (INV-252). Observed (`dry-run-2026-11-17`, finding 4; `production-readiness-audit-2026-11-17`, finding 22): reading a manifest path alone, the hook told the guide the version was "Unknown" in the Copilot, ChatGPT, Antigravity and Kiro packages, and the packager recorded "unknown" in the ChatGPT and Kiro packages. Enforced by `tests/test_scripts_report_the_built_version.py`, which runs both scripts from every built package and the fallback cases on scratch copies; it **cannot** establish that a live assistant runs the hook or what a guide then records, and it was run on Linux only. (Source: `the-feedback-hook-and-the-packager-report-the-bootcamp-version-as-unknown-on-non-claude-packages`, GitHub issue #31, 2026-11-17.)

  **Amended at review, 2026-11-18:** the maintainer struck the sentence listing the two scripts
  that report the version.

- **Commit:** uncommitted

## after-graduation-three-hooks-still-treat-the-bootcamp-as-in-progress

- **Implemented:** 2026-11-17 (issue #32)
- **Files changed:** `source/scripts/checkpoint-tick.py`, `source/scripts/precompact-recap.py`,
  `source/scripts/session-end.py`, `source/scripts/module_start_apparatus.py`,
  `source/skills/bootcamp-onboarding/SKILL.md`, `source/hooks/README.md`,
  `tests/test_recap_hooks_stand_down_after_graduation.py` (new),
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it changes what three hook scripts do on a finished bootcamp and what two texts say about
  one helper's callers, and asserts nothing about Senzing. No absence claim about the Senzing
  MCP server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** Once graduation has ended the bootcamp, three hooks no longer keep, fold or
  announce a recap checkpoint, and session end still stops the bootcamp's containers. This is
  finding 8 of `dry-run-2026-11-17` and finding 23 of `production-readiness-audit-2026-11-17`.
  Before the change the three hooks tested only `recap_checkpoint.bootcamp_active()`, which a
  finished project satisfies because its progress file still records a module. A later prompt
  recreated `docs/progress/recap_checkpoint.md` and told the guide to keep it current, and the
  pre-compact hook printed "A Senzing bootcamp is in progress."
  - **Each hook makes its own check.** Each of the three now calls
    `module_start_apparatus.bootcamp_complete()`, as `session-start.py` and
    `failed-run-net.py` do, after its `bootcamp_active()` gate. The flag in either file is
    enough. `recap_checkpoint.bootcamp_active()` is not changed and does not read the flag,
    so its other callers keep their behavior.
  - **`checkpoint-tick.py` stands down whole.** On a finished project it creates no scaffold,
    makes no announcement and gives no missing-record reminder. It writes no file, prints
    nothing on stdout or stderr and exits 0. The check sits after the read of stdin, so the
    hook still drains its payload first.
  - **`precompact-recap.py` neither folds nor prints.** Its `bootcamp_active()` test gains
    `and not module_start_apparatus.bootcamp_complete()`.
  - **`session-end.py` skips only the fold.** The stop stays a statement of the
    `bootcamp_active()` block, outside the completion check. Graduation records completion
    before its own session ends, so a stop gated on completion would leave that session's
    containers running.
  - **What a finished project keeps.** A checkpoint that still holds a narrative is left as it
    is, and so is a scaffold recreated before this fix. No hook removes either one.
  - **No list of callers.** The docstring of `bootcamp_complete()` said the function was
    shared by three named hooks, and step 2 of `bootcamp-onboarding/SKILL.md` named two. Both
    had already left out `failed-run-net.py`. Each now says that every hook that asks whether
    the bootcamp is over uses the one implementation, and names none.
  - **The README rows.** The rows for the three hooks in `source/hooks/README.md` say what
    each does once the bootcamp is complete, and their Gate cells name `bootcamp_complete()`
    after `bootcamp_active()`. The pre-compact row's purpose now also names the reminder the
    hook prints, which the row had left out. Each hook's docstring says the same.
  - **Not changed.** The text under `source/hooks/fallbacks/`, as the issue decides. The
    docstring of `stop-nudge.py` still says the rule is "shared with session start". That is
    a third partial list of callers; the issue names two files, so it is left for a later
    change.
  - **Tests.** The new module holds 33 tests. Each hook runs as its own process in a scratch
    project, with the flag in the progress file, with the flag only in preferences while the
    progress file still records a module, and with both. A finished run must exit 0, write no
    byte to stdout or stderr, and leave every path under the project as it was. Each silent
    case has a twin that is in progress, where the hook still creates the scaffold and
    announces it, folds and reminds, or folds and stops. The stdin case writes a payload
    larger than a pipe buffer and fails if the hook exits before reading it. The container
    cases run the real `session-end.py` in a child process whose CLI lookup and
    `subprocess.run` are replaced first, so they show which commands the hook builds and run
    no container command. The text checks read the callers out of the docstrings and the
    skill, and the README rows against each script's code. Negative controls: in a throwaway
    clone of `726342a` holding only the new test file, 18 of the 33 tests fail
    (`FAILED (failures=31)`). Nine more controls run on every pass, each against a scratch
    copy of the scripts or the text with one earlier line put back.
  - **Not observed.** No real assistant ran these hooks after a graduation, and no container
    runtime ran: the tests show what each script does in a scratch project. Verified on Linux
    only, with Python 3.12.3. No run on macOS, on Windows or on a real assistant happened, so
    no record is added to any `hosts/<assistant>/checks.json`. The change is standard library
    only and adds no branch on the platform (INV-001).
- **Invariants.** Establishes no new invariant (INV-309), and proposes a change to one in
  force. The register is not edited here (INV-365). The change adds no hard-rule line:
  `conformance.py since --since-last-audit` reports none for the range. INV-227's 2026-11-10
  note makes a finished bootcamp a fourth case and says what session start does with one.
  The block below proposes the dated note that would bind these three hooks too. Until the
  maintainer applies it, only the test holds it. INV-101 is unchanged: session end still
  stops the recorded containers while the progress file records a module.

- **PROPOSED AMENDMENT to INV-227 — applied 2026-11-19 by the maintainer.**
    - ⛔ **Once the bootcamp is complete it folds nothing and still stops the containers.** — in `source/hooks/README.md`
    - ⛔ **Once the bootcamp is complete it folds nothing and prints nothing.** — in `source/hooks/README.md`
    - ⛔ **it then creates no checkpoint and gives no reminder** — in `source/hooks/README.md`

  INV-227's dated note of 2026-11-10 says what a finished bootcamp is and what session start
  does with one. It does not say what the three recap hooks do once the bootcamp is finished,
  and INV-101 says session end stops the recorded containers "when the bootcamp is active"
  without saying whether a finished bootcamp counts. Without the note below, a later edit can
  drop a hook's completion check, or move the stop inside it, and contradict no registered
  rule. Enforced by `tests/test_recap_hooks_stand_down_after_graduation.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-227** — (⚠️ **Dated note, 2026-11-17 (#32): on a finished bootcamp the recap hooks stand down, and session end still stops the bootcamp's containers; the four cases and the one implementation above are unchanged.** Once `module_start_apparatus.bootcamp_complete()` is true, `checkpoint-tick.py` and `precompact-recap.py` MUST write no file, print nothing on stdout or stderr and exit 0: no checkpoint scaffold, no announcement, no missing-record reminder, no fold and no "in progress" reminder. `checkpoint-tick.py` MUST still read its stdin to the end first. `session-end.py` MUST skip the fold and nothing else: it MUST still stop each container the progress file records, under `bootcamp_active()`, because graduation records completion before its own session ends (INV-101). Each of the three hooks makes the check itself, after its `bootcamp_active()` gate; `recap_checkpoint.bootcamp_active()` MUST NOT read the flag, and keeps its meaning. A checkpoint that still holds a narrative, and a scaffold already there, are left as they are: no hook removes or folds either. `module_start_apparatus.py` and `bootcamp-onboarding/SKILL.md` step 2 MUST NOT list the callers of `bootcamp_complete()`; each points at the one implementation. Observed (`dry-run-2026-11-17`, finding 8; `production-readiness-audit-2026-11-17`, finding 23): with the flag set, a later prompt recreated the checkpoint scaffold and told the guide to keep it current, and the pre-compact hook printed "A Senzing bootcamp is in progress." The rules above still bind. Enforced by `tests/test_recap_hooks_stand_down_after_graduation.py`, which runs each hook against the flag in the progress file, only in the preferences and in both, each with a twin that is in progress, and with negative controls; it **cannot** establish that a live assistant fires these hooks after graduation or what a real container runtime does, and it was run on Linux only.)

- **Commit:** uncommitted

## powershell-writes-to-a-temp-directory-pass-the-write-gate-on-copilot

- **Implemented:** 2026-11-17 (issue #33)
- **Files changed:** `hosts/_shared/hook_adapter.py`, `hosts/copilot/host.json`,
  `source/hooks/README.md`, `source/scripts/write-gate.py`,
  `tests/test_write_gate_powershell.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it changes how the write gate reads a shell command and which tool an assistant's profile
  declares as PowerShell, and asserts nothing about Senzing. The URL in the new tests,
  `https://mcp.senzing.com/examples/x.py`, is the sample string `tests/test_write_gate_bash.py`
  already uses as a command argument; nothing is fetched and nothing is claimed about what the
  server serves there. No absence claim about the Senzing MCP server is made, so INV-213's
  `owner-checked:` clause is not owed.
- **Summary:** A command sent through a shell tool that an assistant's profile declares as
  PowerShell is now read by PowerShell's rules, and the write gate blocks its top-level output
  targets in system temp or Downloads outside the project, as it already did for a POSIX
  command. This is finding 9 of `dry-run-2026-11-17`. Before the change, the two reported
  commands, `python src\load\load.py > $env:TEMP\o.txt` and `echo hi > C:\Windows\Temp\o.txt`,
  were allowed through the Copilot adapter's `powershell` tool.
  - **The dialect travels with the call.** `hosts/copilot/host.json` gains
    `options.adapter.shell_dialects`, which maps the tool name `powershell` to the dialect
    `powershell`. The build already copies `options.adapter` whole into `bootcamp_host.json`,
    so no build tool changed. `hosts/_shared/hook_adapter.py` looks the tool up there, exactly
    and then lower-cased, and adds a top-level `"shell_dialect": "powershell"` to the canonical
    payload of a shell call from that tool. `tool_name` stays `Bash` and `tool_input` is
    unchanged. A tool the profile does not name gets no field, and no other assistant's
    profile declares one.
  - **One pipeline, two readers.** The second half of `bash_targets()` (the loop over
    redirects and simple commands) is now `token_targets()`, with its body unchanged. A POSIX
    command reaches it through `shlex` as before. A PowerShell command reaches it through the
    new `powershell_tokens()`, which produces the same tokens by PowerShell's rules: a
    backslash is a literal character, the backtick is the escape, a single-quoted string is
    literal, and a double-quoted string is one word whose variables still count. A stream in
    front of a redirect belongs to the operator, `2>&1` and `*>&1` name no file, and a
    here-string's body and a comment are dropped.
  - **The writers.** `POWERSHELL_WRITERS` is the Bash table plus the cmdlets and aliases of
    the issue's table: `Out-File`; `Set-Content` and `Add-Content` (`sc`, `ac`);
    `Tee-Object` (`tee`); `Copy-Item` and `Move-Item` (`cp`, `copy`, `cpi`, `mv`, `move`,
    `mi`); `Invoke-WebRequest` (`iwr`, `curl`, `wget`). Command and parameter names match in
    any case, and `-Name:value` is read. `tee`, `curl` and `wget` are read both as the cmdlet
    alias and as the program, so `curl.exe -o` and `wget -O` are read as on Bash. `cp` and
    `mv` are read as the cmdlet aliases only under PowerShell, because the getopt reading
    takes the last positional and would deny `cp -Destination src\a.txt -Path $env:TEMP\a.txt`.
    A POSIX command never sees the new names.
  - **The locations.** System temp is also `$env:TEMP`, `$env:TMP` and `$env:TMPDIR`, in any
    case, with or without braces. Downloads is reached through `$HOME`, `$env:USERPROFILE`,
    `$env:HOME` or `~`. The directories `location()` lists are unchanged, and `location()`
    itself is untouched, so a target inside the project is still allowed before any temp list
    is consulted. `$null` resolves to no temp location and is allowed.
  - **What is still allowed.** A command with an unbalanced quote, as on Bash: the gate does
    not fail closed on a command it cannot split. A quoted payload such as
    `powershell -Command '…'`, a temp path that is a source, and a target outside the project
    that is not temp or Downloads. A variable other than those named, an expression and an
    abbreviated parameter name are not evaluated. The secret check does not run on a shell
    command, as before.
  - **Where the change goes beyond the issue.** The issue lists `;`, a newline, `|`, `&&` and
    `||` as ending a PowerShell command. The gate also ends one at `&`, `(`, `)`, `{` and
    `}`, so a write inside `if (…) { … }` is read and the words of a source expression in
    parentheses are not counted as positionals. To do that the shared `COMMAND_ENDS` set
    gains `{` and `}`. The POSIX reader never produces either as an operator, so the Bash
    reading is unchanged: every case in `tests/test_write_gate_bash.py` passes with the file
    untouched.
  - **The gate says what it checks.** The gate's docstring and the write-gate row of
    `source/hooks/README.md` name the PowerShell forms. `source/hooks/fallbacks/write-gate.md`
    is not changed: the issue does not list it, and it states the rule for an assistant with
    no hook, with the Bash forms as examples.
  - **Approach.** Two implementations were raced and judged before this run applied one. The
    winner, B, normalizes a PowerShell command into the gate's existing token pipeline; the
    other, A, added a separate PowerShell reader beside the POSIX path. B's patch was made
    against `e90d05a` and applied to `8490ad2` with no conflict. #25 and #47 changed other
    lines of `write-gate.py`, and `powershell_command()` reads the same decoded payload
    `bash_command()` does.
  - **Tests.** The new module holds 40 tests. Each command goes through the Copilot package
    as the build writes it (its `hook_adapter.py`, its `bootcamp_host.json`, its
    `write-gate.py`), in the `preToolUse` payload captured from Copilot CLI 1.0.111 for its
    `bash` tool, with the tool name changed to `powershell`. A denial is compared with the
    whole of `LOC_MSG`, read from the gate's source. The tests send both reported commands;
    each redirect, spaced and attached; 59 generated forms of the cmdlets and aliases into
    temp and into Downloads, and the same 59 inside the project as the negative control; 24
    temp and Downloads spellings, each unquoted and in two double-quoted forms; the in-project
    writes, with a project that lives under the temp directory; and each allowed case with a
    denied control beside it. The Bash test's blocked forms are replayed through Copilot's
    `bash` tool, and a canonical payload with no dialect, a null one and an unknown one is
    read as POSIX. Negative control, run in a throwaway clone of `8490ad2` holding only the
    new test file: `FAILED (failures=297, errors=4)`, in 33 of the 40 tests. The seven that
    pass there pin unchanged behavior.
  - **Not observed.** No payload from Copilot on Windows has been seen. The tool name
    `powershell` comes from `hosts/copilot/host.json`, and the payload shape is the Linux
    `bash` capture with the name changed. No PowerShell ran: the tests show what the gate
    decides for a command string, not what a live PowerShell writes. Verified on Linux only,
    with Python 3.12.3. No run on macOS, on Windows or on a real assistant happened, so no
    record is added to `hosts/copilot/checks.json`. The change is standard library only, runs
    no shell and adds no branch on the platform (INV-001).
- **Invariants.** Establishes no new invariant (INV-309), and proposes a change to one in
  force. The register is not edited here (INV-365). The change adds no hard-rule line:
  `conformance.py since --since-last-audit` reports none for the range. INV-200's 2026-11-06
  note lists what the gate reads on a Bash command, and the block below proposes the dated
  note that would bind the PowerShell reading. Until the maintainer applies it, only the test
  holds it.

- **PROPOSED AMENDMENT to INV-200 — applied 2026-11-19 by the maintainer.**
    - ⛔ **A command sent by a shell tool declared as PowerShell is read by PowerShell's rules and held to the same rule** — in `source/hooks/README.md`

  INV-200's dated note of 2026-11-06 says what the gate blocks and allows on a Bash command,
  and names only POSIX forms. The gate now also reads a PowerShell command, by other rules and
  with other writers. Without the note below, the register does not say which commands get
  that reading, what is blocked on one, or that a payload naming no dialect is read as POSIX
  shell, so a later edit can drop a PowerShell form or read every command both ways and
  contradict no registered rule. Enforced by `tests/test_write_gate_powershell.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-200** — (⚠️ **Dated note, 2026-11-17 (#33): a command from a shell tool declared as PowerShell is read by PowerShell's rules; the Bash reading and the Write/Edit boundary above are unchanged.** An assistant's profile names which of its shell tools is PowerShell (`options.adapter.shell_dialects` in `hosts/<assistant>/host.json`), and the hook adapter passes that on as `shell_dialect` in the canonical payload; `tool_name` stays `Bash`, and a payload that names no dialect MUST be read as POSIX shell. On a PowerShell command the gate MUST block, with the same temp/Downloads message, a top-level output target that resolves to system temp or Downloads outside the project, in each command the line holds: a `>` or `>>` redirect, alone or with a stream in front (`2>`, `2>>`, `*>`, `*>>`); `Out-File`; `Set-Content` and `Add-Content` (`sc`, `ac`); `Tee-Object` (`tee`); the destination of `Copy-Item` and `Move-Item` (`cp`, `copy`, `cpi`, `mv`, `move`, `mi`); and `Invoke-WebRequest -OutFile` (`iwr`, `curl`, `wget`), with `curl.exe -o` and `wget -O` read as on Bash. Command and parameter names match in any case. System temp is also `$env:TEMP`, `$env:TMP` and `$env:TMPDIR`, in any case, with or without braces; Downloads is reached through `$HOME`, `$env:USERPROFILE`, `$env:HOME` or `~`. It MUST allow a target inside the project first, as above, and MUST allow `$null`, a stream merge such as `2>&1`, a temp path that is a source, a non-temp target outside the project, a quoted payload such as `powershell -Command '…'`, a here-string's body, and a command it cannot split. A variable other than those named, an expression and an abbreviated parameter name are not evaluated, and the secret check (INV-109) does not run. Enforced by `tests/test_write_gate_powershell.py`, which sends each command through the built Copilot adapter and **cannot** establish what a live PowerShell writes or what payload Copilot sends on Windows: that payload has not been observed, and no run in `hosts/copilot/checks.json` is on Windows.)

  **Amended at review, 2026-11-19:** the maintainer struck the closing snapshot that the payload had
  not been observed and that no Copilot run was on Windows.

- **Commit:** uncommitted

## three-generator-and-write-gate-messages-mislead

- **Implemented:** 2026-11-17 (issue #47)
- **Files changed:** `source/scripts/generate_recap_pdf.py`, `source/scripts/write-gate.py`,
  `tests/test_certificate_name_source.py`, `tests/test_recap_pdf_guard.py`,
  `tests/test_write_gate.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it rewords one warning, adds one sentence to one block message and adds space under one
  title, and asserts nothing about Senzing. The license-payload pattern the write gate matches
  is unchanged, byte for byte. No absence claim about the Senzing MCP server is made, so
  INV-213's `owner-checked:` clause is not owed.
- **Summary:** Three outputs that pointed the reader the wrong way now say what is true and
  name a next step that works. They are findings 10, 15 and 16 of `dry-run-2026-11-17`.
  - **The unprintable-name warning.** `generate_recap_pdf.py` said the name was "in" the
    recap and said to record it as a `**Bootcamper:**` line, whichever file the name came
    from. The certificate prints the preferences `name:` first and the recap's name only when
    preferences has none, so only the preferences file changes what prints. The warning now
    names the file the name was read from: the `--preferences` path when preferences has a
    name, the input path when it does not. In the first case it says to change the top-level
    `name:` in the preferences file, and in the second to record the name as the top-level
    `name:` there. It still says to ask the bootcamper for the name to print (INV-113). The
    missing-name warning and the NOTE about the two files disagreeing are unchanged.
  - **The fallback's cover.** `render_with_stdlib` advances every text line 14 pt whatever
    its size, so the 14 pt subtitle sat 14 pt under the 22 pt title and touched it. One gap
    token of 12.4 pt now follows the title, which puts the two baselines 26.4 pt apart, 1.2
    times the title size. Measured on one recap before and after the change: page 1 holds the
    same 39 lines, the title is at the same position, and every later line is 12.4 pt lower.
    No other pair of lines changed its distance. The fpdf2 renderer is unchanged.
  - **The write gate's message.** The gate judges the whole payload, so an edit whose
    replaced text holds a secret and whose new text does not is blocked, and was told "Use
    environment variables instead." It is still blocked. Its message is now `SECRET_MSG`
    followed by: "The possible secret is in the text being replaced, not in the new text. To
    take it out of the file, write the whole file again without the secret." The addition is
    made only when the payload parses, its tool name is `Edit`, and `tool_input.new_string`
    is text the secret pattern does not match. A secret in both texts, a secret only in the
    new text, a write, an edit with no `new_string`, and a payload that does not parse all
    get `SECRET_MSG` alone, as before. The hook adapter gives the gate every assistant's
    edit as `Edit` with its new text in `new_string`, so the rule has no per-assistant code,
    and the added sentence names no assistant and no tool.
  - **The inline pattern.** The gate's `re.search(` call moved into a function,
    `holds_secret`, so the same pattern can judge the new text. Its three raw strings and the
    name `data` are as they were, and `tests/test_secret_patterns_are_shared.py` still reads
    the call and finds it identical to `secret_patterns.py`.
  - **What the gate blocks is unchanged.** Exit codes are the same for every payload. One
    blocked case has a longer stderr message.
  - **A limit of the gate's rule, kept as the issue states it.** The addition is decided from
    the new text alone, because the name of the key holding the replaced text differs between
    assistants. An edit whose secret-shaped text is in neither text, in its file path for
    instance, is also told the secret is in the text being replaced.
  - **Tests.** 21 new tests in three existing modules. `tests/test_write_gate.py` gains 12:
    the addition for each of the three secret classes, each case that keeps `SECRET_MSG`
    alone, that the next step named is a write the gate allows, and every edit tool the four
    adapter-run assistants declare, sent through the adapter. `SECRET_MSG` is read out of the
    gate's source, so the tests compare against the gate's own text. The secrets are
    synthetic, built from the shapes the module already used.
    `tests/test_certificate_name_source.py` gains 5: both name sources, the paths given on
    the command line, the absence of the `**Bootcamper:**` instruction, and a control.
    `tests/test_recap_pdf_guard.py` gains 4: they render with `render_with_stdlib`, loaded
    from `source/`, and read the font size and baseline of each page-1 line from the page
    content. Negative control: with the two scripts as they were at `a8b1e5c` and the new
    tests in place, 8 of the 21 fail, and the 13 that pin unchanged behavior pass.
  - **Verified on Linux only**, with Python 3.12.3. No run on macOS or Windows happened and
    no run on a real assistant happened, so no run is added to any
    `hosts/<assistant>/checks.json`. The change adds no branch on the platform (INV-001): the
    paths in the warning are the ones the command line gave, and the tests build the paths
    they expect with `os.path.join`. What the adapter-driven test cannot establish is that an
    assistant's own edit tool sends its new text under a key the adapter knows; it starts from
    one argument shape, not from a captured payload.
- **Invariants.** Establishes no new invariant. The register is not edited here (INV-365).
  The change adds no hard-rule line. Three messages changed; none of them is a rule the
  bootcamp binds later work to.
  - **INV-109, for the maintainer to confirm.** INV-109 says the gate blocks "with
    `SECRET_MSG`". For one blocked case the message is now `SECRET_MSG` followed by one more
    sentence. The issue's decision table rules that INV-109 is untouched, so no
    `PROPOSED AMENDMENT` block is written here. If "with `SECRET_MSG`" is read as "with
    `SECRET_MSG` and nothing after it", INV-109 is owed a dated note, and that is the
    maintainer's call through `/review-invariants`.
- **Commit:** uncommitted

## hooks-and-the-hook-adapter-give-the-same-result-under-a-legacy-code-page

- **Implemented:** 2026-11-17 (issue #25)
- **Files changed:** `source/scripts/write-gate.py`, `source/scripts/stop-nudge.py`,
  `source/scripts/feedback-capture.py`, `source/scripts/session-start.py`,
  `source/scripts/precompact-recap.py`, `source/scripts/recap_checkpoint.py`,
  `source/scripts/module_start_apparatus.py`, `hosts/_shared/hook_adapter.py`,
  `tests/test_hooks_under_a_legacy_code_page.py` (new),
  `tests/test_a_finished_bootcamp_is_never_resumed.py` and
  `tests/test_module_start_reminder.py` (one mutation anchor each),
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it changes how the hook scripts and the hook adapter read and write bytes, and asserts
  nothing about Senzing. No absence claim about the Senzing MCP server is made, so INV-213's
  `owner-checked:` clause is not owed.
- **Summary:** The ten hook scripts and the hook adapter now give the same exit code and the
  same bytes on stdout and stderr whatever encoding Python's standard streams have. Before,
  under a legacy code page, a payload holding a curly quote made the write gate exit 1 where
  it had to block, and the write was then allowed through all four packages that run the
  adapter.
  - **Verified by simulation only.** Every result below comes from running the scripts with
    `PYTHONIOENCODING=cp1252` and again with `PYTHONIOENCODING=utf-8`, on Linux with Python
    3.12.3. No run on Windows happened, and no run on a real assistant happened. No run is
    added to any `hosts/<assistant>/checks.json`. `PYTHONIOENCODING` changes the three
    standard streams only: the encoding `open()` and `subprocess` take from the locale is not
    simulated.
  - **Reading a payload.** `write-gate.py`, `stop-nudge.py` and `feedback-capture.py` read
    stdin as bytes and decode it as UTF-8 with replacement characters. A payload that is not
    valid UTF-8 is then judged as usual, so the write gate still blocks a temp path and a
    secret-shaped write in it. The four hooks that already gave `json.loads` the bytes are
    unchanged.
  - **Writing.** `stop-nudge.py` writes its decision as ASCII-escaped JSON. `session-start.py`
    and `precompact-recap.py` write their plain text, the write gate writes its block message,
    and `recap_checkpoint.py` writes its stderr report, as UTF-8 bytes. The two that share
    `recap_checkpoint.py` use its new `write_utf8`. No message is reworded: the em dashes in
    the resume message and in the container summary stay, and are now bytes `e2 80 94` under
    cp1252 where they were byte `97`. `docker_lifecycle.py` needed no change, because it
    returns the summary and `session-start.py` writes it.
  - **The adapter.** `run_script` gives each script ASCII JSON as bytes, reads its output as
    bytes and decodes it as UTF-8 with replacement characters, so the exit code is always
    used. `write_result` writes ASCII-escaped JSON, and writes the `text` dialect's context
    and every denial reason as UTF-8 bytes through a new `write_text`.
  - **Files that are not valid UTF-8.** A transcript is unreadable to `stop-nudge.py`, as a
    missing one is, so the hook stays silent. The preferences file is read with replacement
    characters, so `disable_stop_nudge: true` still holds. An `event-data` transcript is
    unreadable to the adapter's `final_message`, as it already was to `canonical_transcript`.
  - **Decided here, because the issue names the rule and not these three places.** Each
    follows from "JSON is ASCII-escaped" or from "its ASCII keys are still read", and each has
    its own test and negative control. (1) The payload the adapter hands a script is ASCII
    JSON. (2) So is the adapter's canonical copy of an `event-data` transcript. A lone
    surrogate, which is valid JSON and cannot be encoded as UTF-8, failed both writes and
    ended the event quietly: measured before the change, a temp-path write was allowed through
    the Copilot package when the transcript held one. (3) `module_start_apparatus.py` reads
    `bootcamp_complete` from the preferences file with replacement characters, as the stop
    nudge reads its opt-out from the same file, so a finished bootcamp is not nudged.
  - **Compatibility.** Exit codes and the parsed content of every result are unchanged under
    UTF-8. The bytes of JSON results change, because non-ASCII characters are now escaped. No
    existing test compared those bytes. Two tests that mutate `session-start.py` to prove a
    guard fails now name the `write_utf8` call where they named `print`; the mutations are the
    same.
  - **Unchanged.** Hook commands, payload shapes and `bootcamp_host.json`. The hooks and the
    adapter are standard-library Python, invoked as before (INV-052), and the change adds no
    branch on the platform (INV-001).
  - **Found and not fixed.** `docker_lifecycle.py`'s `_run` decodes a container CLI's output in
    the locale's encoding and catches no decode error, so `session-start.py` exits 1 with a
    traceback when that output cannot be decoded. Reproduced on 2026-11-17 with a stand-in
    `docker` on `PATH`. The simulation cannot see it and the issue does not name it. An issue
    is drafted in the run's handoff and is **not filed**.
  - **Tests.** The new module holds 24 tests. Each starts a hook script from `source/scripts/`,
    or the adapter of a freshly built Copilot, ChatGPT, Antigravity or Kiro package, as its own
    process under both encodings and compares exit code, stdout bytes and stderr bytes. The
    denied writes use the tool name each package's `tool_categories` maps, and each denial and
    each context is read in that package's own result dialect. Negative controls, each run in
    a throwaway clone: against the scripts at `1f7c4d9`, 19 of the 24 tests fail
    (`FAILED (failures=47, errors=2)`); with one earlier line restored at a time in the fixed
    scripts, each of 17 mutations fails at least one test. Two changes have no failing
    control, because the text they write is ASCII today: the write gate's block message and
    the pre-compact reminder.
- **Invariants.** The register is not edited here (INV-365). The change ships one hard-rule
  line, in the new test module's docstring. `since` does not report it, because `tests/` is
  not a rule home. The block below covers it.

- **DEFERRED INVARIANT (resolved INV-454, registered by the maintainer 2026-11-19).** A hook script and the hook adapter give the same result whatever Python's I/O encoding is. The rule already shipping, quoted:
    - ⛔ **A hook script and the hook adapter give the same exit code and the same bytes on stdout and stderr whatever Python's I/O encoding is.** — in `tests/test_hooks_under_a_legacy_code_page.py`

  Enforced by `tests/test_hooks_under_a_legacy_code_page.py`.

  **Why it is not an existing invariant:** INV-001 names the three platforms and says nothing
  about how a hook reads or writes text. INV-052 says how a hook is invoked: a Python 3
  script, named in a quoted `command`. INV-055 says the stop nudge has an opt-out, and not
  that the opt-out survives a preferences file saved in another encoding. INV-200 and INV-109
  say what the write gate blocks, and not that the block survives a payload the console's
  encoding cannot decode. None of them says that a hook's result is independent of the
  encoding of Python's standard streams.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — Every hook script `source/bootcamp.json` names, and the hook adapter `hosts/_shared/hook_adapter.py`, MUST give the same exit code and the same bytes on stdout and stderr whatever encoding Python's standard streams have. A hook payload MUST be read as bytes and decoded as UTF-8. JSON a hook or the adapter writes MUST be ASCII-escaped, and plain text and stderr MUST be written as UTF-8 bytes. Text that is not valid UTF-8 MUST NOT produce a traceback and MUST NOT lose a block: a payload and a script's output are decoded with replacement characters, a transcript is treated as unreadable, and the ASCII keys of `config/bootcamp_preferences.yaml` are still read. The adapter MUST use a script's exit code whatever that script wrote. Enforced by `tests/test_hooks_under_a_legacy_code_page.py`, which runs the scripts and each built package's adapter with `PYTHONIOENCODING=cp1252` and with `PYTHONIOENCODING=utf-8`, and **cannot** establish behavior on Windows, behavior on a real assistant, or anything about the encoding `open()` and `subprocess` take from the locale. (Source: `hooks-and-the-hook-adapter-give-the-same-result-under-a-legacy-code-page`, GitHub issue #25, 2026-11-17.)

- **Commit:** uncommitted

## the-cited-or-deferred-gate-checks-outside-the-corpus-lines-against-truncated-text

- **Implemented:** 2026-11-17 (issue #49)
- **Files changed:** `tests/test_new_hard_rules_are_cited_or_deferred.py`,
  `tests/test_the_gate_checks_outside_lines_at_their_source.py` (new),
  `tests/test_since_states_its_corpus.py` (one test, for the new return shape),
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-17 against the change itself:
  it decides which report lines a test module checks and what text it checks them against, and
  asserts nothing about Senzing. No absence claim about the Senzing MCP server is made, so
  INV-213's `owner-checked:` clause is not owed.
- **Summary:** The cited-or-deferred gate now checks every line `conformance.py since` reports,
  the `+` lines inside the Markdown corpus and the `!` lines outside it, in every range, and
  tests each one against its whole source line. `conformance.py` is unchanged, and nothing in
  a built package changes.
  - **The heading is kept.** `outside_lines` returns `(heading, line)` pairs, the shape
    `parse_since` already uses for `+` lines. The heading is the path on the `<path>  (<n>)`
    line `since` prints above each file's `!` lines.
  - **One lookup.** `_full_source_line` serves both populations. A source line matches when,
    with its leading whitespace removed, it starts with the reported text, so an indented
    line is found. Before, the raw line was compared with text `since` had stripped, and no
    indented line matched in either population.
  - **The fallback.** The display text is tested instead when no single source line can be
    named: no heading above the line, a file that is missing or unreadable, no matching line,
    or more than one distinct matching line. A cited rule can be flagged that way. An uncited
    rule never passes. Before, the first match was taken, so an uncited rule could be tested
    against a longer, cited line that starts with the same words.
  - **Every range.** Both populations are checked before any skip. A range holding `+` lines
    and an uncited `!` line now fails; before, the `+` line switched the outside check off.
    One failure names the unaccounted lines of both populations.
  - **Decided here, because the issue allows more than one reading.** Two matching lines are
    distinct when they differ after leading and trailing whitespace is removed, so the same
    rule at two indentations is one line. The check also runs before the `SUSPECT-REF` skip:
    a widened range holding only an uncited `!` line now fails, where it skipped before. The
    breakdown line on stderr gains the number of outside lines checked, a zero included.
    Recorded on the issue as its Clarifications comment.
  - **Unchanged.** A range holding only accounted-for `!` lines still ends in the skip that
    says "Accounted for, NOT verified", and an empty range still skips as an empty range.
  - **Not done.** The gate does not compare the number of `!` lines it read with the count on
    the `OUTSIDE the corpus` line. The issue does not ask for it.
  - **Measured on this branch, 2026-11-17.** `since --since-last-audit` reports 0 lines added
    and 0 outside the corpus since `ffc5f4e`, so the live gate skips as an empty range and the
    fixtures carry every case. The one hard-rule line in `hosts/kiro/host.json` has its first
    citation 624 characters into the text `since` reports, past the 110 it displays; a range
    holding only that line now comes out with no line unaccounted for.
  - **Tests.** The new module holds 47 tests. It points the gate at throwaway trees with their
    own ledger and runs the gate's own parser, lookup, predicate and test method over `since`
    reports for them. One class runs `conformance.py since` itself over a throwaway git
    repository and requires the gate to read the hand-built reports exactly as it reads the
    real one. Another reads the real `hosts/kiro/host.json`. Negative controls, each run and
    then reverted: the old lookup (30 failures, 1 error), `!` lines tested as displayed
    (22 failures), `!` lines checked only in a range with no `+` line (5 failures), the
    heading dropped (18 failures, 1 error), the `SUSPECT-REF` skip ahead of the check
    (1 failure), and the first of several matches taken (4 failures).
- **Invariants.** The register is not edited here (INV-365). The change ships one hard-rule
  line, in the gate's docstring. `since` does not report it, because `tests/` is not a rule
  home. The block below covers it.

- **DEFERRED INVARIANT (resolved INV-455, registered by the maintainer 2026-11-19).** The cited-or-deferred gate checks every line `since` reports, in every range, at its source line. The rule already shipping, quoted:
    - ⛔ **Every line `since` reports, `+` or `!`, is checked in every range, at its whole source line.** — in `tests/test_new_hard_rules_are_cited_or_deferred.py`

  Enforced by `tests/test_the_gate_checks_outside_lines_at_their_source.py`.

  **Why it is not an existing invariant:** INV-282 says how a guard derives its matcher and
  names the gate as one of its enforcers. INV-431 says `since` reports a hard rule added under
  `hosts/` or `tools/bootcamp_build/`. INV-308 says a tool reports what it could not verify.
  INV-183 is the duty to cite at the rule's own line. None of them says that the gate checks
  the lines `since` marks `!`, that it does so in a range that also holds `+` lines, or which
  text a reported line is tested against.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — The cited-or-deferred gate, `tests/test_new_hard_rules_are_cited_or_deferred.py`, MUST apply its check to every hard-rule line `conformance.py since` reports: the lines marked `+`, inside the Markdown corpus, and the lines marked `!`, outside it. It MUST do so in every range, including a range that holds both kinds and a range whose ref was widened, and before any skip. It MUST test each line against its whole source line and not against the 110-character text `since` displays. The source line is found in the file `since` lists the line under, and a source line matches when, with its leading whitespace removed, it starts with the displayed text. When no single source line can be named (no file heading, a file that is missing or unreadable, no matching line, or more than one distinct matching line), the gate MUST test the displayed text instead, so that a cited rule may be flagged and an uncited rule never passes. Enforced by `tests/test_the_gate_checks_outside_lines_at_their_source.py`, which runs the gate over fixture trees and **cannot** establish that a cited invariant governs the rule beside it, that `since` reports every rule a range adds, or that the gate read as many `!` lines as `since` counted. (Source: `the-cited-or-deferred-gate-checks-outside-the-corpus-lines-against-truncated-text`, GitHub issue #49, 2026-11-17.)

- **Commit:** uncommitted

## auto-test-2026-11-17

**Not a spec** — a dated record of an `/auto-test` run, **unattended**: the maintainer started
it and was away. The MCP probe only; no walk was asked for, so none ran.

- **Implemented:** 2026-11-17 (**0 BREAKING, 10 WATCH, 14 INFO; nothing fixed; filed on
  2026-11-17 as #50**)
- **Files changed:** this record only. The baseline `mcp-snapshot.json` was not refreshed:
  accepting a server change is the maintainer's decision.
- **MCP re-check:** Senzing MCP server 1.46.1, 2026-11-17, by `mcp_probe.py` through
  `autotest.py` at `bdd9d19`. `submit_feedback` and `download_resource` are blocked by flag.
  Outcome: no value the bootcamp sends is rejected and the static contract in
  `tests/test_mcp_call_contracts.py` holds; the server's prose has changed since the baseline.
- **Summary:** No regression detected by the probe. No interaction invariant was checked, and
  phase 3 with the maintainer is not yet done.
  - **WATCH, server prose changed since the committed baseline, each to be re-read:** the
    server `instructions` text; the descriptions of `find_examples`, `get_sdk_reference`,
    `mapping_workflow`, `reporting_guide`, `sdk_guide` and `search_docs`; and the
    `get_capabilities` response, whose `common_confabulations` feed `CONFABULATIONS`.
    `dry-run-2026-11-17` findings 6 and 11 are two places where that prose moved under
    shipped text.
  - **WATCH, `silent-accept`, known since 2026-07-27:** `search_docs.category` accepts a
    nonsense value without an error, so a typo returns wrongly scoped results. Server side.
  - **WATCH, `contract-stale`:** `CONTRACT_VERIFIED_ON` is 2026-08-12, 97 days old against a
    limit of 90. Re-verify and bump it.
  - The full report is `~/senzing-autotest/reports/20261117-091143-terse.json`, outside this
    repository.
- **Filed 2026-11-17** as #50, after the maintainer's yes (INV-314): re-read the changed
  prose, re-verify the contract and refresh the baseline.
- **Invariants.** This record establishes no invariant and queues no block.
- **Commit:** 34911be

## dry-run-2026-11-17

**Not a spec** — a dated record of a dry run, phases 1 and 2, **unattended**: the maintainer
started it and was away. Phase 3 was not run.

- **Implemented:** 2026-11-17 (**18 findings recorded below; none fixed; 16 filed on 2026-11-17 as the
  issues named under "Filed"; four upstream messages drafted, none sent**)
- **Files changed:** this record only.
- **MCP re-check:** Senzing MCP server `sz-mcp-coworker` 1.46.1, 2026-11-17, docs index built
  2026-11-14. Tools called, read-only: `get_capabilities`, `search_docs`, `get_sdk_reference`,
  `sdk_guide`, `find_examples`, `generate_scaffold`, `mapping_workflow` (synthetic labels, no
  data), `explain_error_code`, `get_sample_data`, `analyze_record`, `reporting_guide` (no
  content call). `submit_feedback` and `download_resource` were never called. Outcome by
  finding below: two shipped claims are contradicted by the server, several rationales no
  longer reproduce, and the calls the bootcamp makes are still accepted.
- **Baseline.** Branch `1-docktermj-5` at `ffc5f4e`, tree clean, suite green at
  `Ran 9601 tests`, `OK (skipped=13)`.
- **Environment.** Present: the `senzing` package, `/opt/senzing/er/lib/libSz.so` (loads only
  with `LD_LIBRARY_PATH` set, on this machine), `fpdf2` 2.8.5, `pdftoppm`, `docker`,
  Google Chrome, `ffmpeg`. Absent: `imageio_ffmpeg`, `chromium`. No container was started.
- **Phase 1, verified correct.** Every `action=`, `topic=`, `workflow=`, `platform=` and
  `category=` literal in `source/` is valid on the server. `mapping_workflow` start and
  advance, its enforcement notice, `sdk_guide` install, configure and load, `get_sample_data`,
  `generate_scaffold` initialize, the why-key fields, and `explain_error_code` for 7426,
  SENZ7221 and SENZ9000 are as the shipped text states. No `add_data_source` or `G2Engine`
  appears in shipped text. `hosts/` holds no MCP call text.
- **Phase 1, the dated negatives.** `coverage_reports.py negatives --server 1.46.1` lists 40
  markers, all due; `unmarked` lists none. Re-asked: 1 false (finding 2), 26 hold, 7 hold in
  part, 4 are stale beyond a wording drift (`ground-rules.md:629`, `phaseD-validation.md:504`,
  `visualization-api-reference.md:516`, `phase2-data-mapping.md:876`), 2 were not re-asked
  (`ground-rules.md:1056`, `:1083`). ⚠️ Every `search_docs` re-ask read the top 3 to 5 hits,
  not the default 10, so a "holds" here is weaker than the marker's own check.
- **Phase 2, verified correct.** All eleven Claude hook entries and every adapter event on the
  four other assistants are silent outside a bootcamp. The write gate held on about 75 cases.
  The fold hooks are idempotent. The recap PDF rendered with fpdf2 at 36 pages with 13 of 13
  images, and its pages were looked at; a Latin name with accents renders, and a CJK name falls
  back with a warning. The video, screenshot, discoveries and packaging scripts ran. With
  `LD_LIBRARY_PATH` set, the real engine loaded four records into a scratch SQLite database and
  the visualization server answered every endpoint on 127.0.0.1.
- **Findings, most serious first. All open; see "Filed" below.** P1 is phase 1, P2 is phase 2.
  1. **P2-F1. Three hooks and the adapter fail under a Windows legacy code page.** Simulated
     with `PYTHONIOENCODING=cp1252`; not run on Windows. `write-gate.py:47`,
     `stop-nudge.py:233` and `feedback-capture.py:52` read stdin as text, so a payload holding
     a curly quote raises `UnicodeDecodeError`; the write gate then exits 1 where it should
     block, and through the Copilot adapter the write is allowed. `stop-nudge.py:303` cannot
     print 👉. `hosts/_shared/hook_adapter.py:402-404` loses the session-start context.
     `checkpoint-tick.py:197` already reads bytes for this reason. Verdict: plugin.
  2. **P1-F3. A shipped negative is false.** `module-02-sdk-setup/SKILL.md:1879-1884` says a
     `search_docs` query for the record limit returns EULA prose with no figure. The top hit is
     now the FAQ "What is the 500 record limit…". The routing to `sdk_guide` still works; the
     stated reason does not. `tests/test_record_limit_negative_is_rescoped.py` and
     `tests/test_prescribed_search_queries.py:712` pin the retired wording. Verdict: plugin.
  3. **P1-F1. "Preview Release — Unsupported" is relayed as fact and the server no longer
     carries it.** `module-02-sdk-setup/SKILL.md:676-682` (also `:671`, `:706`). The Scoop
     bucket README came back in full with no such notice; for the Homebrew tap only the
     prescribed query's top four hits were read.
     owner-checked: `search_docs` is the corpus route for both READMEs and the one the text
     names — the Scoop README returned whole, without the notice; `sdk_guide(topic='install')`
     for `macos_arm` and `windows` carries no such wording. `tests/test_sdk_update_offer.py`
     pins the retired wording. Verdict: plugin; the Homebrew half needs one more read.
  4. **P2-F2. On the four non-Claude packages the feedback hook says the version is
     "Unknown"**, and the packager records "unknown" on ChatGPT and Kiro.
     `feedback-capture.py:39-43` and `package_bootcamp.py:377` look for a Claude manifest
     path; `bootcamp_host.json` beside each script carries the version. Verdict: plugin.
  5. **P1-F2. The server indexes the bootcamp's own repositories.**
     `find_examples(query='multi-source')` returns only two bootcamp `CHANGELOG.md` files, and
     a `search_docs` query ranks a bootcamp script first. No shipped text says a hit from a
     bootcamp repository is not Senzing evidence. The marker at
     `phaseC-multi-source.md:214` still holds; its rationale does not. Verdict: both.
  6. **P1-F5. `get_sdk_reference(topic='flags', filter=<method>)` changed shape.** It returns
     lines of text under group headers, with no `source_file`, and points at a `flag_details`
     topic that no shipped file names. `phaseD-validation.md:492-495`,
     `ground-rules.md:819-822`, `phase2b-discover.md:34-36`. Verdict: plugin.
  7. **P1-F4. That compact list renders "depends on" and "member of" as `NAME = X`**, which
     reads as a definition; `phase1-query-visualize.md:317-322` sends the guide there for the
     opposite lesson. Verdict: both.
  8. **P2-F3. After graduation, three hooks still treat the bootcamp as in progress.**
     `checkpoint-tick.py:204`, `precompact-recap.py:18` and `session-end.py:21` test
     `bootcamp_active()` and not `bootcamp_complete()`, so a later prompt recreates the recap
     checkpoint. Verdict: plugin.
  9. **P2-F4. PowerShell writes to a temp directory pass the write gate on Copilot.**
     `hosts/copilot/host.json:68` maps `powershell` to the shell tool, and
     `write-gate.py:180` and `:319` parse POSIX shell only. Verdict: plugin.
  10. **P2-F5. The unprintable-name warning names the wrong file.**
      `generate_recap_pdf.py:4688-4692` says to fix the name in the recap; only the preferences
      file changes the certificate. Verdict: plugin.
  11. **P1-F6. The mixed-type rationale is stale** (`phase2-data-mapping.md:595-602`): the
      server no longer declares `record_type` as an enum and now says to send the dominant
      type itself. The guidance is still right. Verdict: plugin.
  12. **P2-F7. Three gaps in what the packager promises**: symlinked directories are left out
      and not named (`package_bootcamp.py:247`); UTF-16 text is not scanned for secrets
      (`:346`); and the `share` profile carries the feedback file and the recap checkpoint,
      which the consent question does not name. Verdict: plugin; the third is a design call.
  13. **P2-F6. The stop nudge prints a traceback on an undecodable transcript**
      (`stop-nudge.py:171` catches `OSError` only). Verdict: plugin.
  14. **P1-F7. A consequence the text calls observation-only is now documented**
      (`phase2-data-mapping.md:865-873`). Verdict: plugin, low.
  15. **P2-F8. In the stdlib PDF fallback the page-1 title and subtitle touch**
      (`generate_recap_pdf.py:4074-4075`). Verdict: plugin, cosmetic.
  16. **P2-F9. The write gate blocks an Edit that removes a secret**, with a message telling
      the guide to do what it is doing (`write-gate.py:421-427`). Verdict: plugin, low.
  17. **P1-F8. Two server tools disagree on the Las Vegas source count** (11 against 10). The
      bootcamp hardcodes neither. Verdict: mcp-server.
  18. **P1-F9. Two server documents disagree on the Java jar name** (`sz-sdk-java.jar` against
      `sz-sdk.jar`). The bootcamp uses the second only. Verdict: mcp-server.
  - **Stale wording, claim still true:** `module-02-sdk-setup/SKILL.md:1649` and `:2381`,
    `module-05-data-quality-mapping/SKILL.md:97`, and two quotations of server text at
    `phase2-data-mapping.md:190-191` and `:398` that the server has reworded.
  - **Confirmed by execution from `production-readiness-audit-2026-11-17`:** its findings 3
    (slash command in the session-start message), 17 (the adapter half) and 18.
- **Upstream messages, drafted and not yet sent — each needs maintainer approval.** Four: on the flags list (finding 7), the indexed bootcamp repositories
  (finding 5), the source count (finding 17) and the jar name (finding 18). Findings 5 and 7
  are `both`, so their messages belong inside a GitHub issue; 17 and 18 are `mcp-server`.
  Upstream: not yet sent — needs maintainer approval. The drafted text, as of server 1.46.1:
  - **Flags list (finding 7).** "`get_sdk_reference(topic='flags', filter=<method>)` (tried
    with export_json_entity_report, why_records, find_network_by_entity_id) returns one line
    per flag, and the tool description says composites are shown as `NAME = A|B|C`. Several
    lines use `=` for relationships that are not composites:
    `SZ_INCLUDE_MATCH_KEY_DETAILS = SZ_ENTITY_INCLUDE_ALL_RELATIONS` (the row for that flag
    says it 'is dependent on using one of' the relations flags) and
    `SZ_ENTITY_INCLUDE_RECORD_JSON_DATA = SZ_RECORD_DEFAULT_FLAGS` (the row says 'Member of').
    A reader takes these as definitions and may pass the dependent flag alone. The export
    listing also carries `SZ_EXPORT_INCLUDE — (undocumented)` and `SZ_ENTITY — (undocumented)`,
    which look like name prefixes. Suggest a distinct marker for 'requires' and 'member of'."
  - **Indexed bootcamp repositories (finding 5).** "The example and docs corpus includes
    Senzing bootcamp plugin repositories. `find_examples(query='multi-source')` returns only
    two results, both CHANGELOG.md files from those repositories, one with provenance
    'official'. `search_docs(query='NEED_REEVALUATION how entity final state')` ranks a
    bootcamp helper script first. These are teaching-plugin housekeeping files, not Senzing SDK
    examples, and a client that treats this server as its source of Senzing facts can be handed
    its own text. Suggest excluding these repositories, or at least their changelogs and
    non-SDK scripts."
  - **Source count (finding 17).** "`get_capabilities` describes the las-vegas dataset as
    '11 sources', while `get_sample_data(dataset='list')` names 10 and
    `get_sample_data(dataset='las-vegas', source='list')` returns 'Found 10 sources'."
  - **Jar name (finding 18).** "The anti-patterns article 'Ecosystem and Dependencies' shows
    artifactId `sz-sdk-java` and `/opt/senzing/er/sdk/java/sz-sdk-java.jar`. The Java SDK
    reference served by search_docs shows artifactId `sz-sdk` and
    `${SENZING_PATH}/er/sdk/java/sz-sdk.jar`, and the sdk_guide install gotchas for macos_arm
    and windows also use `sz-sdk.jar`. One of the two is wrong."
- **Filed 2026-11-17**, after the maintainer's yes to the whole list shown in one message
  (INV-314). By finding number: 1 and 13 are #25; 2 and 3 are #35; 4 is #31; 5 is #37; 6 and 7
  are #36; 8 is #32; 9 is #33; 10, 15 and 16 are #47; 11, 14 and the stale wording are #38; 12
  is #46. Findings 17 and 18 are the server's alone and have no issue: each is an upstream
  draft above, not yet sent. The drafts for findings 5 and 7 are named in #37 and #36.
- **Invariants.** This record establishes no invariant and queues no block.
- **Coverage limits.** ⛔ Phase 3 was not run, so the conversational layer is untested.
  Phase 1 did not reach `reporting_guide` content (Modules 6 and 7), `mapping_workflow` steps 4
  to 8, several `sdk_guide` and `generate_scaffold` topics, or about 25 prescribed
  `search_docs` queries. Phase 2 ran no real assistant, no Windows or macOS machine and no
  container; findings 1 and 9 are simulations.
- **Mistakes in this run.** Both phases were run by agents under a no-change limit, so no
  finding was drafted here as it was found; this entry was written from their reports
  afterwards, and nothing was re-run by the lead. Phase 1's re-asks were looser than the
  markers in three ways its report lists. Phase 2's scratch loader was written from memory,
  not from the server.
- **Commit:** bdd9d19

## production-readiness-audit-2026-11-17

**Not a spec** — a dated record of an audit run, **unattended**: the maintainer started it and
was away. It follows the six issues merged on 2026-11-16 (#9 to #14) and the invariant review
that registered INV-428 to INV-432.

- **Implemented:** 2026-11-17 (**33 findings recorded below; none fixed; all filed on 2026-11-17 as the
  issues named under "Filed"**)
- **Files changed:** this record only.
- **MCP re-check:** n/a (no Senzing fact). Every finding is internal consistency, and no
  Senzing MCP tool was called. No absence claim is made about the Senzing MCP server, so
  INV-213's `owner-checked:` clause is not owed. Findings that would rest on what an
  assistant other than Claude does are listed as not checked, not asserted.
- **Baseline.** Branch `1-docktermj-5` at `419de72`, tree clean.
  - **Suite green:** `Ran 9601 tests`, `OK (skipped=13)`.
  - `citations.py verify` clean at 430 invariants; `bootcamp_build check` OK;
    `coverage_reports.py shipped` lists nothing; `pending_invariants.py list` shows
    `pending: 0`, three held.
  - `since --since-last-audit` resolved `dc79183` from `production-readiness-audit-2026-11-16`,
    for the first time: 2 hard-rule lines added in the corpus, both cited at the line
    (INV-427, INV-308), and 6 outside it, each cited (INV-431, INV-432, INV-308, INV-252).
    `reverse-check` says `NOT CLEAN` for one reason: one of the two lines is on the maintainer
    surface, which `per-rule` does not read.
  - Reachable here: `fpdf2`, `pdftoppm`, `docker`, Google Chrome. Not found: `chromium`.
- **Scope, chosen deliberately.** Not a full forward sweep. Three read-only sweeps, each
  re-verified, and the lead read the most serious findings against the files again:
  1. forward, over the invariants the six merges touched (INV-114, 247, 252, 426 to 432), in
     all five built packages and the site pages;
  2. the five packages side by side: file lists, rendered differences, cross-references,
     install pages, hooks, and the layout documents;
  3. what the previous audit skipped: the per-module outcome blocks (INV-028 to INV-050), 38 of
     the 95 enumerating invariants, duplicated passages and the heaviest files.
- **Verdict by property.**
  - **Consistent:** no. Shared text states one assistant's facts in all five packages (A2-02,
    A2-03, A2-04, A2-05, F2, F4).
  - **Coherent:** mostly. Two wrong or stale citations (F5) and several drifted restatements
    (A3-5, A3-6, A3-7).
  - **Complete:** no. Four packages point at a file they do not carry (A2-01), and one step
    assumes a choice no step makes (A3-2).
  - **Concise:** not a verdict. One duplicated deliverable found (A3-10); file sizes are
    unchanged in kind from the previous audit.
- **Verified correct.**
  - INV-028 to INV-049: every outcome is produced where the invariant, as amended, says; the
    banners, journey map, stage table and module list are byte-identical across packages.
  - INV-247: no non-Claude package names a Claude control or "Don't show again", apart from
    F6; both rules read as complete sentences in all five.
  - INV-428, INV-429, INV-426, INV-430, INV-432 and the INV-114 and INV-252 notes hold at
    every site found. `options.skill_location_sources` matches `hosts/kiro/checks.json`.
  - 38 enumerating invariants match what ships: INV-001, 016, 029, 047, 048, 057, 065, 074,
    094, 099, 103, 107, 133, 137, 140, 141, 155, 157, 195, 248, 249, 255, 260, 281, 340, 342,
    354, 367, 368, 375, 413, 419, 426, 431, and INV-050 except A3-3.
  - Every other relative path, anchor and `file.md → "Heading"` reference resolves in all five
    packages; each install page's verification note matches its `checks.json`.
- **Findings, most serious first. All open; each is filed, see "Filed" below.** Ids are the sweep's own: A2 is the
  cross-package sweep, A3 the outcome and enumeration sweep, F the forward sweep.
  1. **A2-01. Four packages send the guide to `hooks/README.md`, which they do not carry.**
     `hosts/{copilot,kiro,chatgpt,antigravity}/host.json:28` maps it to null, and
     `source/skills/bootcamp-onboarding/SKILL.md:77` and `ground-rules.md:408`, `:886` and
     `:1271` name it in every package. It is also the only place the stop-nudge off switch is
     documented. The recorded reason for the drop does not cover the references.
  2. **A2-02. Every package states one assistant's shell as the guide's shell.**
     `ground-rules.md:1134-1135` says a guide-run block runs "with its Bash tool" in "the
     guide's POSIX shell, which on Windows is Git Bash", and 55 stamps repeat it. The hosts'
     own profiles name the shell tool `bash`, `execute_bash` and `run_command`, and Copilot's
     lists a PowerShell tool. INV-163 registers the sentence with no assistant scope. What
     shell each assistant uses on Windows was not checked.
  3. **A2-03 and A3-1, found twice. Slash commands are named to bootcampers on four assistants
     that ship no command.** 28 mentions per non-Claude package, among them the line
     `graduation/SKILL.md:1943` pins verbatim ("Run `/package-bootcamp` anytime…"), which
     INV-057's 2026-11-10 note pins in that form. Every `host.json` declares `command_prefix`
     (`$` on ChatGPT) and nothing uses it. Whether typing the command works on those
     assistants was not checked.
  4. **A2-04. The fallback rules and the ground rules state opposite facts about the same
     hooks**, in the four non-Claude packages. `source/hooks/fallbacks/*.md:3` says "Nothing
     checks a write before it happens"; `ground-rules.md:860`, `:885`, `:1296-1302`, `:1540`
     and `module-02-sdk-setup/SKILL.md:831` say a hook does. The fallback exists, so no
     safeguard is missing. `module-05…/phase3-test-load.md:389` already uses a neutral form.
  5. **F1. INV-427 is written for every file the guide is told to read, and ships at one
     site.** The instruction is at `bootcamp-onboarding/SKILL.md:23` only. Each package has 17
     other Markdown files over the 30,000 characters Kiro's read was cut at. If INV-427 means
     the first-turn ground rules only, its first clause is wider than the rule.
  6. **A3-2. Windows with Python has two install routes and no step chooses.**
     `module-02-sdk-setup/SKILL.md:688-694` describes a container and WSL2; `:628` says
     "Detect first, do not ask"; `:2711-2712` says "Do NOT offer alternatives".
  7. **A2-05. The MCP failure message names `.mcp.json` in every package**
     (`onboarding-flow.md:82`). Copilot and Kiro ship `mcp.json`; Antigravity ships
     `mcp_config.json`.
  8. **F2. The Kiro package says both that Kiro gives no skill path and that "the harness
     supplies that directory"** (`onboarding-flow.md:39-41`, shared text, against the note
     appended to every Kiro skill).
  9. **A3-3. INV-050 says `config/license.json` is "written in Module 4"** and that "Module 2
     only reads the detected limit" (`specs/INVARIANTS.md:177`, `:239-243`). Module 2 Step 5a
     saves it first (`module-02-sdk-setup/SKILL.md:1816`), as INV-244 and INV-295 require. The
     invariant's text is what is stale; a dated note on INV-050 is owed and is not drafted as
     a block here, because the wording is the maintainer's.
  10. **A2-06. The Kiro install page's Python requirement contradicts the Kiro package**
      (`hosts/kiro/fragments/site-before.html:2`: "Python 3.10 or later… `python3`, `python`
      or `py`"; the package and the other four pages require `python3` on `PATH`).
  11. **F3. The Kiro location note gives two instructions for one condition.** With
      `KIRO_HOME` set and the bootcamp absent, one sentence sends the guide to `.kiro` in the
      home directory and the next says "look only inside `powers/` in the Kiro home".
  12. **F4. A Claude model ID is the example in all five packages**
      (`feedback.md:191`: `"claude-opus-5-5[1m] / high"`). The build's foreign-term match is
      case-sensitive, so lowercase `claude-` passes.
  13. **A2-07. Two packages name an interface their install page does not cover**: VS Code on
      Copilot (`hosts/copilot/fragments/interface-naming.md:9`) and the Codex CLI on ChatGPT
      (`hosts/chatgpt/fragments/interface-naming.md:3,8`).
  14. **A3-4. `selected_modules` is kept in two files and the text disagrees on which is
      read** (`bootcamp-preparation/SKILL.md:440-442` against `ground-rules.md:1437-1438`).
  15. **F5. Two citations name the wrong invariant.** `ground-rules.md:1486-1487` cites
      INV-140 for "one level per row", which is INV-141; `:1518-1520` lists INV-141 among the
      retired nudge rules, and it is in force.
  16. **A2-08. The Kiro package calls itself "plugin" on 127 lines and "Power" on 3**;
      `package_noun` is read by the certificate only.
  17. **A2-09. The ChatGPT and Kiro hook matchers exclude tools their own adapter maps**
      (`hosts/chatgpt/host.json:46-50` against `:77-83`). The assistants' real tool names were
      not checked.
  18. **A2-10. Kiro's hook-install disclosure describes three of the five hooks it installs**
      (`hosts/kiro/files/skills/bootcamp-hooks-setup/SKILL.md:18-26`).
  19. **F6. `visualization-api-reference.md:1627-1628` names a "background-task" mechanism** in
      four packages whose control list is empty. It is a technical note, not a question.
  20. **A3-5. The module-completion citation has drifted across module closes**: Modules 1 and
      2 omit Step 0, and Module 5 puts the summary before the recap, against the fixed order
      in `module-completion.md:4-11`.
  21. **A3-6. Module 4 offers synthesized data beside free raw data at Step 2 and calls it a
      last resort 900 lines later** (`module-04-data-collection/SKILL.md:868-876`, `:1786`).
  22. **A3-7. "all four report one version"** (`onboarding-flow.md:52-54`) no longer describes
      the feedback entry, which reads `bootcamp_host.json` first. The values agree.
  23. **A3-8. Three stale lists or pointers in shipped text**: the readers of
      `bootcamp_complete()`, the readers of the generated-scenario marker, and
      `hooks/fallbacks/checkpoint-tick.md:4-5` naming the wrong file as the rule's owner.
  24. **A2-11. One layout sentence is false in the Kiro package**
      (`graduation/SKILL.md:786-787`).
  25. **A2-12. Update and uninstall steps are uneven across the five install pages.**
  26. **A2-13. The ChatGPT catalog and manifest give different categories**
      (`tools/bootcamp_build/emit.py:602`, `hosts/chatgpt/host.json:61`).
  27. **A2-14. The Copilot package breaks its own interface-naming rule** ("the Copilot app").
  28. **A3-9. `source/scripts/package_bootcamp.py:150` names the wrong test file** for a pin
      that `tests/test_quoted_sizes_say_what_they_missed.py` holds.
  29. **A3-10. Module 5 step 18 writes two overlapping per-source documents**
      (`phase2-data-mapping.md:1935`, `:1944-1946`).
  30. **A2-15. Layout documents state things the build no longer does**: `tests/README.md`
      names `propagate.sh`; `README.md` and `.claude/CLAUDE.md` list three markers where
      `host:except` is a fourth; `README.md:31` says text outside a marker is copied
      unchanged; `README.md:49` overstates what `check` fails on.
  31. **A3-11. Maintainer skills cite guards that are not in this repository**:
      `tests/test_specs_are_frozen.py`, `specs/FROZEN-MANIFEST.txt` and `propagate.sh`. The
      absent tests are accepted in `NOT_CARRIED`; the invariant text that names them is not
      queued for a note.
  32. **F7. Maintainer text lags the tools.** `production-readiness-audit/SKILL.md:167-168`
      and `:180-181` and `since --help` describe the range start without the fallback;
      `duplication` and `size` print no roots line, which INV-431 asks of every view; and
      `docs/model-selection.md:145-146` says every shipped skill has a row where it has 12.
  33. **Carried from the previous run, still open and not filed:** the cited-or-deferred gate
      checks outside-the-corpus lines against 110-character display text, on a path that does
      not run on today's range.
- **Filed 2026-11-17**, after the maintainer's yes to the whole list shown in one message
  (INV-314). By finding number: 1 is #26; 2 is #27; 3 is #28; 4 is #29; 5 is #39; 6 is #40;
  7, 8, 12, 16, 19 and 24 are #30; 9 is #41; 10 and 11 are #42; 13, 25 and 27 are #43; 14 is
  #44; 15, 20, 21, 28 and 29 are #45; 17, 18 and 26 are #34; 22 is #31; 23 is #32 for the
  readers of `bootcamp_complete()` and #45 for its other two lists; 30, 31 and 32 are #48; 33
  is #49. No issue carries the `unattended-ok` label.
- **Invariants.** This record establishes no invariant and queues no block. Findings 9 and 31
  each call for a dated note on a registered invariant, and finding 5 for a decision about
  INV-427's scope; the wording of each is the maintainer's, so none is drafted here.
- **Coverage limits.** ⛔ The conversational invariants (INV-005, INV-006, INV-008, INV-009,
  INV-014, INV-251 and every gate ordering rule) were not tested; reading cannot establish
  them and they need `dry-run` phase 3. No assistant was run. About 55 enumerating invariants
  were not checked. `module-02-sdk-setup/SKILL.md`, `phase2-data-mapping.md`,
  `phase1-query-visualize.md` and the Module 6 phases were searched, not read in full. What a
  non-Claude assistant's tools, events, shell and commands really are was not checked.
- **Mistakes in this run.** The sweeps were done by three agents and the lead re-read only
  the first twelve findings against the files; the rest stand on the agents' own second
  check. One sweep first reported two recorded items as new and withdrew them.
- **Commit:** ffc5f4e

## invariant-review-2026-11-16-loop

**Not a spec** — the record of a third `/review-invariants` session on 2026-11-16, attended by
the maintainer. It decided the eight blocks the unattended run of that day queued, from issues
#9 to #14. A review record mints ids and adds citations; it establishes no invariant of its own.

- **Implemented:** 2026-11-16
- **Files changed:** `specs/INVARIANTS.md`, `specs/IMPLEMENTED.md`,
  `tools/bootcamp_build/emit.py`,
  `.claude/skills/production-readiness-audit/conformance.py`,
  `tests/test_invariant_enforcer_citations.py`, `tests/test_model_docs_name_no_switch.py`,
  `tests/test_partial_shipping_has_a_reason.py`, `tests/test_since_states_its_corpus.py`,
  `tests/test_the_gate_sees_every_scanned_root.py`,
  `tests/test_reverse_check_counts_what_it_cannot_test.py`,
  `tests/test_sites_states_the_corpus_it_scanned.py`, `tests/test_coverage_reports.py`,
  `tests/test_kiro_skills_say_where_they_are.py`,
  `tests/test_since_last_audit_falls_back_to_the_ledgers_commit.py`
- **MCP re-check:** n/a (no Senzing fact)
- **Summary:** The maintainer gave a verdict on each block, one at a time, and every verdict
  was to register or apply the drafted wording unchanged. Nothing was held, amended or split.
  - **Registered, five new invariants:** INV-428 (an install page that names a model takes it
    from `model_capable`, issue #13), INV-429 (no install page mentions an effort, issue #13),
    INV-430 (a source file ships to every assistant or to none unless a reason is recorded,
    issue #12), INV-431 (the audit and review tools read every directory the build takes
    package text from, issue #9), INV-432 (the since-last-audit views take their range start
    from the ledger alone, issue #10).
  - **Applied, three dated notes:** on INV-114 (the derived table is a maintainer page no
    package carries, issue #12), on INV-247 (the class of control binds on every assistant;
    the list is one assistant's dated examples, issue #14), on INV-252 (a stated location
    holds on every supported platform and its sources are recorded, issue #11).
  - **One citation outside a block's site list.** INV-430 names a shipped artifact, and no
    shipped text cited it, so `tests/test_every_invariant_is_cited_in_shipped_text.py` failed
    after the registration. One sentence in the `placed_files()` docstring of
    `tools/bootcamp_build/emit.py` now cites it.
  - **Enforcer pairs.** `EXPECTED_PAIRS` went from 350 to 360, re-derived by running the
    extractor after each decision: one pair each for INV-428, INV-429, INV-430 and INV-432,
    five for INV-431, and one for the INV-252 note, whose test gained its back-citation.
  - **What remains.** The queue is empty: `pending: 0`. Three blocks stay held, each with its
    recorded revisit condition, and none of those conditions was met in this session.
  - **Verification.** After each decision: `citations.py verify` clean, `pending_invariants.py
    check` with no mismatch and no unresolved quote, and the full suite, last read as
    `Ran 9601 tests`, `OK (skipped=13)`.
- **Commit:** 419de72

## the-install-page-and-the-welcome-name-different-models-on-chatgpt

- **Implemented:** 2026-11-16 (issue #13)
- **Files changed:** `hosts/chatgpt/host.json`, `hosts/chatgpt/fragments/site-install.html`,
  `hosts/chatgpt/fragments/site-tips.html`, `hosts/claude/fragments/site-install.html`,
  `tests/test_model_docs_name_no_switch.py`, `tests/test_model_guidance_sync.py`,
  `tests/README.md` (one phrase), `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-16 against the change itself:
  it changes which model two install pages and one welcome name, removes the effort steps from
  two install pages and adds tests. It asserts nothing about Senzing. No absence claim about
  the Senzing MCP server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** On ChatGPT the install page, the model tip and the welcome now name one model,
  from one value, and no assistant's install page sets or names an effort. Audit finding 6 of
  `production-readiness-audit-2026-11-16`.
  - **ChatGPT's `model_capable`.** It was "a high-capability Codex model" and is now
    "GPT-5.6 Terra", the name the install page already carried. The built ChatGPT welcome and
    the ChatGPT model tip both read "GPT-5.6 Terra suits it well". The name was moved, not
    re-checked against Codex: the issue says so, and no run on a real assistant was made. No
    `hosts/<assistant>/checks.json` gained an entry.
  - **The install fragments.** The Claude and ChatGPT fragments name the model through
    `{{host.model_capable}}` and nowhere as literal text: the Claude Desktop step, the Claude
    CLI sentence and the ChatGPT step. They are the first fragments to use a host token. The
    build already substitutes tokens in a fragment, so the build tool did not change.
  - **Effort removed.** Six mentions are gone: "Choose the Effort medium", "at medium effort"
    and `--effort medium` on Claude, "Choose the effort Medium" on ChatGPT, and the word from
    the two lines that introduce those steps, which now read "set the mode and model" and
    "select the model". The Claude CLI command reads
    `claude --model claude-opus-5-5 --permission-mode auto`. The ChatGPT step keeps its
    lettered list, now with one item, because the issue removes words and keeps the lines.
  - **What a build shows.** Three built files differ from `main`, measured by building both:
    one line of the ChatGPT package's `onboarding-flow.md`, and the Claude and ChatGPT install
    pages. The Copilot, Antigravity and Kiro install fragments are byte-for-byte unchanged, and the
    other four packages are unchanged.
  - **The new checks**, in `tests/test_model_docs_name_no_switch.py`, on all five assistants.
    Each install fragment is read as written and as the build renders it, with
    `substitute_tokens`, the function the build calls on a fragment.
    - A fragment that names a model must use the token, must not spell its own
      `model_capable` value, and must render that value. A fragment names a model when its
      visible text holds the word "model" or its source holds the token. One that names none
      passes; Copilot, Antigravity and Kiro are in that state. The rendered page is also held
      against the built welcome, so both sides are read. The check fails when the Claude or the
      ChatGPT page names no model, so it cannot pass on nothing (INV-265).
    - The Claude CLI command must equal `claude --model <ID> --permission-mode auto`, where
      the ID is derived from Claude's `model_capable`: "Opus 5.5" gives `claude-opus-5-5`. A
      page with no such command is reported.
    - No fragment's rendered visible text may hold the word "effort".
  - **Negative controls, in the module.** The retired ChatGPT pairing, a page saying
    "GPT-5.6 Terra" under a welcome saying "a high-capability Codex model", is reported with
    two problems. A model spelled out in place of the token is reported, in every place and in
    one. A stale model ID, the command with `--effort medium` and a moved `model_capable` are
    each reported. Each of the six removed effort mentions is reported, and an effort put back
    on the real ChatGPT and Claude pages is reported. Against the host files as they were on
    `main`, run in a throwaway clone, the module reports 16 failures.
  - **Existing tests changed, because the old expectation is now wrong.** Three, none deleted:
    - `test_model_docs_name_no_switch.py`: the walkthrough check read the Claude fragment as
      written and looked for "Choose the Model Opus 5.5". It now reads the rendered text.
      The samples for the mid-bootcamp-switch pattern quoted `--effort medium` and "select the
      model and effort:"; they quote the new wording.
    - `test_model_guidance_sync.py`: two cases looked for "Opus 5.5" in the Claude fragment as
      written. The superseded-name scan now reads the Claude fragments as rendered, through
      one function, `repo_doc_text()`. One control was added: a superseded `model_capable`
      value reaches the scan through the fragment.
    `tests/test_interface_naming.py` passes unchanged. With the host edits alone, the full
    suite failed on exactly those three cases.
  - **Tests.** 18 added: 17 in `test_model_docs_name_no_switch.py`, which goes from 13 to 30,
    and one in `test_model_guidance_sync.py`. No new file reads a corpus line by line.
  - **Audit views, measured 2026-11-16.** `conformance.py since --since-last-audit` prints the
    same report before and after: 2 lines added in the corpus, 6 outside it. The fragments are
    `.html` and hold no hard-rule line.
    `tests/test_new_hard_rules_are_cited_or_deferred.py` passes.
  - **Known limits.** The checks cannot establish that a `model_capable` value names a model
    the assistant offers, or that a model ID exists. They do not report a page that names a
    second model beside the token. The model tips stay literal text, held to `model_capable`
    by the existing tip test. The effort check reads the fragments, not the shared page
    template `site/_install.html`.
- **Invariants.** The register is not edited here (INV-365). The change ships three hard-rule
  lines, in the test module's docstring, which no `conformance.py` view reads. The two blocks
  below cover them: one for the model, one for the effort, because they are two subjects.
  INV-426 is not amended: it governs what the bootcamp asks and what a package ships, and an
  install page is neither.

- **DEFERRED INVARIANT (resolved INV-428, registered by the maintainer 2026-11-16).** An install page that names a model names the welcome's model, from one value. The rule already shipping, quoted:
    - ⛔ **An install page that names a model takes the name from `{{host.model_capable}}`, the value the welcome is built from.** — in `tests/test_model_docs_name_no_switch.py`
    - ⛔ **The model ID in the Claude CLI start command is the one derived from Claude's `model_capable`.** — in `tests/test_model_docs_name_no_switch.py`

  Enforced by `tests/test_model_docs_name_no_switch.py`.

  **Why it is not an existing invariant:** INV-426 says the welcome names one suitable model
  exactly once, and says nothing of the install pages. INV-114 says model guidance names only
  current models and IDs. A current name on the install page and a different one in the
  welcome contradicts neither, and that is the state ChatGPT was in.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — Where an assistant's install page (`hosts/<assistant>/fragments/site-install.html`) names a model, it MUST take the name from `{{host.model_capable}}`, the value in `hosts/<assistant>/host.json` that the welcome's one-model statement is built from, and MUST NOT spell that value as literal text. An install page MAY name no model. The model ID in the Claude CLI start command is a second spelling of the same value: it stays literal in the fragment, it MUST equal the ID derived from Claude's `model_capable` (lowercase, each space and dot replaced by a hyphen, prefixed with `claude-`), and the command MUST read `claude --model <that ID> --permission-mode auto`. Enforced by `tests/test_model_docs_name_no_switch.py`, which reads each fragment as written and as the build renders it, holds the rendered page against the built welcome, and fails when the Claude or the ChatGPT page names no model, so that it cannot pass on five pages that name none (INV-265). It **cannot** establish that a `model_capable` value names a model the assistant offers, or that a model ID exists. It does not report a page that names a second model beside the token, or a model named without the word "model" and without the token. The model tips in `site-tips.html` stay literal text, held to the same value by the same module. (Source: `the-install-page-and-the-welcome-name-different-models-on-chatgpt`, GitHub issue #13, 2026-11-16.)

- **DEFERRED INVARIANT (resolved INV-429, registered by the maintainer 2026-11-16).** No install page sets or names an effort. The rule already shipping, quoted:
    - ⛔ **No install page mentions an effort.** — in `tests/test_model_docs_name_no_switch.py`

  Enforced by `tests/test_model_docs_name_no_switch.py`.

  **Why it is not an existing invariant:** INV-426 holds the bootcamp to never asking for an
  effort change and to shipping nothing that sets one. An install page is in no package, and a
  step taken once before the bootcamp starts is not a change made during it. So two install
  pages set an effort, three did not, and none contradicted a registered rule.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — An assistant's install page (`hosts/<assistant>/fragments/site-install.html`) MUST NOT mention a reasoning effort: no step that sets one, no command flag that sets one, and no sentence that names a level. The Bootcamper runs at their assistant's default effort, and how carefully the guide works at each stage is set by instruction alone (INV-426). Enforced by `tests/test_model_docs_name_no_switch.py`, which searches the visible text of every assistant's install fragment, as the build renders it, for the word "effort", and requires each of the five fragments to hold text. It reads the fragments, not the shared page template `site/_install.html`. (Source: `the-install-page-and-the-welcome-name-different-models-on-chatgpt`, GitHub issue #13, 2026-11-16.)

- **Commit:** uncommitted

## a-maintainer-page-ships-in-the-claude-package-only-and-links-to-a-file-no-package-carries

- **Implemented:** 2026-11-16 (issue #12)
- **Files changed:** `docs/model-selection.md` (moved from `source/docs/model-selection.md`),
  `hosts/chatgpt/host.json`, `hosts/copilot/host.json`, `hosts/antigravity/host.json`,
  `hosts/kiro/host.json`, `source/skills/bootcamp-onboarding/ground-rules.md` (one line),
  `tests/test_partial_shipping_has_a_reason.py` (new), `tests/test_model_guidance_sync.py`,
  `tests/test_interface_naming.py`, `tests/test_model_docs_name_no_switch.py`,
  `tests/test_model_selection_covers_every_skill.py`,
  `tests/test_hard_rule_detector_sees_mid_line_stop_signs.py`,
  `tests/test_any_language_citations_name_the_right_rule.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-16 against the change itself:
  it moves a maintainer page, removes four layout entries and adds two invariant ids to one
  line of the ground rules, and asserts nothing about Senzing. No absence claim about the
  Senzing MCP server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** The maintainer page on model and effort is now `docs/model-selection.md` in this
  repository, beside `docs/effort-mechanisms.md`, and no package carries it. A new test holds
  one table of the source paths that ship to some assistants and not others, with a reason
  for each. Audit finding 5 of `production-readiness-audit-2026-11-16`.
  - **The move.** `git mv`, so the page's history follows it. Five lines changed, in four
    places, and nothing else: its two paths to the onboarding skill now start
    `../source/skills/`; it names the research page as `effort-mechanisms.md`, beside this
    file; and its staleness note says "this file or the shipped plugin". Its tables, model
    names, prices and dates are untouched.
  - **The layouts.** The `"docs/model-selection.md": null` entry is gone from the ChatGPT,
    GitHub Copilot, Antigravity and Kiro layouts. The Claude layout never named the page. The Claude
    package goes from 93 files to 92; the other four keep their counts (92, 92, 92 and 93).
  - **One line of shipped text changed, which the issue did not foresee.** The page was the
    only file under `source/` that cited INV-114 and INV-140. With it gone,
    `coverage_reports.py shipped` listed both, and
    `tests/test_every_invariant_is_cited_in_shipped_text.py` failed. That guard says to add the
    id at the site that states the rule, so the lead-in to the working-depth table in
    `ground-rules.md` now ends "row (INV-140). This table is the authoritative copy
    (INV-114):" where it ended "row:". Every package's `ground-rules.md` gains those words.
    The issue's Compatibility section says the other four packages are unchanged; they change
    by this one line. Issue #12's Clarifications comment records it.
  - **The new test.** `tests/test_partial_shipping_has_a_reason.py` takes, for every file under
    `source/`, the set of assistants whose layout places it, from the build's own
    `placed_files()`, and holds that against all five built packages. `PARTIAL` has two
    entries: `commands` and `hooks/README.md`. A partial path that no entry covers fails. An
    entry fails when it names no source file, or covers a file that ships to every assistant
    or to none. A directory entry covers the files under it. The ten files under
    `source/hooks/fallbacks/` ship to no assistant and need no entry. The same module fails
    when a package carries `model-selection.md`, when a file in any package holds the text
    `effort-mechanisms`, and when a path the page names does not resolve from `docs/`.
  - **Tests repointed, none deleted.** Six modules read the page at its new path: the five the
    issue names and `tests/test_any_language_citations_name_the_right_rule.py`. Four
    assertions kept their text and changed what they are about:
    - `test_model_guidance_sync.py` walked the Claude package to find superseded model names
      and met the page there. The page is now named in `shipped_markdown()`, and a new case
      fails if it drops out of the scan. The table comparison now holds the Claude package's
      `ground-rules.md` against a page outside the package.
    - `test_interface_naming.py` said no shipped file names a model or effort control. Its
      third file is now the maintainer page, which is not shipped.
    - `test_hard_rule_detector_sees_mid_line_stop_signs.py` reads its fixture line in a file
      that `rules` no longer reads. It asserts what the classifier does with the line, which is
      the same.
    - `test_any_language_citations_name_the_right_rule.py` counted the page as shipped text.
      Its two floors on shipped text now read shipped text alone, and a new assertion holds
      the page's INV-124 citation by name.
    A test that scans all of `source/` no longer reads the page.
  - **Measured on this branch, 2026-11-16.** `rules` and `per-rule` report 848 hard-rule lines
    before and after, 275 with no citation at the rule: the page held no hard-rule line. Their
    `CORPUS:` line goes from `source (55 file(s))` to `source (54 file(s))`. `size` goes from
    55 files and 278,859 words to 54 files and 276,964 words. `duplication` goes from 264
    repeated passages across 168 file pairs to 228 across 166: the 35 passages the page shared
    with `ground-rules.md` are no longer counted, because `duplication` reads `source/` alone.
    `since --since-last-audit` and `reverse-check --since-last-audit` print the same report
    before and after. `coverage_reports.py shipped` lists nothing, as before.
  - **Negative controls, each run and then reverted.** With the page back under `source/` and
    the four `null` entries restored, the new module reports 4 failures, among them
    `docs/model-selection.md (only in: claude)`. With `docs/examples` dropped from one layout
    it reports 1 failure. With `hooks/README.md` placed by every layout it reports 2, the
    stale entry among them. With one skill file naming `docs/effort-mechanisms.md` it
    reports 5, one for each package. Before the ground-rules line changed, the full suite
    failed on `test_no_invariant_naming_a_shipped_artifact_is_uncited`.
  - **Known limits.** The table records a reason; it cannot establish that the reason is true
    or still current. The test does not cover a file one package takes from
    `hosts/<assistant>/files/`, and it does not check that every path a package names resolves
    inside that package: the issue puts that general test out of scope. The page's opening
    sentence still says it "does not ship as bootcamper-facing content", which is true and no
    longer the whole of it; the issue limits edits to what the move requires.
- **Invariants.** The register is not edited here (INV-365). The change ships two hard-rule
  lines, in the new test's docstring, which no `conformance.py` view reads. The first block
  below covers both. The second proposes a dated clarification on INV-114, whose two paths now
  start from different roots.

- **DEFERRED INVARIANT (resolved INV-430, registered by the maintainer 2026-11-16).** A source file that ships to some assistants and not others has a recorded reason, and no package carries the maintainer page. The rule already shipping, quoted:
    - ⛔ **A source file that ships to some assistants and not others has a recorded reason.** — in `tests/test_partial_shipping_has_a_reason.py`
    - ⛔ **No package carries the maintainer page `model-selection.md`, and no package names `effort-mechanisms`.** — in `tests/test_partial_shipping_has_a_reason.py`

  Enforced by `tests/test_partial_shipping_has_a_reason.py`.

  **Why it is not an existing invariant:** The build already stops on a source file that a
  host's layout neither places nor drops, so a drop is always written down. Nothing asks why.
  No registered invariant says the five packages carry the same source files, names a layout,
  or says where a maintainer page lives. INV-426 holds one table identical in every package and
  INV-252 holds where a package says its files are; neither reaches which files a package
  carries.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — A file under `source/` MUST ship to every assistant's package or to none, unless its path, or a directory above it, has an entry in the `PARTIAL` table of `tests/test_partial_shipping_has_a_reason.py` that states the reason in a sentence. A file ships to an assistant when that assistant's layout in `hosts/<assistant>/host.json` places it in the package. An entry MUST be added in the change that makes a path partial and removed in the change that ends that: an entry that names no source file, or that covers a file now shipping to every assistant or to none, is a defect. A page written for maintainers MUST NOT live under `source/`. `docs/model-selection.md` is such a page: no package may carry it, and no file in any package may name `docs/effort-mechanisms.md`, which no package carries. Enforced by `tests/test_partial_shipping_has_a_reason.py`, which takes the shipped sets from the build's `placed_files()` and holds them against all five built packages. It **cannot** establish that a recorded reason is true or still current, or recognize a maintainer page other than the one it names; it does not cover a file one package takes from `hosts/<assistant>/files/`, and it does not check that every path a package names resolves inside that package. (Source: `a-maintainer-page-ships-in-the-claude-package-only-and-links-to-a-file-no-package-carries`, GitHub issue #12, 2026-11-16.)

- **PROPOSED AMENDMENT to INV-114 — applied 2026-11-16 by the maintainer.**
    - ⛔ **`ground-rules.md` is the authoritative copy of this table; the copy below is derived.** — in `docs/model-selection.md`

  INV-114 names two files. When it was written both shipped in the plugin, so both paths
  started at the package root. `docs/model-selection.md` now starts at the root of this
  repository and no package carries the page. The words are the same and name a different
  place. Without the note below, a reader looks for the derived copy inside a package and
  finds none, and nothing registered says the page is still held to the rule. Enforced by
  `tests/test_model_guidance_sync.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-114** — (⚠️ **Dated clarification, 2026-11-16 (issue #12): the derived copy is a maintainer page that no package carries; the rules above are unchanged.** `docs/model-selection.md` is a path from the root of the development repository, where the page moved from `source/docs/`. It is not bootcamper-facing. The authoritative table is the "Working depth by stage" table in `skills/bootcamp-onboarding/ground-rules.md`, which every assistant's package carries and which cites this invariant at the table. `tests/test_model_guidance_sync.py` still holds the page to this rule: its table and its level instructions match the authoritative copy, it carries a dated verification note, and it names a superseded model only inside that note.)

- **Commit:** uncommitted

## the-never-ask-list-names-one-assistants-controls-in-every-package

- **Implemented:** 2026-11-16 (issue #14)
- **Files changed:** `source/skills/bootcamp-onboarding/ground-rules.md`,
  `hosts/chatgpt/host.json`, `hosts/claude/host.json`, `hosts/copilot/host.json`,
  `hosts/antigravity/host.json`, `hosts/kiro/host.json`,
  `tests/test_no_host_control_is_offered_as_a_question.py`, `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-16 against the change itself:
  it decides which controls of an assistant's own interface the ground rules name as examples,
  and asserts nothing about Senzing. No absence claim about the Senzing MCP server is made, so
  INV-213's `owner-checked:` clause is not owed.
- **Summary:** Both ground rules that keep a session control out of the bootcamp's questions now
  state the control by kind on every assistant, and name examples only from that assistant's
  own host values. Audit finding 7 of `production-readiness-audit-2026-11-16`.
  - **The two rules.** The rule that every 👉 question traces to a skill file, and the any-time
    entry "A host control the bootcamper raises", each name three kinds: a mode, a permission
    setting, a conversation command. The second keeps "any other setting belonging to their
    session". The list of eight controls is gone from `source/`.
  - **The host values.** Every `hosts/<assistant>/host.json` declares two values under `vars`.
    `session_control_examples` holds the assistant's example controls and
    `dismissal_control_example` holds the dismissal control its rule names. Claude's first
    value names nine: the eight the rule named, and `bypass permissions`, which only the guard
    listed before. Claude's second names "Don't show again". GitHub Copilot, Kiro, ChatGPT and
    Antigravity declare both empty: their controls are not verified.
  - **How a value reaches the rule.** The source puts the value's `{{host.<name>}}` token
    straight after the kinds, and the build places the value as written. A filled value is a
    piece of the sentence: one space, then the controls in parentheses. An empty one leaves
    a complete sentence. The build tool is unchanged, and filling a value later changes no
    file under `source/`.
  - **What each package says.** The Claude package names all nine controls in both rules and
    still says: not "Don't show again", not any other. The other four name no control and do
    not contain "Don't show again". The rule against naming a dismissal control is in all five.
    The rule's meaning is unchanged on every assistant.
  - **Two values, where the issue's scope says one.** One value holds the example controls, as
    the scope says. The second exists because "Don't show again" sits in the middle of a
    sentence and a `host:only` block works on whole lines. With it, another assistant can name
    its own dismissal control later with no change to `source/`.
  - **The guard.** `HOST_CONTROL` in `tests/test_no_host_control_is_offered_as_a_question.py`
    holds no list. It is built from every assistant's `session_control_examples`, and matches
    each control by its first two words joined by a hyphen, a space or nothing, in any letter
    case. It matches everything the old list matched; 21 probes in three letter cases assert
    that. It is slightly wider: the old pattern allowed the joined form only for the two `auto`
    controls, so `planmode` now matches too. The dated snapshot marker and both disclosed
    limits stay. Limit 2 now also says that every control of an assistant whose value is empty
    passes.
  - **Chosen by a race.** Two implementations were built and judged against a rubric written
    first; issue #14's Approach comment has the table. The other added a block marker to the
    build tool that keeps its lines only where a value is not empty.
  - **Tests.** The module grew from 25 tests to 42, in three new classes. They build all five
    packages and assert: the three kinds in both rules, a complete sentence around each
    assistant's own value with no empty clause, no control in a package whose own value does
    not list it, "Don't show again" only where the dismissal value names it, and both values
    declared in every `host.json` in the shape the rules need. One class renders the source for
    every assistant with both values emptied and then with invented ones, so the check holds
    whichever values are filled today. Negative controls are in the module: an empty clause in
    seven forms, an invented control, a lookalike that must not match, and an empty word list.
    A further control was run and then reverted: against the ground rules as they were on
    `main`, the module reports 64 failures, in 10 of its tests.
  - **Also corrected.** The guard's docstring said a search for the control names matched only
    the rule text and the guard. It now names the five files the search matches.
  - **No real run was made.** No `hosts/<assistant>/checks.json` is changed.
  - **Known limits.** A filled value carries its own punctuation, and a value in another shape
    stops the guard module at load, with a message naming the file and the shape. The scan of
    pinned questions still reads the Claude package alone, so a question kept only for another
    assistant is not scanned for that assistant's controls once its value is filled. The Claude
    package has two long lines where the list is placed, since the build does not re-wrap.
- **Establishes no new invariant** (INV-309), and proposes a change to one in force. The
  register is not edited here (INV-365). No hard-rule line is added: the five lines edited in
  `ground-rules.md` sit inside two rules that cite INV-247, and `conformance.py since` reports
  nothing from this change. The block below proposes the dated note on INV-247 that would
  bind the rule by kind and name the list as one assistant's examples. Until the maintainer
  applies it, only the test holds them.

- **PROPOSED AMENDMENT to INV-247 — applied 2026-11-16 by the maintainer.**
    - ⛔ **Every 👉 question traces to a step in a shipped skill file — never originate one (INV-247).** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **never present a session- or host-level control as a bootcamp question** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **Do not name a dismissal affordance either** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-247's registered text lists eight controls (auto mode, auto-accept edits, permission
  mode, plan mode, fast mode, background tasks, `/compact`, `/loop`) as if they were the class,
  and names "Don't show again" as the dismissal affordance. They are one assistant's controls.
  Until issue #14 they shipped in all five packages, so four assistants were told to avoid
  controls they do not have and told nothing about their own. Without the note below the
  register reads as binding Claude's list on every assistant, and the next editor writes the
  list back into `source/`. Enforced by `tests/test_no_host_control_is_offered_as_a_question.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-247** — (⚠️ **Amended 2026-11-16 (issue #14): the class of control binds on every assistant; the list is Claude's dated examples.** The MUST condition is unchanged. On every assistant the guide MUST NOT present a session- or host-level control as a bootcamp question, and the class is stated by kind: a mode, a permission setting, a conversation command, or any other setting belonging to the Bootcamper's assistant session. The eight controls listed above, with `bypass permissions`, are examples naming the Claude Code CLI's affordances as of 2026-08-15. They are not the class and not a closed set. A package names example controls only where they have been verified for its assistant, taken from that assistant's own `session_control_examples` value in `hosts/<assistant>/host.json`; an assistant with no verified examples declares the value empty, and its package states the rule by kind alone. "Don't show again" is likewise Claude's example of a dismissal affordance, held in `dismissal_control_example`; the rule against naming any dismissal affordance binds on every assistant. Enforced by `tests/test_no_host_control_is_offered_as_a_question.py`, which builds its word list from those values, builds all five packages, and **cannot** establish which controls an assistant other than Claude has: only a check against that assistant can, and on 2026-11-16 none has been made.)

- **Commit:** uncommitted

## audit-and-review-tools-do-not-scan-rule-text-under-hosts

- **Implemented:** 2026-11-16 (issue #9)
- **Files changed:** `.claude/skills/production-readiness-audit/conformance.py`,
  `.claude/skills/review-invariants/pending_invariants.py`,
  `.claude/skills/dry-run/coverage_reports.py`,
  `.claude/skills/production-readiness-audit/SKILL.md`,
  `.claude/skills/review-invariants/SKILL.md`, `.claude/skills/dry-run/SKILL.md`,
  `tests/test_since_states_its_corpus.py`, `tests/test_the_gate_sees_every_scanned_root.py`,
  `tests/test_reverse_check_counts_what_it_cannot_test.py`,
  `tests/test_sites_states_the_corpus_it_scanned.py`, `tests/test_coverage_reports.py`,
  `tests/test_since_last_audit_falls_back_to_the_ledgers_commit.py` (one assertion),
  `tests/test_every_invariant_is_cited_in_shipped_text.py` (one docstring note),
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-16 against the change itself:
  it decides which directories three maintainer scripts read, and asserts nothing about
  Senzing. No absence claim about the Senzing MCP server is made, so INV-213's
  `owner-checked:` clause is not owed.
- **Summary:** The three audit and review tools now read the host-side inputs, the files under
  `hosts/` and `tools/bootcamp_build/` that the build turns into package text. No file that
  ships to a bootcamper changes.
  - **`conformance.py`.** `hosts` joins `SCAN_ROOTS` and `tools/bootcamp_build/` joins
    `UNCOUNTED_RULE_HOMES`. `since` reports a hard rule added to a Markdown file under `hosts/`
    with `+`, and one added to `host.json`, an `.html` or `.py` file under `hosts/`, or the
    build tool with `!`. `rules`, `per-rule` and `reverse-check` read the Markdown under
    `source/` and `hosts/` through one function, `rule_markdown()`, so a rule added to host
    Markdown is TESTED. `rules` and `per-rule` print a `CORPUS:` line with a file count for
    each root and a `NOT READ:` line, on every run. `duplication` and `size` still read
    `source/` alone.
  - **`pending_invariants.py sites`.** The candidate scan reads `source/`, `hosts/` and
    `tools/bootcamp_build/`. `.json` joins the candidate suffixes for every root at once, so
    the scanned and not-scanned counts still measure one set of suffixes, and the scope
    statement names that set. It prints one `SCANNED` line for each root, a root holding no
    file included.
  - **`coverage_reports.py`.** `shipped` counts a citation in any text file under `source/`,
    `hosts/` or `tools/bootcamp_build/`, and its heading names the three. `negatives` reads
    `hosts/` as well, in `.md` and `.py` files as under its other roots. `unmarked` reads
    Markdown under `source/` and `hosts/`. `negatives` and `unmarked` print a `CORPUS:` line
    on every run.
  - **The gate.** `tests/test_new_hard_rules_are_cited_or_deferred.py` is unchanged: it reads
    `SCAN_ROOTS` from the producer, so it checks a rule reported under `hosts/` from this
    change on.
  - **Chosen by a race.** Two implementations were built and judged against a rubric written
    first; issue #9's Approach comment has the table. This one gives each tool the new roots
    in its own constants. The other stated the host-side inputs once and had two tools load
    `conformance.py` by path. No tool under `.claude/skills/` loads another today.
  - **Skill text corrected.** Five sentences in the three `SKILL.md` files described the old
    corpora. One of them is a hard-rule line, in `review-invariants/SKILL.md`, and still cites
    INV-308 at the line.
  - **Measured on this branch, 2026-11-16.** `rules` and `per-rule` report 848 hard-rule lines
    before and after, 275 citing no invariant at the rule: no hard rule sits in host Markdown
    today. Both print `CORPUS: source (55 file(s)), hosts (11 file(s))`. `sites` prints
    `SCANNED source: 82`, `hosts: 21`, `tools/bootcamp_build: 9` and `NOT SCANNED 554`.
    `shipped` and `unmarked` list nothing. `since --since-last-audit`, from `dc79183`, reports
    2 lines with `+`, both cited at the line, and 6 with `!`, among them the `host.json` and
    `emit.py` rules no view listed before.
  - **Tests.** 39 test methods added across the five modules that already pin these corpora,
    with no new test file. Each acceptance criterion has a test, and each new view statement
    is tested on a run that finds nothing. Three existing assertions changed because the old
    expectation is now wrong: the call `reverse-check` shares with `per-rule`, the `shipped`
    heading, and the roots a live `unmarked` hit may sit under. A fourth, added by issue #10,
    pinned `TESTED … in source`; the view now prints `in source, hosts`. Negative control, run
    and then reverted: against the three tools as they were on `main`, the six modules report
    51 failures and 4 errors.
  - **Known limits.** The three tools hold their roots separately, so a later root means three
    edits. `negatives` does not read `.json` or `.html`, and says so in its `CORPUS:` line. A
    rule the build composes from pieces, so that no single input line holds it, is seen by no
    view. `site/` and `public/` are not read.
  - **A limit of the gate, found here and not changed.** The gate checks `!` lines only when
    the range has no `+` line, and it checks the 110-character display text, not the source
    line. `hosts/kiro/host.json`'s rule is one long line whose `(INV-252)` sits past column
    110, so that branch would flag it although it is cited. The branch does not run on today's
    range, which has two `+` lines. Changing it is outside this issue.
- **Invariants.** The register is not edited here (INV-365). The change ships one new
  hard-rule line, in `conformance.py`'s module docstring, which `since` reports with `!`. The
  block below covers it. One existing hard-rule comment in `conformance.py` was reworded and
  cites INV-308 at the line.

- **DEFERRED INVARIANT (resolved INV-431, registered by the maintainer 2026-11-16).** The audit and review tools read every directory the build takes package text from. The rule already shipping, quoted:
    - ⛔ **A directory the build takes package text from is read by the audit and review tools.** — in `.claude/skills/production-readiness-audit/conformance.py`

  The other two tools state their roots as constants and carry no rule line:
  `.claude/skills/review-invariants/pending_invariants.py` (`HOST_SIDE_INPUTS`) and
  `.claude/skills/dry-run/coverage_reports.py` (`SHIPPED_ROOTS`, `NEGATIVE_ROOTS`,
  `PROSE_ROOTS`). Enforced by `tests/test_since_states_its_corpus.py`,
  `tests/test_the_gate_sees_every_scanned_root.py`,
  `tests/test_reverse_check_counts_what_it_cannot_test.py`,
  `tests/test_sites_states_the_corpus_it_scanned.py` and `tests/test_coverage_reports.py`.

  **Why it is not an existing invariant:** INV-308 requires one definition of the roots a tool
  resolves against and a statement of what it could not verify. INV-246 requires a guard to
  derive its sites by scanning. Neither says which directories the corpus must cover, so the
  three tools went on reading `source/` and `.claude/` alone after package text gained a
  second home, and contradicted no registered rule.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — The maintainer tools that audit and review rule text MUST read every directory the build takes package text from, and not the shared source alone. Today those directories are `source/`, `hosts/` and `tools/bootcamp_build/`. A hard rule added to any file under `hosts/` or `tools/bootcamp_build/` MUST be reported by `conformance.py since`; one in a Markdown file under `hosts/` MUST be listed by `rules` and `per-rule` and tested by `reverse-check`. `pending_invariants.py sites` MUST scan `hosts/`, its `.json` files included, and `tools/bootcamp_build/` for candidates. `coverage_reports.py shipped` MUST count a citation in either directory, and `negatives` and `unmarked` MUST read `hosts/`. A directory that later holds package text MUST join the roots of all three tools in the change that adds it. The tools read the inputs and not a built package: `dist/` is ignored by git, so a range diff cannot see it, and a reported rule needs a source line where its citation can be written. Each view MUST name the roots it read on every run, a run that finds nothing in them included (INV-308). ⚠️ Limits: a rule the build composes from pieces, so that no single input line holds it, is seen by no view, and `site/` and `public/` are outside this rule. Enforced by `tests/test_since_states_its_corpus.py`, `tests/test_the_gate_sees_every_scanned_root.py`, `tests/test_reverse_check_counts_what_it_cannot_test.py`, `tests/test_sites_states_the_corpus_it_scanned.py` and `tests/test_coverage_reports.py`. (Source: `audit-and-review-tools-do-not-scan-rule-text-under-hosts`, 2026-11-16.)

- **Commit:** uncommitted

## the-kiro-package-states-its-installed-path-for-linux-only

- **Implemented:** 2026-11-16 (issue #11)
- **Files changed:** `hosts/kiro/host.json`, `tests/test_kiro_skills_say_where_they_are.py`,
  `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-16 against the change itself:
  it says where Kiro keeps an installed Power and what that statement rests on, and asserts
  nothing about Senzing. The two pages the record names are Kiro's and JFrog's. No absence claim
  about the Senzing MCP server is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** The note the build appends to every Kiro `SKILL.md` no longer gives a path under
  `~`, and the repository records what the stated location rests on for each platform.
  - **The note.** `options.skill_location_note` gives the bootcamp's directory as
    `powers/installed/senzing-bootcamp/` inside the Kiro home and the skill's directory as
    `powers/installed/senzing-bootcamp/skills/<skill>/` inside it. It defines the Kiro home: the
    `KIRO_HOME` environment variable when it is set, otherwise `.kiro` in the user's home
    directory, with `%USERPROFILE%` named for Windows. It still says what "this skill
    directory", `<this-skill-dir>`, every `../` path and `${PLUGIN_ROOT}` resolve to, and still
    forbids a search of the rest of the filesystem.
  - **A `KIRO_HOME` that Kiro ignores.** When the bootcamp is not under `KIRO_HOME`, the note
    sends the assistant to `.kiro` in the home directory next. When the bootcamp's directory is
    missing, the assistant looks only inside `powers/` in the Kiro home.
  - **The record.** `options.skill_location_sources` has one entry each for `linux`, `macos` and
    `windows`, with `status`, `source` and `date`. Linux is `observed`: Kiro IDE 1.4.26,
    2026-11-15, the run in `hosts/kiro/checks.json`. macOS and Windows are `documented`,
    2026-11-16, and each says no run was observed there. The build reads `options` by key, so
    the record is in no package; a test asserts that.
  - **Not read again here.** The two pages were read on 2026-11-16 while the issue was refined.
    This run did not fetch them, and the record's wording follows the issue's.
  - **No real run was made.** `hosts/kiro/checks.json` is unchanged.
  - **Decided here, because the issue leaves it open.** The skill's directory is one path from
    the Kiro home, so the assistant composes nothing, and
    `tests/test_bootcamp_build_hosts.py` passes unchanged. The Linux entry says no recorded run
    tested `KIRO_HOME`: `observed` covers the default location only.
  - **Tests.** The module grew from 3 tests to 14. For every Kiro skill it asserts the note is
    stated once and carries each sentence above, with no `~` in it. For the record it asserts
    the three platforms, the three statuses, a source and a date for any status other than
    `unchecked`, a recorded run with the same date and client behind `observed`, and a page and
    "no run was observed" behind `documented`. The check that the Claude and GitHub Copilot
    packages carry no note is kept and now also looks for the note's heading, `KIRO_HOME` and
    "Kiro home", because the new wording no longer contains `.kiro/`. Negative control, run and
    then reverted: against the old note the module reports 109 failures and 1 error. The
    module finds the note by line, and says why at the read: the build appends it as one
    unwrapped line.
  - **Coverage limit.** Reading cannot establish where Kiro installs a Power. The test reads the
    note's wording and the record's shape. On macOS and Windows the location rests on
    documentation, and the `installed/<power-name>/` subfolder on a third-party guide.
- **Establishes no new invariant** (INV-309), and proposes a change to one in force. The
  register is not edited here (INV-365). The note's one hard-rule line still cites INV-252 at
  the line. `conformance.py since --since-last-audit` does not report it: `hosts/` is outside
  the corpus that view reads (audit finding 2, issue #9). The block below proposes the dated
  note on INV-252 that would bind the new wording and the record. Until the maintainer applies
  it, only the test holds them.

- **PROPOSED AMENDMENT to INV-252 — applied 2026-11-16 by the maintainer.**
    - ⛔ **(INV-252) Read the files from there.** — in `hosts/kiro/host.json`

  INV-252, as amended on 2026-11-16, requires a package to state where a skill's files are when
  the assistant gives no path. It does not say the stated location must hold on every platform
  the bootcamp supports, or that anything records what the location rests on. Without the note
  below, a later edit can put a Linux-only path back, or mark a platform `observed` with no
  run behind it, and contradict no registered rule. Enforced by
  `tests/test_kiro_skills_say_where_they_are.py`.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-252** — (⚠️ **Amended 2026-11-16 (issue #11).** A location a package states for a skill's files MUST hold on every platform the bootcamp supports (INV-001). It MUST NOT rest on `~` alone, and where a setting of the assistant's own can move the directory, the location MUST be given inside a directory the note itself defines. On Kiro that directory is the Kiro home: the value of the `KIRO_HOME` environment variable when it is set, otherwise `.kiro` in the user's home directory (`%USERPROFILE%` on Windows), with the bootcamp at `powers/installed/senzing-bootcamp/` inside it. The assistant's `host.json` MUST record, for Linux, macOS and Windows each, whether the stated location is `observed`, `documented` or `unchecked`, with a source and a date unless it is `unchecked`; `observed` MUST name a run recorded in that assistant's `checks.json`, and `documented` MUST say that no run was observed. Enforced by `tests/test_kiro_skills_say_where_they_are.py`, which reads the note's wording and the record's shape and **cannot** establish where Kiro installs a Power on any platform: only a run there can, and on 2026-11-16 only Linux has one.)

- **Commit:** uncommitted

## the-since-last-audit-views-cannot-run-in-this-repository

- **Implemented:** 2026-11-16 (issue #10)
- **Files changed:** `.claude/skills/production-readiness-audit/conformance.py`,
  `specs/IMPLEMENTED.md` (the opening section and this entry),
  `tests/test_since_last_audit_falls_back_to_the_ledgers_commit.py`,
  `tests/test_all_runs_every_argument_free_view.py`,
  `tests/test_new_hard_rules_are_cited_or_deferred.py` (one docstring sentence)
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-16 against the change itself:
  it decides which commit a maintainer script measures from, and asserts nothing about Senzing.
  No absence claim is made, so INV-213's `owner-checked:` clause is not owed.
- **Summary:** `conformance.py since --since-last-audit` and `reverse-check --since-last-audit`
  now resolve a range start in this repository and say where it came from.
  - **The fallback.** The opening section of this ledger states the fallback commit on a
    `- **Fallback commit:**` line. When no audit entry yields a commit here, `last_audit_ref`
    measures from it, exits 0 and prints one `FALLBACK` line on stdout naming the commit and
    every skipped entry with its reason. A ledger with no audit entry falls back the same way.
    A run that adds nothing still prints the line.
  - **One copy of the hash.** `conformance.py` holds no fallback hash. The opening section is
    everything above the first `## ` heading; a `Fallback commit:` line inside an entry is not
    read.
  - **An entry that resolves always wins**, including an older one behind a newer
    `uncommitted` one. Where an entry resolves, the output is byte-identical with and without
    the fallback line.
  - **The refusal.** With no fallback stated, a value that is not a hash, a hash that is not a
    commit here, or no ledger at all, both views exit 2, say on stderr what they read of the
    audit entries and of the fallback, and print no count.
  - **Decided here, because the issue leaves it open.** The fallback is measured from as
    stated: the `SUSPECT-REF` widening tests what an audit record's commit carries, and the
    fallback is not an audit record. For the commit stated today the result is the same either
    way, since it touches nothing under `source/`, `hosts/`, `site/` or `public/`. A fallback
    run prints the first-range `BOUNDARY` line.
  - **Already on `main`, not redone.** The issue's first scope item, recording `dc79183` in the
    `Commit:` field of `production-readiness-audit-2026-11-16`, landed in `eead1c6` (pull
    request #16). Verified on this branch before the work began.
  - **Measured on this branch, 2026-11-16.** Both views exit 0 and print
    `(ref dc79183 from ledger entry production-readiness-audit-2026-11-16)`. `since` reports 1
    line added since `dc79183`, the INV-427 rule, and `reverse-check` says `VERDICT: clean`.
    `since --ref` against the fallback commit reports 10 lines across 6 files.
  - **Tests.** The new module builds a throwaway repository with four commits and runs both
    views as subprocesses: 29 tests over the fallback, the ledger with no audit entry, the
    refusals, the entry that wins and the live ledger. A fallback report is compared byte for
    byte, from its `== ` header on, with the same view run with `--ref`, so the reverse
    check's verdict is the ordinary one. Negative controls, each run and then reverted: the
    script without the change (44 failures, 2 errors), without the `BOUNDARY` call (2
    failures), and reading the fallback from anywhere in the ledger (2 failures).
    `test_all_runs_every_argument_free_view.py` accepts the `FALLBACK` line as a third outcome,
    keyed on the resolver's own line.
  - **Not changed.** `.claude/skills/production-readiness-audit/SKILL.md`: it is not in the
    issue's file list, and the `FALLBACK` line and the opening section above explain a
    fallback run where it happens.
- **Invariants.** The register is not edited here (INV-365). The change ships two hard-rule
  lines in a docstring, which `since` reports as outside its corpus. One block below covers
  both.

- **DEFERRED INVARIANT (resolved INV-432, registered by the maintainer 2026-11-16).** The since-last-audit views take their range start from the ledger alone, and say when it is the fallback. The rule already shipping, quoted:
    - ⛔ **The fallback commit is stated in the ledger's opening section and read from there.** — in `.claude/skills/production-readiness-audit/conformance.py`
    - ⛔ **A fallback run prints a FALLBACK line on stdout, every time, zero included.** — in `.claude/skills/production-readiness-audit/conformance.py`

  Enforced by `tests/test_since_last_audit_falls_back_to_the_ledgers_commit.py`.

  **Why it is not an existing invariant:** INV-308 requires a tool to say what it could not
  verify and to keep one definition of the scope it resolves against. It does not say where a
  range start comes from, that a fallback exists, or what a run measured from one must print.
  No registered invariant names the resolver, its `SUSPECT-REF` widening or its `BOUNDARY`
  report.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — `conformance.py`'s `--since-last-audit` views MUST take their range start from `specs/IMPLEMENTED.md` and from nowhere else: the newest audit entry whose `Commit:` names a commit in the repository and, only when no audit entry yields one, the commit on the `- **Fallback commit:**` line in the ledger's opening section. `conformance.py` MUST NOT hold a fallback hash of its own. A run measured from the fallback MUST print a `FALLBACK` line on stdout naming the commit and the audit entries it skipped, including a run that reports zero lines added, and is otherwise an ordinary run with the usual exit code and verdict. When the ledger states no fallback, or states one that is not a commit in the repository, the views MUST exit 2, say on stderr what they read, and print no count. Enforced by `tests/test_since_last_audit_falls_back_to_the_ledgers_commit.py`, which builds throwaway repositories and **cannot** establish that the commit the live ledger states is the right one to measure from; that is the maintainer's choice, recorded in GitHub issue #10. (Source: `the-since-last-audit-views-cannot-run-in-this-repository`, GitHub issue #10, 2026-11-16.)

- **Commit:** uncommitted

## invariant-review-2026-11-16-audit

**Not a spec** — the record of a second `/review-invariants` session on 2026-11-16, attended by
the maintainer.

- **Implemented:** 2026-11-16
- **Files changed:** `specs/INVARIANTS.md`, `specs/IMPLEMENTED.md`,
  `source/skills/bootcamp-onboarding/SKILL.md`, `tools/bootcamp_build/emit.py`,
  `hosts/kiro/host.json`, `tests/test_ground_rules_are_read_to_the_end.py`,
  `tests/test_invariant_enforcer_citations.py`, `tests/test_supersession_has_one_syntax.py`
- **MCP re-check:** n/a (no Senzing fact)
- **Summary:** One block was decided, from `production-readiness-audit-2026-11-16`. The
  maintainer chose to amend by splitting it, and approved both texts as shown.
  - **Registered:** INV-427, the read-to-the-last-line rule. Cited at the step that names the
    ground rules, and enforced by a new test that cites it back; the enforcer pair count was
    re-derived by the extractor, 349 to 350.
  - **Amended, still in force:** INV-252, with a dated note that it binds on every assistant
    and that a package states where a skill's files are when the assistant gives no path. The
    two notes the build appends to skills now cite INV-252.
  - **Why the split:** the audit's draft repeated INV-252 without weighing it. The review found
    the overlap before anything was minted.
  - **Held:** nothing new. The three earlier holds were not re-offered.
  - **Remains:** the queue is empty.
- **Establishes no invariant of its own** (INV-309): the id it registered and the one it
  amended were established by the entry named above and by INV-252's own source.
- **Commit:** uncommitted

## production-readiness-audit-2026-11-16

**Not a spec** — a dated record of an audit run, **attended**. It is the first audit in this
repository, after the move to one source for five assistants, the two Kiro fixes (#3), the
effort research (#5), the removal of the model and effort question (#4) and the 2026-11-16
invariant review.

- **Implemented:** 2026-11-16 (**7 findings recorded below; none fixed; six filed as #9 to
  #14 with the maintainer's yes; one unregistered rule queued as a deferral**)
- **Files changed:** this record only.
- **MCP re-check:** n/a (no Senzing fact). Every finding is internal consistency. No absence
  claim is made, so INV-213's `owner-checked:` clause is not owed.
- **Baseline.** `main` at `bfa4f8a`, tree clean.
  - **Suite green:** `Ran 9454 tests`, `OK (skipped=15)`, run on the identical tree at `9e71a30`
    before its merge; not re-run after the merge commit, whose tree is the same.
  - `citations.py verify` clean at 424 invariants; `bootcamp_build check` OK;
    `coverage_reports.py shipped` lists nothing.
  - Reachable here: `fpdf2`, `pdftoppm`, `docker`, Google Chrome. Not found: `chromium`.
- **Scope, chosen deliberately.** Not a full forward sweep. Swept: everything issue #4 and the
  invariant review touched, in all five built packages; the hard rules added to `source/` since
  the import commit `55971ad`; cross-references to the model page; live citations of the
  retired invariants; the install pages' model wording. Not swept: the per-module outcome
  blocks (INV-028 to INV-049), the 93 enumerating invariants, duplication and file size.
- **Verified correct.** No built package holds a leftover of the model and effort question. The
  retired invariants (INV-063, 069, 098, 138, 139) are cited in shipped text only where the
  ground rules say the nudge is retired. The welcome sentence renders in all five packages.
- **Findings, most serious first. All open.** Each carries its issue number; finding 1 is the
  deferral below.
  1. **Corrected 2026-11-16, at review.** This finding overstated the gap: INV-252 already
     forbids searching the filesystem for a bundled file, and `feedback.md` and
     `graduation/SKILL.md` already cited it. What was unregistered was the read-to-the-last-line
     rule and the extension of INV-252 to an assistant that gives no path. As first written:
     **Reverse contract: hard rules shipped with no invariant and no deferral.** #3 and commit
     `f7540ef` added four ⛔ rules on one subject, and neither wrote a block: the read-to-the-
     last-line rule in `bootcamp-onboarding/SKILL.md`, the two "never by searching" rules for
     the version and assistant lines in `feedback.md` and `graduation/SKILL.md`, and the
     never-search note the build appends to skills (`tools/bootcamp_build/emit.py`,
     `hosts/kiro/host.json`). Queued below as one deferral. This run's author wrote those
     changes and omitted the blocks.
  2. **The audit's own tools cannot see where assistants differ.** (#9) `conformance.py` reads
     `source/` and `.claude/` only. Rule text that reaches bootcampers from `hosts/*/fragments/`,
     `hosts/kiro/files/`, `hosts/kiro/host.json` and `tools/bootcamp_build/emit.py` is scanned by
     no view, and `pending_invariants.py sites` reports `hosts/` as not scanned.
  3. **`since --since-last-audit` and `reverse-check --since-last-audit` cannot run.** (#10) The newest
     audit entry before this one records `committed (hash not recorded)`, and its commit is in
     the archived repository. Both views stop with "no audit entry has a resolvable commit".
     This entry's commit gives the next run a range start.
  4. **Completeness, platforms (INV-001).** (#11) The Kiro package tells the assistant its files are at
     `~/.kiro/powers/installed/senzing-bootcamp/`. That path was observed on Linux only; nothing
     states or tests the location on macOS or Windows.
  5. **Consistency across assistants: a maintainer page ships in one package.** (#12)
     `docs/model-selection.md`, titled "maintainer notes", is in the Claude package and in no
     other. No shipped file refers to it, and it points at `docs/effort-mechanisms.md`, which no
     package carries.
  6. **Consistency: the install page and the welcome name different models on ChatGPT.** (#13) The
     install page says to choose GPT-5.6 Terra at Medium; the welcome says "a high-capability
     Codex model". The Claude install page also sets an effort, which the bootcamp otherwise
     never mentions; an install-time choice is allowed, but only two of five pages make one.
  7. **Coherence: the never-ask list names one assistant's controls in every package.** (#14) The
     ground rules list `/compact` and `/loop` among the controls never offered as a question, on
     all five assistants. Carried from the migration's open threads.
- **Concision:** not audited this run. The heaviest shipped file is
  `module-02-sdk-setup/SKILL.md` at 29,328 words; `ground-rules.md` is 18,764 words and is the
  file Kiro had to read in five pieces.
- **Coverage limits.** ⛔ The conversational invariants (INV-005, INV-006, INV-008, INV-009,
  INV-014, INV-251 and every gate ordering rule) were not tested; reading cannot establish them
  and they need `dry-run` phase 3. No assistant has run a bootcamp built from this `main`.
  Whether an assistant works more carefully on a "high" stage (INV-426) is unmeasured.

- **DEFERRED INVARIANT (resolved INV-427, registered by the maintainer 2026-11-16, after an amendment that split it).** The bootcamp reads its own files from where it is installed and to the end, and never searches the disk for them. The rule already shipping, quoted:
    - `source/skills/bootcamp-onboarding/SKILL.md:23` — ⛔ the ground rules are read to the last line, continuing after a read that was cut short *(covered: …)*
    - `tools/bootcamp_build/emit.py` — ⛔ the note appended to every command rendered as a skill says to read sibling skills from beside it and never to search the filesystem *(covered: …)*
    - `hosts/kiro/host.json` — ⛔ the note appended to every Kiro skill names its installed directory and forbids a wider search *(covered: …)*

  Enforced by `tests/test_kiro_skills_say_where_they_are.py` and `tests/test_bootcamp_build_hosts.py`.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **As registered, after the split.** The read-to-the-end half is INV-427, with the wording the
  maintainer approved in review. The never-search half was already INV-252, which this block
  failed to weigh; it went there as a dated note extending INV-252 to every assistant, and the
  two appended notes now cite INV-252. The original draft is kept below as the record.

  **INV-NNN** — Where an assistant gives the guide a skill's text without its location, the package MUST state where that skill's files are, and the guide MUST read a bootcamp file from the running package's own location and MUST NOT search the filesystem for one, because a second copy of the bootcamp on the same machine is normal. A file the bootcamp tells the guide to read in full MUST be read to its last line, continuing after a read that was cut short.

- **Commit:** dc79183

## invariant-review-2026-11-16

**Not a spec** — the record of a `/review-invariants` session, attended by the maintainer.

- **Implemented:** 2026-11-16
- **Files changed:** `specs/INVARIANTS.md`, `specs/IMPLEMENTED.md`,
  `source/skills/bootcamp-onboarding/ground-rules.md`,
  `source/skills/bootcamp-onboarding/onboarding-flow.md`, `tests/test_invariants_index.py`,
  `tests/test_invariant_enforcer_citations.py`, `tests/test_supersession_has_one_syntax.py`,
  `tests/test_coverage_reports.py`, `tests/test_working_depth_by_stage.py`,
  `tests/test_model_guidance_behavior.py`, `tests/test_welcome_names_one_model_once.py`
- **MCP re-check:** n/a (no Senzing fact)
- **Summary:** Nine blocks were decided, all from
  `adjust-effort-automatically-instead-of-asking-the-bootcamper` (issue #4), each on its own yes.
  - **Registered:** INV-426, as drafted and as one invariant. Cited at both rules in the ground
    rules and at the welcome's "said once" rule, and cited back by its three enforcing tests;
    the enforcer pair count was re-derived by the extractor, 346 to 349.
  - **Fully superseded by INV-426:** INV-063, INV-069, INV-098, INV-138 and INV-139. Each
    carries a dated note and a `Superseded by` marker, and the index lists it as fully
    superseded.
  - **Narrowed:** INV-137. Its nudge clauses went to INV-426; the no-preference rule still
    binds. The maintainer approved one clause added to the draft, that a stale `model_guidance`
    value is ignored.
  - **Amended, still in force:** INV-141 (one effort level per row and no model) and INV-247
    (the model and effort exception is withdrawn).
  - **Wording changed from the drafts, with the maintainer's yes:** each retiring note opens
    "Fully superseded 2026-11-16 (issue #4): superseded by INV-426", because the index guard
    reads a supersession only in that form.
  - **Guard changed:** `tests/test_invariants_index.py` now treats a dated "fully superseded"
    note as overriding an earlier restoration. INV-063 and INV-069 say INV-137 "restores this",
    and the register is append-only, so without it they could never leave the partly
    superseded list.
  - **Markers added so each supersession reads both ways:** `Supersedes` under INV-426 for the
    five it retires, and `Partly superseded by: INV-426` under INV-137.
  - **Two more guards adjusted:** `tests/test_supersession_has_one_syntax.py` records INV-141
    and INV-247 as amended and not superseded, and drops INV-138 from its reviewed list now that
    it carries a marker. `tests/test_coverage_reports.py` reads only index lines when it looks
    for partly superseded ids, since an entry's own marker can name a rule retired later.
  - **Held:** nothing new. The three earlier holds were not re-offered; none of their revisit
    conditions was met.
  - **Remains:** the queue is empty. Stale in wording only, with no block written: INV-086,
    INV-096, INV-102, INV-114, INV-140, INV-158, INV-236 and INV-420 mention the retired nudge
    or the model column in passing, and INV-236 has no shipped site left to bind.
- **Establishes no invariant of its own** (INV-309): every id it registered or amended was
  established by the entry named above.
- **Commit:** uncommitted

## adjust-effort-automatically-instead-of-asking-the-bootcamper

- **Implemented:** 2026-11-16 (issue #4)
- **Files changed:** `source/skills/` (ground rules, onboarding flow, Bootcamp preparation,
  graduation, every module), `source/scripts/module_start_apparatus.py`,
  `source/scripts/module-start-reminder.py`, `source/hooks/`, `source/docs/model-selection.md`,
  `source/docs/examples/`, `hosts/` (both `model-guidance.md` fragments deleted; every
  `host.json`, `interface-naming.md` and `site-tips.html`; Claude's `site-install.html`),
  `docs/effort-mechanisms.md`, `.claude/skills/auto-test/`, `.claude/skills/dry-run/`, `tests/`
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-16: the change is about how the
  guide works and what it asks about the assistant, and asserts nothing about Senzing.
- **Summary:** The bootcamp no longer recommends a model or a reasoning effort at a module or
  graduation start and no longer asks the bootcamper to change either. The switch question, its
  step-down wording and the "Are you done modifying the model and effort?" gate are gone on every
  assistant. The welcome names the assistant's capable-tier model once, as a statement. The
  ground rules carry one table, "Working depth by stage", with one effort level per stage and one
  fixed instruction per level, applied silently and identical in all five packages; nothing the
  bootcamp ships sets a model or an effort. The host values `model_balanced`, `model_top` and
  `model_controls` are removed. The model-selection page and the site tips say one model is fine
  throughout. `docs/effort-mechanisms.md` now recommends instructions only, because a skill's
  effort setting on Claude lasts one turn and a module runs for many. The auto-test walker no
  longer answers a switch question, and its transcript lint reports one as a finding.
  Tests: the nudge's tests are replaced by `test_working_depth_by_stage`,
  `test_welcome_names_one_model_once`, `test_model_docs_name_no_switch` and rewritten
  `test_model_guidance_behavior`, `test_bootcamp_build_guidance_parity` and
  `test_model_guidance_sync`.
- **Invariants.** The register is not edited here (INV-365). The change contradicts eight
  invariants in force; each has a block below. Also stale in wording only, with no block:
  INV-086, INV-096, INV-102, INV-114, INV-140, INV-158, INV-236 and INV-420 mention the nudge or
  the model column in passing, and INV-236 has no shipped site left to bind.

- **DEFERRED INVARIANT (resolved INV-426, registered by the maintainer 2026-11-16).** The bootcamp never asks for a model or effort change, and effort follows the stage by instruction. The rule already shipping, quoted:
    - ⛔ **(INV-426) It changes no setting.** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **(INV-426) Apply the instruction silently.** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  Enforced by `tests/test_working_depth_by_stage.py`, `tests/test_model_guidance_behavior.py` and
  `tests/test_welcome_names_one_model_once.py`.

  Drafted wording follows. The id is written as NNN deliberately: a literal number would cite an
  invariant that does not exist. Mint at the next free id, and read it off `INVARIANTS.md`.

  **INV-NNN** — The bootcamp MUST NOT ask the Bootcamper to change the model or the reasoning effort, MUST NOT change either itself, and MUST NOT ship anything that sets either. Every stage the bootcamp can run MUST have exactly one effort level in the "Working depth by stage" table, each level MUST map to exactly one instruction to the guide, the table and instructions MUST be identical in every assistant's package, and the guide MUST apply them without showing or mentioning them. The welcome MUST name one suitable model exactly once, as a statement.

- **PROPOSED AMENDMENT to INV-063 — applied 2026-11-16 by the maintainer.**
    - ⛔ **There is no module-start model or effort question.** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-063 requires the model and effort recommendation and its switch question at every module and graduation start. Issue #4 removes both, so the register describes a question the bootcamp no longer asks.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-063** — *Superseded 2026-11-16 (issue #4).* The bootcamp no longer surfaces a model or effort recommendation at a module or graduation start and asks no switch question. How carefully the guide works is set by instruction ("Working depth by stage"), and the welcome names one suitable model once.
- **PROPOSED AMENDMENT to INV-069 — applied 2026-11-16 by the maintainer.**
    - ⛔ **There is no module-start model or effort question.** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-069 pins the confirmation gate that followed an accepted switch. With no switch question there is no yes for it to follow.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-069** — *Superseded 2026-11-16 (issue #4).* The "Are you done modifying the model and effort?" gate no longer exists, because the switch question it followed no longer exists.
- **PROPOSED AMENDMENT to INV-098 — applied 2026-11-16 by the maintainer.**
    - ⛔ **There is no module-start model or effort question.** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-098 makes the nudge adapt to the Claude interface in use. There is no nudge to adapt.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-098** — *Superseded 2026-11-16 (issue #4).* No model or effort nudge is presented in any interface. Naming the interface for any other control stays under INV-158.
- **PROPOSED AMENDMENT to INV-137 — applied 2026-11-16 by the maintainer.**
    - ⛔ **There is no module-start model or effort question.** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-137's first half says model and effort guidance is unconditional. The guidance is gone; only the second half still holds, and shipped text still cites it for that.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-137** — *Narrowed 2026-11-16 (issue #4).* There is no module-start model or effort guidance to be unconditional about. What remains in force: the Bootcamper is never asked how they want model or effort handled, and there is no `model_guidance` preference.
- **PROPOSED AMENDMENT to INV-138 — applied 2026-11-16 by the maintainer.**
    - ⛔ **There is no module-start model or effort question.** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-138 says how the nudge decides whether to ask. Nothing is compared and nothing is asked.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-138** — *Superseded 2026-11-16 (issue #4).* No comparison is made between a recommendation and the running model or effort, and no question follows from one.
- **PROPOSED AMENDMENT to INV-139 — applied 2026-11-16 by the maintainer.**
    - ⛔ **There is no module-start model or effort question.** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-139 words the step-down case of the switch question. The question no longer exists.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-139** — *Superseded 2026-11-16 (issue #4).* There is no switch question, so there is no step-down wording.
- **PROPOSED AMENDMENT to INV-141 — applied 2026-11-16 by the maintainer.**
    - ⛔ **Working depth by stage.** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-141 requires each per-stage row to name exactly one model and one effort. The table has no model column.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-141** — *Amended 2026-11-16 (issue #4).* A per-stage row names exactly one effort level and no model. A conditional or two-branch level stays forbidden.
- **PROPOSED AMENDMENT to INV-247 — applied 2026-11-16 by the maintainer.**
    - ⛔ **There is no exception:** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-247 forbids presenting a session-level control as a bootcamp question, with one exception: the module-start model and effort switch. The exception is removed, so the prohibition has none.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-247** — *Amended 2026-11-16 (issue #4).* The model and effort exception is withdrawn. The bootcamp asks the Bootcamper to operate no assistant-interface control at all.
- **Commit:** uncommitted

## research-how-each-assistant-can-adjust-reasoning-effort

- **Implemented:** 2026-11-16 (issue #5)
- **Files changed:** `docs/effort-mechanisms.md`, `tests/test_effort_mechanisms_covers_every_assistant.py`
- **MCP re-check:** n/a (no Senzing fact). Re-confirmed on 2026-11-16: the change is research
  about AI assistants and asserts nothing about Senzing.
- **Summary:** `docs/effort-mechanisms.md` records, for each of the five assistants, whether a
  package can change the main session's reasoning effort, whether a helper agent can run at a
  chosen effort, the effect on the conversation cache, the source and what was not verified.
  Claude Code 2.1.325 was checked live: a skill's `effort:` frontmatter applied for its turn, a
  plugin agent ran at its own effort, and the conversation cache was kept. Copilot CLI 1.0.112
  was checked live: a plugin agent's documented `reasoningEffort` was not applied. Kiro, Codex
  and Antigravity are from documentation only; no mechanism was found for Kiro, so the Kiro live
  check the issue allows for was not needed. The file recommends, for issue #4, instructions on
  every assistant plus the skill `effort:` setting on Claude only. The test checks that every
  assistant under `hosts/` has exactly one row, that each row says how it was verified and that
  the file ends with a recommendation.
- **Establishes no invariant** (INV-309): the file is a dated research record, and the test
  guards its coverage, not a rule of the bootcamp.
- **Commit:** uncommitted

## one-development-repository-for-every-assistant

- **Implemented:** 2026-11-14
- **Files changed:** `source/`, `hosts/`, `tools/bootcamp_build/`, `site/`, `tests/`, `specs/`, `.claude/`
- **MCP re-check:** n/a (no Senzing fact)
- **Summary:** The bootcamp is one host-neutral source, `source/`, imported from
  `docktermj/senzing-bootcamp-claude-plugin-development` at commit `195c17dc` (0.7.0 plus 320
  commits). A build writes each assistant's package from it, and the Claude package built at
  import was identical to the plugin at that commit, file for file. The invariant register,
  the declined-work record and the MCP coverage ledger came with it. The spec archive, the
  earlier ledger, `BLUEPRINT.md` and the family workflow document stayed in the old repository.
- **Establishes no invariant of its own** (INV-309).
- **Commit:** uncommitted

<!-- The three entries below were carried from the archived ledger on 2026-11-14, by the
maintainer's decision, because each holds an invariant draft that is still on hold with a
revisit condition. Four other held drafts were left in the archive: the maintainer had
already decided each needs no invariant of its own. -->

## production-readiness-audit-2026-10-22

**Not a spec** — a dated record of an audit run, **attended**. It follows the 2026-10-12 audit (`aecbc38`) and roughly 300 commits since: the #530–#757 fixes, the 2026-10-13 to 2026-10-22 `/review-invariants` sessions (INV-360 to INV-410), and #770's review-queue change.

- **Implemented:** 2026-10-22 (**63 distinct findings, filed in 23 root-cause groups as #776–#798; 4 unregistered rules queued as deferrals and 6 invariant corrections queued as amendments below; no shipped file modified by this audit**)
- **Files changed:** this record only.
- **MCP re-check:** server `sz-mcp-coworker` **1.39.1**, docs index 2026-10-15 22:11 UTC, 2026-10-22. Two filed groups assert a Senzing fact, and each was re-asked this session:
  - #789 — **server now contradicts the plugin**: `search_docs(query='temporary evaluation license for a dataset larger than the default limit')` returns `eval_license.message` "Need a Senzing license to try this? Open Ask Senzing — the assistant pop-up on https://docs.senzing.com — and just ask it for a free evaluation license; it will give you one.", while Module 6 Phase A hardcodes `support@senzing.com`.
  - #792 — **still reproduces**: `get_capabilities` describes `get_sample_data` record retrieval through the Connectors Directory as possibly "filtered at the platform layer with a 'Denied.' response"; `get_sample_data(dataset='list')` returned the four datasets unfiltered, so the exposure is record retrieval, not listing.
  - Every other finding is internal consistency. ⚠️ No absence claim is made, so INV-213's `owner-checked:` clause is not owed.
- **Baseline.** `main` at `b7085c53`, tree clean.
  - **Suite green:** `Ran 8446 tests`, `OK (skipped=13)` (unittest).
  - `citations.py verify` clean at **408** invariants.
  - `rules`: **835** hard-rule lines (569 line-anchored + 266 mid-line), **0** in a section citing no invariant. `per-rule`: **291** citing no invariant at the rule. `enumerations`: **83 of 408**. `size`: 45 shipped files, **270,059** words. `duplication`: 245 repeated passages across 163 file pairs.
  - `since --since-last-audit` resolved to **`aecbc38`** (the 2026-10-12 entry), no `SUSPECT-REF`: **173** hard-rule lines (130 plugin, 43 maintainer surface).
  - `reverse-check`: **TESTED 130 (129 cited, 1 not)**, **UNTESTED 43 (34 cited, 9 not)**, **VERDICT: NOT CLEAN**. The one uncited tested line is `phaseD-validation.md:755`, whose INV-404 citation this run's own session placed at the sentence end on 2026-10-22 (#787).
  - `pending_invariants.py list`: 0 pending, 6 held; the next free id is **411** — written as a bare number deliberately; read it off `INVARIANTS.md` at mint time.
  - **Zero open issues** at the start of the run, so no finding is a duplicate.
  - Environment: fpdf2 2.8.5, `pdftoppm`, `docker`, `google-chrome` and `libSz.so` present.
- **Scope, stated rather than implied.** Four read-only sweeps run in parallel; the lead re-checked every high and medium finding at its site before filing.
  - **(A)** The reverse contract: all 173 lines `since` reports, each classified (153 cited correctly, 10 wrongly, 6 partially, 2 deferred-in-effect, 1 unregistered, 1 not a durable rule), plus about 60 of the 587 citing lines added to `plugins/` since `aecbc38`, spot-checked for mis-attachment.
  - **(B)** The forward contract for INV-360–INV-410 (id 385 was never minted) and the 66 dated notes added since `aecbc38` on 38 older invariants, at every site each binds, with each guard read against its text.
  - **(C)** The per-module outcome blocks the previous audit did not read: Modules 0, 1, 4 and 7, bootcamp-onboarding and graduation, read in full, with every Markdown link and quoted section pointer resolved by script.
  - **(D)** About 30 of the 83 enumerating invariants checked against what ships (subjects changed since `aecbc38` first), 22 of 57 duplication groups read side by side, and the maintainer surface changed since `aecbc38`.
  - ⚠️ **Modules 2, 3, 3b, 5 and 6 were read only where a sweep's lines or invariants led there.** About 42 enumerating invariants (mostly MCP and SDK contract enumerations) were not checked and need an MCP re-check.
- **Findings, filed.** No issue carries any label (INV-318).
  - **High:** #776 (Phase D routes a never-computed UAT % to the strong branch; Module 5 step 16's gate is untotal; INV-404), #777 (the INV-146 #671 and INV-079 #683 amendments marked applied but absent from the registry).
  - **Medium:** #778 (the review queue's decision words match a negated word; INV-409, introduced by #770 in this run's own session), #779 (Module 4 generation size), #780 (Module 4 Step 8a's license gate), #781 (Module 7 gate item 6 and Discover exits), #782 (`current_module` timing), #783 (external feedback sharing), #784 (registry sample shape), #785 (Module 1 Step 10a values), #786 (native-Windows build and run), #787 (wrong and off-line citations, INV-396), #788 (INV-408 clipping in the rich renderer and the video), #789 (Phase A's license channel, INV-403), #790 ("your data", INV-399), #791 (INV-394 and INV-393 at sibling sites), #792 (INV-378 and INV-160 at sibling sites), #793 (INV-401 and INV-370 at Module 5 and Module 4), #794 (auto-test walk failure and isolation), #795 (INV-402's rebuild and CORD fields).
  - **Low:** #796 (guards narrower than their invariants), #797 (maintainer-surface stale claims and restatements), #798 (cross-reference and wording defects).
- **Verdicts.** **Consistent:** no — Module 4 contradicts itself on generation size (#779), Module 1 and Module 4 disagree on the license gate (#780), the registry sample's shape (#784), and two "applied" amendments disagree with the registry (#777). **Coherent:** no — a gate routes a never-established reading to the strong branch (#776), `current_module` is decided before the choice it records (#782), and Module 7's gate asks after a no-question close (#781). **Complete:** no — native-Windows build and run (#786), five rules honored in Modules 2 and 3b only (#791, #792), and unregistered rules (below). **Concise:** unchanged; the generation-size rule sits about 290 lines below the action it governs (#779), and the error-handling block is restated across eight skill files (#798).
- **Verified as correct, so the next audit need not re-check it.** INV-400 to INV-410 are cited on their rules' lines except INV-404 at `:755` (#787); all 31 INV-366 sites; INV-225, INV-264, INV-393 and INV-394 at their Module 2 and 3b sites; INV-360, 362, 363, 364, 366, 368, 369, 371, 372, 374, 375, 377, 379–383, 387, 388, 390–392, 395–398, 407, 409 (live ledger) and 410 fully honored; the INV-050 notes #616, #618, #685 and #686; every quoted section pointer in Modules 0, 1, 4 and 7, onboarding and graduation; every enforcer path named in `INVARIANTS.md` exists.
- ⚠️ **Coverage limits.** The conversational invariants (INV-251, INV-006, INV-014, INV-005/008/009 and every gate-ordering rule) govern a live turn and were **not tested**; they need `dry-run` phase 3. #786's native-Windows route and #794's isolation question rest on behavior this environment cannot exercise (a Windows shell; how Claude Code loads `./.claude/CLAUDE.md`).
- ⚠️ **This run's own mistakes, reported.** Two of its findings are defects the same session introduced earlier that day: #770's decision-word pattern (#778) and the INV-404 citation placed at a sentence end (#787).
- **DEFERRED INVARIANT — awaiting the maintainer's sign-off; NOT minted.** The recap renderer draws a Markdown subset, and a diagram is referenced from the recap, never embedded. The rule already shipping, quoted:
    - ⛔ **Do not embed the Mermaid source into `docs/bootcamp_recap.md`.** — in `source/skills/module-01-business-problem/phase2-document-confirm.md`

  **Why it is not an existing invariant:** the `IMPLEMENTED.md` block for INV-389 quotes this line as "a pre-existing rule, and NOT the one being deferred … no registered invariant governs the recap renderer's Markdown subset"; INV-091 governs offline rendering, not what the recap may contain; INV-142 governs how a construct is drawn once it is present.

  The drafted wording:

  **INV-NNN** — Content written into `docs/bootcamp_recap.md` MUST stay within the Markdown subset the bundled recap renderer draws (headings, bullets, `**Label:**` lines, plain text, `![alt](path)` images); a diagram or other fenced block MUST be referenced from the recap by path, never embedded, because a construct the renderer does not handle reaches the PDF as literal source text. Enforced by no test today; `conformance.py reverse-check` counted the line as cited because INV-091 sits in the sentence before it.

  *(written as NNN deliberately: this command cannot mint an id, and a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

  **HELD 2026-10-22:** the maintainer held it at review: no test enforces the rule, and the drafted wording lists the renderer's Markdown subset, which can go stale. Revisit when a test enforces the rule and `generate_recap_pdf.py` states its supported subset in one place the invariant can point to.
- **DEFERRED INVARIANT (resolved INV-271, folded in at review 2026-10-22 as a dated note on the invariant it extends rather than minted as a new id).** Graduation offers to re-capture a missing visualization before rendering the recap. The rule already shipping, quoted:
    - ⛔ **(INV-193) Offer the remedy — it is cheap while the artifacts are still on disk.** — in `source/skills/graduation/SKILL.md`

  **Why it is not an existing invariant:** INV-193 governs where an external denominator comes from; INV-271 governs reporting a missing manifest. Neither says to offer a re-capture (#787 re-cites the line).

  The drafted wording:

  **INV-NNN** — When graduation's coverage check reports an expected visualization with no capture manifest, graduation MUST offer to re-start that module's app and re-run the bundled capture, then backfill the recap, before rendering it; declining MUST NOT block graduation.

  *(written as NNN deliberately: this command cannot mint an id, and a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*
- **DEFERRED INVARIANT (resolved INV-411, registered by the maintainer 2026-10-22, after an amendment).** Module Completion's recap structural check never blocks completion, and a check that cannot run is recorded. The rule already shipping, quoted:
    - ⛔ **Non-blocking and Bootcamper-invisible (INV-012).** — in `source/skills/bootcamp-onboarding/module-completion.md`

  **Why it is not an existing invariant:** INV-012 covers invisibility only; the non-blocking clause lost its INV-048 credit in `589a18d0` (#685), and no invariant states that the per-module `--check` never blocks. The same line says "If the script is missing or fails to execute, continue silently", which sits uneasily with INV-163 ("a verification check that cannot run … MUST be recorded as skipped").

  The drafted wording:

  **INV-NNN** — Module Completion's recap structural check MUST NOT block module completion: a finding is corrected in the just-appended recap section, and the module completes whether or not the check finds anything or can run. How an unrunnable check is reported is INV-163's to govern, not this invariant's. No test enforces it today.

  *(written as NNN deliberately: this command cannot mint an id, and a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*
- **DEFERRED INVARIANT (resolved INV-412, registered by the maintainer 2026-10-23, after an amendment).** Which module may write a source's `record_count`. The rule already shipping, quoted:
    - ⛔ **`record_count` stays the measured count:** — in `source/skills/module-04-data-collection/SKILL.md`

  **Why it is not an existing invariant:** the line cites INV-243, which governs reconciling a per-source figure shown to the Bootcamper, not who writes the field; INV-326 comes closest, for samples; INV-402 governs the registry entry's existence (#787 re-cites the line).

  The drafted wording:

  **INV-NNN** — A source's top-level `record_count` in `config/data_sources.yaml` MUST be written only by the module that collects or generates the source file and counts it (Data collection), as the measured count; no earlier module writes it, and it stays null until measured. A sample's or subset's own `record_count` is INV-326's, not this invariant's. No test enforces it today.

  *(written as NNN deliberately: this command cannot mint an id, and a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*
- **PROPOSED AMENDMENT to INV-094 — applied 2026-10-23 by the maintainer.**
    - (a) a database backup under the reserved top-level `backups/` directory (a `pg_dump` for PostgreSQL — via `docker exec` when the database runs in a container — or a file copy of the SQLite repository) — in `specs/INVARIANTS.md`

  The shipped backup runs `<runtime> exec` (`graduation/database-backup.md:47-49`), as INV-195's 2026-10-15 (#613) note requires, and that note forbids `docker exec` in shipped skills; INV-050's 2026-07-26 clarification removed "reserved" from `backups/`. **What breaks if it does not change:** a later edit can restore `docker exec` and cite INV-094 as permission.

  **INV-094** — (⚠️ **Dated note, 2026-10-22 (production-readiness-audit-2026-10-22): the container command and the directory's status; the bundle's contents are unchanged.** A PostgreSQL backup in a container runs through the recorded container runtime (`<runtime> exec`, INV-195), never a hard-coded `docker exec`, and `backups/` is a top-level directory without the "reserved" status INV-050's 2026-07-26 clarification removed. The rules above still bind.)
- **PROPOSED AMENDMENT to INV-059 — applied 2026-10-23 by the maintainer.**
    - never rewriting a completed `## Module N:` section — in `specs/INVARIANTS.md`

  Recap sections are now name-based, `## {Name} — {timestamp}` (`module-completion.md:78`; the example recap), and `recap_checkpoint.py` protects `## {module}` sections. The property holds; the literal heading is stale.

  **INV-059** — (⚠️ **Dated note, 2026-10-22 (production-readiness-audit-2026-10-22): the protected heading is the module's named section; the property is unchanged.** "A completed `## Module N:` section" reads as a completed module section, headed `## {Name} — {timestamp}` since module numbers left bootcamper-facing text (INV-079). The rules above still bind.)
- **PROPOSED AMENDMENT to INV-093 — applied 2026-10-23 by the maintainer.**
    - at the start of Data collection (Module 4), after the Bootcamper's data volume is known and before any load — in `specs/INVARIANTS.md`

  The prompt runs at Data collection Step 8a, after all sources are collected (`module-04-data-collection/SKILL.md:1241-1242`; `onboarding-flow.md:185-187`), not at the start of the module. `module-01-business-problem/phase1-discovery.md:414` and `module-02-sdk-setup/SKILL.md:1737` repeat "at the start".

  **INV-093** — (⚠️ **Dated note, 2026-10-22 (production-readiness-audit-2026-10-22): where in Data collection the prompt runs; the once-only rule and its conditions are unchanged.** "At the start of Data collection" reads as Data collection Step 8a, after every source is collected and its volume measured, and before any load. The rules above still bind.)
- **PROPOSED AMENDMENT to INV-047 — applied 2026-10-23 by the maintainer.**
    - A banner is presented, "GRADUATION". — in `specs/INVARIANTS.md`

  Graduation ships "BOOTCAMP GRADUATION" (`graduation/SKILL.md:47`, renamed 2026-08-12 in `3017e0e2`); no invariant records the rename.

  **INV-047** — (⚠️ **Dated note, 2026-10-22 (production-readiness-audit-2026-10-22): the banner's text.** The banner reads "BOOTCAMP GRADUATION" since 2026-08-12 (`3017e0e2`). The rule above still binds.)
- **PROPOSED AMENDMENT to INV-102 — applied 2026-10-23 by the maintainer.**
    - after the GRADUATION banner and before the model/effort prompt it presents a journey map (all selected modules shown ✅ experienced, Graduation 🔄 as the current/final stage — in `specs/INVARIANTS.md`

  The shipped banner and journey-map label are "BOOTCAMP GRADUATION" and "Bootcamp graduation 🔄" (`graduation/SKILL.md:47`).

  **INV-102** — (⚠️ **Dated note, 2026-10-22 (production-readiness-audit-2026-10-22): the banner and stage names.** "The GRADUATION banner" reads as the BOOTCAMP GRADUATION banner, and "Graduation 🔄" as "Bootcamp graduation 🔄", since 2026-08-12 (`3017e0e2`). The rules above still bind.)
- **PROPOSED AMENDMENT to INV-317 — applied 2026-10-23 by the maintainer, amended at review.**
    - It ships today in `/dry-run` (its command, skill and phase 3) and in `/production-readiness-audit` (its command and Step 8, which says to follow dry-run's discipline). — in `specs/INVARIANTS.md`

  The rule also ships in `/auto-test`, `/feedback-to-issues`, `/retrofit-from-public`, `/delegate-to-mcp-server` and `/release-cycle`, so the enumeration is stale.

  **INV-317** — (⚠️ **Dated note, 2026-10-22 (production-readiness-audit-2026-10-22): the sites are every maintainer run that produces findings; the rule is unchanged.** The list above is a sample taken when the rule was registered; the rule binds every maintainer run that produces findings, whatever skill runs it. The rules above still bind.)
- **Establishes no invariant of its own.** This audit modifies no shipped or maintainer-surface file beyond this record, so it adds no hard-rule line. It queues 4 new invariants and 6 amendments above for `/review-invariants` (INV-365); the maintainer runs it to decide them.
- **Commit:** committed (hash not recorded)
- **Archive commit:** ee4788d (a commit of the archived repository; see `specs/README.md`)

## open-me-first-says-only-what-the-manifest-includes

- **Implemented:** 2026-10-01 (**Not a spec** — a dated record of one issue-driven run, #321, spec revision 1; source: `/dry-run` 2026-10-01 phase 2, P2-1, `Source: self-observed (assistant dry run)`)
- **Commit:** uncommitted
- **Files changed:** `source/scripts/package_bootcamp.py` (`open_me_first()` and new helpers `included_parts()`, `_share_block()`, `_transfer_block()`, `_restore_step()`, `_para()`, `_series()`), `source/skills/bootcamp-onboarding/packaging.md` (Step 4's `OPEN_ME_FIRST.md` bullet), `source/skills/graduation/database-backup.md` ("Restore" opening sentence), `tests/test_open_me_first_matches_the_manifest.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` and `invariant-manifest.json` are unchanged.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.37.16 (Senzing "current"), 2026-10-01, `get_capabilities`. Re-confirmed, not assumed: the change is the packager's own text about its own archive. The restore steps it now prints (copy a SQLite file back to `database/`; `pg_restore`, or `psql <` for a plain dump, into a fresh database) are SQLite and PostgreSQL steps already stated in `graduation/database-backup.md`, quoted from there, not Senzing facts. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a). The change is one function and its tests in one script, plus two one-sentence doc edits.
- **Summary:** `OPEN_ME_FIRST.md` now says only what `PACKAGE_MANIFEST.json`'s `included` list carries. Before, its "Start here" and "What this package is" sections were static text. A pre-graduation `transfer` package told the recipient it carried "the revisit bundle (state snapshot and database backup)" and to open `docs/REVISIT_BOOTCAMP.md`, when neither was in the archive.
  - **Parts.** `included_parts()` reads the manifest's posix paths only, never the disk, per the issue's table: the recap PDF, a database backup (under `backups/revisit/database/`), a state snapshot (`RESUME_STATE.json` or `backups/revisit/state/`), the restore guide, `config/`, `docs/mapping/`, `src/`, keepsakes (a `.pdf` directly under `docs/`), visualizations and `production/`.
  - **Complete package.** With every part included, the text is byte-identical to the old static text: prose is wrapped at 85 columns, which reproduces the original line breaks. This was checked against the pre-change function on `tests/test_package_bootcamp.py`'s fixture for both profiles.
  - **Start here.** Without the recap PDF, it says the recap PDF is written at graduation and is not in this package, and points at the manifest's `included` list.
  - **Transfer, partial.** It says the package is partial, lists what it carries and what it does not. Then: with the guide, the "To resume" pointer, plus "no database backup" when there is none. With a backup and no guide, each backup's path and its restore step by file type (SQLite, `.dump`, or the path alone), and that no full restore guide is included. With neither, that the recipient must redo SDK setup, the database and the load.
  - **Share, partial.** The keepsakes, visualizations and `production/` are each named only when included.
  - **Docs.** `packaging.md` Step 4 and `database-backup.md` "Restore" now describe the recap-PDF and restore-guide pointers as conditional.
  - **Tests.** `tests/test_open_me_first_matches_the_manifest.py`, 20 tests, stdlib only, loading the script as `tests/test_package_bootcamp.py` does. One fixture per acceptance case: no bundle and no guide, everything, database only, restore step by file type, guide without a backup, present but excluded (secret pattern and unreadable), recap PDF in both profiles, each share part. Each case also checks the issue's rule that every path the contents sections name is in `included`. Each partial case's predicate is also run against a static stand-in (the real function fed a complete package's `included` list) and must fail there. Replacing `open_me_first()` with the pre-#321 static function fails 13 tests. `test_open_me_first_points_at_the_restore_guide` is unchanged and passes.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **DEFERRED INVARIANT — awaiting the maintainer's sign-off; NOT minted.** `OPEN_ME_FIRST.md` says only what the manifest includes. The rule already shipping, quoted:
    - ⛔ **Included means "listed in ``included``", never "exists on disk"** — in `source/scripts/package_bootcamp.py` (`included_parts()` docstring) — **cite INV-NNN**

  **Every site a citation must reach:** the docstring above; `open_me_first()`'s docstring in the same file; and `packaging.md` Step 4's `OPEN_ME_FIRST.md` bullet, which states the conditional pointers. **Checked, not a site:** `graduation/database-backup.md` "Restore" names the condition but states no rule of its own.

  ⚠️ **Why a new id, and why it may wait.** The packaging feature's own invariant, Draft 1 of 2 in `specs/the-bootcamp-cannot-leave-the-machine-it-was-built-on.md`, is HELD until `dry-run` phases 2 and 3 have exercised the flow. It says the manifest names what was included and excluded, and says nothing about what `OPEN_ME_FIRST.md` claims. Phase 2 of the 2026-10-01 dry run found exactly that gap. The maintainer may fold this wording into Draft 1 when registering it, or hold it with Draft 1.

  The drafted wording:

  **INV-NNN** — Every statement `OPEN_ME_FIRST.md` makes about what a package contains MUST be built from `PACKAGE_MANIFEST.json`'s `included` list, never from what exists on disk or from static text, so the two can never disagree. Every path it names as included MUST appear in that list. A part that is not included (the recap PDF, the database backup, the state snapshot, the restore guide, `config/`, the mappings, `src/`, the keepsakes, the visualizations, `production/`) MUST NOT be named as included, and the text MUST say plainly what is missing and what the recipient does instead: open the manifest's `included` list when there is no recap PDF; restore a backup by its file type when there is no restore guide; redo SDK setup, the database and the load when there is neither a backup nor a guide. The pointer to `docs/REVISIT_BOOTCAMP.md` MUST appear only when that file is included. Enforced by `tests/test_open_me_first_matches_the_manifest.py`. (Source: GitHub issue #321.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

  **HELD 2026-10-02:** held with the packaging feature's Draft 1
  (`the-bootcamp-cannot-leave-the-machine-it-was-built-on`, held 2026-08-27), whose manifest rule this
  extends to `OPEN_ME_FIRST.md`. The 2026-10-01 dry run's phase 2 exercised packaging and found this
  gap; phase 3 has not yet exercised it. Revisit with Draft 1 once `dry-run` phase 3 has exercised
  packaging, and register the two together or fold this into it.

- **Otherwise establishes no new invariant.** The restore steps quote `graduation/database-backup.md` (INV-094's single implementation, INV-048), and no exclusion rule, path or manifest field changed. No ⛔ rule is demoted in shipped text.

## the-bootcamp-cannot-leave-the-machine-it-was-built-on

- **Implemented:** 2026-08-26
- **Files changed:** **new** — `source/scripts/package_bootcamp.py`, `source/scripts/secret_patterns.py`, `source/skills/bootcamp-onboarding/packaging.md`, `source/commands/package-bootcamp.md`, `source/skills/graduation/database-backup.md`, `tests/test_package_bootcamp.py`, `tests/test_secret_patterns_are_shared.py`, `tests/test_database_backup_has_one_implementation.py`; **changed** — `source/skills/graduation/SKILL.md` (Step 6a now cites the shared procedure; one discoverability line in the closing announcement), `specs/INVARIANTS.md` (INV-050's layout tree gains `backups/packages/`), `MIGRATION.md` — the Kiro `slash-backup-project.md` and `scripts/backup_project.py` entries are marked **superseded** by this flow (the packaging command/workflow and `scripts/package_bootcamp.py` respectively), while `hooks/backup-before-load.json` is left explicitly **open**: an automatic pre-load backup is a different decision from a bootcamper-invoked one that asks before it writes — `tests/test_invariant_layout_tree.py` (the pinned directory count).
- **MCP re-check:** n/a (no Senzing fact). This spec asserts nothing about Senzing, the SDK, the entity specification or the MCP server — it concerns the plugin's own artifacts, file layout and interaction layer — so there is no server fact to re-verify and no absence claim to substantiate; the spec says so itself and exempts the `owner-checked:` clause on that basis. `get_capabilities` confirmed server **1.33.0** at the start of this session.
- **Summary:** ⛔ **This is a NEW FEATURE, not a defect repair, and it is the one implementation in this run that a maintainer should review before trusting.** It adds a user-facing command, an any-time conversational flow and a bundled script. Everything below is verified and the suite is green, but the judgment that it should exist at all was the spec author's and mine, not the maintainer's — and the spec's own `## Invariants introduced` says the wording *"Requires maintainer-approved wording before implementation"*. Nothing is pushed. **Criterion walk — thirteen of fourteen met, one partial.** (1) `/package-bootcamp` reaches `packaging.md` from any point and writes `backups/packages/senzing-bootcamp-<profile>-<YYYYMMDD>.zip`; ⚠️ *"works at any point"* is verified structurally (an INV-254-style any-time flow, no module precondition) — a live bootcamp invocation is `dry-run` phase 3's. (2) One pinned numbered 👉 question precedes any write, its sizes come from `--dry-run`, and option 3 writes nothing; **that the dry run writes nothing is tested**, including that it does not even create the output directory. (3) The `share` archive is asserted over a fixture to carry no `*.db`/`*.sqlite`, no `data/raw/`, no `data/temp/`, no `.env`, no `licenses/`, no `config/license.json`, no `logs/`, no `.git/`, no caches — **and** a positive test that it does carry the results, so the exclusions are not passing vacuously. (4) `transfer` carries the revisit state snapshot **and** the database backup, and `OPEN_ME_FIRST.md` points at `docs/REVISIT_BOOTCAMP.md`; it is also asserted **not** to carry the live `database/G2C.db` — the backup travels, the working repository does not. (5) Step 6a's procedure is factored into `graduation/database-backup.md`, both callers cite it, and a test asserts **neither kept a copy of the branch** (Step 6a is sliced out and checked for `pg_dump`, with an anti-vacuity assertion that the slice is non-empty and does cite the file). (6) Running the packager twice shows the second archive contains neither the first nor any `packages/` member. (7) A file containing a PEM private key is excluded and **named with its class** in the manifest, a clean sibling in the same directory still travels, the manifest does **not** echo the secret, and `tests/test_secret_patterns_are_shared.py` asserts the packager's pattern string and `write-gate.py`'s inline copy are byte-identical. (8) A symlink resolving outside the project root is skipped and named (resolve-then-compare, the INV-200 rule). (9) One top-level directory, both orientation files at its root, and the manifest records profile, plugin version, date, `modules_completed`, per-file SHA-256 and size, and the exclusion rules — all asserted. (10) `testzip()` runs, the one-directory shape is re-checked, a `.sha256` sidecar is written, and the digest is asserted to appear in stdout — the archive is never announced unread (INV-067). (11) Nothing is transmitted; the closing line says so and a test asserts it. (12) Graduation gains exactly one discoverability line, as a **statement** with no 👉 and no output path — INV-251 untouched. (13) ⚠️ **Partial:** `backups/packages/` is in INV-050's tree; the **new invariant is deferred** (below). (14) stdlib `zipfile` only, no `tar`/`zip` binary, no assumption about the Bootcamper's language. **Exercised, not merely unit-tested:** the packager was run against a realistic fixture project carrying one of everything it must and must not take — both profiles, dry run and real write, twice for self-exclusion — and the finished archive was extracted and read as a recipient would. That is how the `docs/mapping/` leak was found (see deviations). Suite green at **3,605 passed, 3 skipped** (+48 tests); `conformance.py rules` **0** sections citing no invariant; `citations.py verify` clean; `coverage_reports.py shipped` clean. ⚠️ **A pre-existing test brittleness surfaced and was worked around rather than papered over:** `test_conformance_sees_a_rule_beside_a_citation` validates the **truncated display string** `since` prints rather than the source line, so a stop sign ~800 characters into a 991-character line was reported and then rejected as "not a hard rule". `classify()` accepts the full line. Rather than change the test, the discoverability rule was moved onto its own line — better prose, line-anchored, and legible to every conformance view.
- ⛔ **DEFERRED INVARIANT — and this one the spec itself says must be approved before implementation.** The spec's `## Invariants introduced` carries a fully drafted statement with `INV-NNN` unassigned and the note *"Requires maintainer-approved wording before implementation."* Step 5 requires sign-off and the maintainer is away, so **no ID was minted and nothing was appended to INVARIANTS.md's invariant list**. ⛔ **SPLIT IN TWO on 2026-08-27** by the maintainer's decision (`invariant-review-2026-08-27`), so this is now **two** drafts needing **two** consecutive IDs, not one: *Draft 1 of 2* — what the archive **is** (profiles, contents, exclusion set, byte-level secret scan with no file-type allowlist, symlink resolution, `testzip()` + SHA-256 verification, non-transmission, INV-094 reuse); *Draft 2 of 2* — what the Bootcamper **consents to** (exactly one pinned numbered 👉 question before any write, sizes from a `--dry-run` measurement rather than an estimate, cancel writes nothing). Both are in the spec's `## Invariants introduced`. On approval of either or both, mint the next free ID(s), append with index entries in the same edit, cite Draft 1 at the contents/verification rules and Draft 2 at `packaging.md:25` and `:58`, then re-run `coverage_reports.py shipped`. ⚠️ **This sentence was itself stale for one day** — it said "mint the next free ID" singular, having been written before the split, and a review on 2026-08-27 read the wrong count off it. That is the **third** instance of the class the note below records: a deferral bullet that stops tracking the diff. Corrected rather than annotated because a wrong instruction is worse than a missing one. ⚠️ **Amended 2026-08-26** by `production-readiness-audit-2026-08-26` / `specs/the-packaging-consent-gate-is-an-unregistered-guarantee.md`: this bullet originally said the drafted wording *"is already in the spec file and needs no restating here"*, which pointed at a draft written **before the conversational layer existed** and so silently omitted the consent gate. The draft has been extended to cover it, and the rules this feature ships are now listed individually — a deferral written against a pre-existing draft inherits that draft's blind spots, which is the lesson.
  - **The rules this feature ships, each unregistered pending the ID above:**
    - `skills/bootcamp-onboarding/packaging.md:8` — ⛔ the plugin writes the archive and stops; it never uploads, emails or attaches it *(covered: "MUST NOT be transmitted anywhere by the plugin")*.
    - `skills/bootcamp-onboarding/packaging.md:25` — ⛔ run the dry run first; the question quotes a measured size, never an estimate *(**was uncovered**; now in the draft's consent-gate clause)*.
    - `skills/bootcamp-onboarding/packaging.md:58` — ⛔ option 3 writes nothing at all *(**was uncovered**; now in the draft's consent-gate clause)*.
    - `skills/bootcamp-onboarding/packaging.md:63` — ⛔ run the shared database-backup procedure, never a second SQLite-vs-PostgreSQL branch *(covered by the reuse clause; cites INV-094/INV-048 at the rule)*.
    - `skills/bootcamp-onboarding/packaging.md:96` — ⛔ there is no file-type allowlist; every member is scanned and an unexamined member is excluded *(added 2026-08-26 by `specs/the-packager-secret-scan-skips-the-files-most-likely-to-be-secrets.md`; covered by the draft's corrected secret-scan clause. ⚠️ **This line was missing from this list for one iteration** — the rule shipped in iteration 4 and the list was not extended, which is the same deferral-not-written-against-the-diff mistake this very bullet was rewritten to fix. Caught by `production-readiness-audit-2026-08-26d` reading the one hard-rule line `since` attributed to that round)*.
    - `skills/graduation/database-backup.md:3` — ⛔ this file is the one implementation, two callers cite it *(covered by the reuse clause)*.
    - `skills/graduation/database-backup.md:21` — ⛔ when `database_type` is indeterminate, do not guess a branch *(**relocated**, not new — INV-094 governs it and the file cites INV-094)*.
    - `skills/graduation/SKILL.md` Step 6a — ⛔ follow `database-backup.md` *(covered by the reuse clause)*.
    - `skills/graduation/SKILL.md` closing — ⛔ the discoverability line is a statement naming no output path *(cites INV-251 at the rule)*.

  **HELD 2026-08-27:** ⛔ **Held, not merely unapproved.** The maintainer's stated reason: every
  other invariant registered on 2026-08-27 describes behavior that shipped and was exercised,
  whereas **this feature has never run in a live bootcamp** — and its most serious defect, a
  `.pem` private key packaged into an archive meant for someone else, was found only by executing
  it against a hostile fixture after static reading had passed it twice. Registering it now would
  mean amending a fresh invariant rather than approving a settled one. Revisit after `dry-run`
  phases 2 and 3 have exercised the flow.

  ⚠️ **Moved here from `specs/the-bootcamp-cannot-leave-the-machine-it-was-built-on.md` on
  2026-09-21 (#58), verbatim.** That file still carries the same paragraph and is no longer read
  by anything: `specs/` is frozen under INV-307, so it cannot be edited to say so. The ledger is
  the live copy; the spec is the 2026-08-27 record.
- **Commit:** committed (hash not recorded)
- **Archive commit:** e744eac (a commit of the archived repository; see `specs/README.md`)

## worked-steers-notify-only-for-bootcamper-caused-errors

**Not a spec.** Queues one amendment from GitHub issue #99 (feedback triage 2026-12-01) for
`/review-invariants` (INV-365). Nothing in the plugin has changed yet.

- **PROPOSED AMENDMENT to INV-352 — applied 2026-12-01 by the maintainer.**
    - ⛔ **(INV-352) The trigger is a named condition, not a disposition.** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - **At most one per module, and only the first.** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - `👉 **What would you ask the AI to change to fix this? Say it in your own words.**` — in `source/skills/bootcamp-onboarding/ground-rules.md`

  A Bootcamper hit two compile failures that were the guide's own slips (#95, #96), and each one
  stopped the run to ask them how to fix code they did not write: "Compile failures slow me down
  and erode trust." The maintainer decided on 2026-12-01 that the Bootcamper is told about an
  error only when something they specified caused it, and that an error from the AI's own choice
  is fixed silently. As it reads today, INV-352 requires the opposite.

  **INV-352** — (⚠️ **Dated note, 2026-12-01 (#99): a worked steer is shown only for a failure the Bootcamper's own input caused; the AI's own failures are fixed silently. This supersedes the "one per module, only the first", "never dropped" and ask-first clauses above and withdraws the "cannot learn to steer it" rationale.** Before showing anything for a trigger, the guide MUST classify it. It is **Bootcamper-caused** only when the failure's own evidence (the error text, the `EMPTY` line or the audit finding, quoted, never inferred from the guide's reasoning, INV-080) names something the Bootcamper specified: their source data, a mapping or other choice they made, or a value or requirement they gave. Every other failure, including any the guide cannot tie to such an input, is **internal**. For a Bootcamper-caused failure, in any Act 2 hands-on module, the guide MUST say, before fixing it, what failed (quoting the evidence) and which choice of theirs caused it. It MUST then end the turn on one pinned 👉 asking how they want to change that choice (INV-247, INV-251), fix it as they direct, and never ask twice for the same failure (INV-006). An internal failure MUST be fixed with no steer, no question and no narration of the fix, and recorded only in `config/bootcamp_progress.json` `steer_triggers` with `cause: "internal"`. A reversal (trigger 2) is internal, and its silent filing is unchanged. The guide MUST NOT stage a failure, and Act 1 modules show none. Enforcement moves with the rule: `tests/test_worked_steers.py`, `failed-run-net.py`, `module-completion.md` Step 0b and the example recap's `Worked steer shown:` line (INV-065) are updated by #99's implementation.)
- **Commit:** uncommitted

## invariant-review-2026-12-01b

**Not a spec.** Review session record.

- **Applied:** the PROPOSED AMENDMENT to INV-352 (#99): a dated note under INV-352 limiting worked steers to failures the Bootcamper's own input caused; the AI's own failures are fixed silently.
- **Registered:** none. **Held:** none new; the four held blocks were not revisited (no revisit condition met).
- **Remaining:** pending 0. The plugin still ships the pre-amendment behavior until #99 is implemented.
- Establishes no invariant of its own.
- **Commit:** uncommitted

## derived-programs-are-checked-for-leftover-names

- **Implemented:** 2026-12-01 (**Not a spec** — a dated record of one issue-driven run, #96, spec revision 1; source: feedback 2026-12-01, Module 7 Query, Visualize and Discover, `Source: bootcamper-reported`)
- **Commit:** uncommitted
- **Files changed:** `source/skills/bootcamp-onboarding/ground-rules.md` ("Building and running a program" → "Every language" gains one bullet), `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md` (step 3c points at it after saving `results_server`), `tests/test_derived_program_leftover_names.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.47.2 (Senzing "current"), 2026-12-01, `get_capabilities`. Re-confirmed, not assumed: the change tells the guide to search a program it derived for the source program's names before building it. It names no SDK method, attribute, flag, error code or server tool, and the only build behavior it states (a Python build does not report an unresolved name; a name that still resolves builds) is about the language toolchains, not Senzing. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a). Two prose edits and one guard, following the pattern of the existing pointer sites into "Building and running a program".
- **Summary:** in Module 7 step 3c a Bootcamper's `results_server.java`, copied from their `truthset_server.java` with its class renamed, failed `javac` on a missed qualified reference (`TruthsetServer::eid`). Nothing told the guide to look for leftover names when it derives one program from another, and the build cannot be relied on to catch one.
  - **The rule.** One ⛔ "Every language" bullet in `ground-rules.md` → "Building and running a program", the section INV-370 makes the one statement of how a program is created, built and run. It defines a derived program (copied or adapted by hand, or a script's copy the guide then adapts, so Module 7's Python `--emit-standalone` copy counts without being named), applies in every language, Python included, and says why (the build is no reliable catch). Once the derived file is written and adapted and before its first build, the guide searches it with its own file-search tool, never a shell command, for the source program's `<name>` and top-level class, type or module name, in any letter case (`truthset_server`, `TruthsetServer`), and nothing else. Each hit is renamed, or left only when meant to stay (a comment naming the model). No hits: build. The Bootcamper is told nothing, since nothing failed (INV-352's scope is untouched). A program written fresh is not checked. No language syntax and no command (INV-002).
  - **The pointer.** Module 7 step 3c, right after it saves the program `results_server` in `src/server`, says the server is a derived program and gets the check the section states (INV-300), in every language, Python included, against whichever program it was derived from. It restates none of the rule. Which program a non-Python server derives from stays out of scope, as the issue says. Module 3b's server step reaches the rule through the section it already cites.
  - **Tests.** `tests/test_derived_program_leftover_names.py`, 19 tests, stdlib only, reading `source/` (so it holds for every assistant). `rule_problems` checks the bullet is in the section's "Every language" list, once, with each clause, no fenced block and no code span beyond `<dir>`, `<name>` and the two example names. `stated_once_problems` checks no other shipped Markdown file carries the rule's clauses. `pointer_problems` checks step 3c's pointer follows the save, names the check, cites the section and INV-300, says Python included, and restates nothing. Each has negative controls on mutated text: the bullet removed, moved out of the list, doubled, Python dropped, a shell command allowed, letter case dropped, the keep clause dropped, the Bootcamper told, a `grep` span, a fenced command, a copy in Module 7, the pointer or its citation dropped, and a restatement in step 3c.
  - ⚠️ **What the guard cannot establish:** that a live guide runs the search, recognizes a leftover name, or renames it correctly. That needs a real derived program, which is `dry-run` phase 3's to exercise.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **DEFERRED INVARIANT (resolved INV-459, registered by the maintainer 2026-12-02).** A program the guide derives from another is searched for the other's names before its first build. The rule already shipping, quoted:
    - ⛔ **A derived program is checked for leftover names before its first build.** — in `source/skills/bootcamp-onboarding/ground-rules.md` — **cite INV-NNN**

  **Every site a citation must reach:** the bullet above, in "Building and running a program" → "Every language"; and Module 7 step 3c's pointer in `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md` ("The results server is a derived program"), which cites INV-300 today. **Checked, not a site:** Module 3b's non-Python server step (`phase1-visualization.md`) already cites the section, so the rule reaches it there; the issue scopes a second pointer out.

  ⚠️ **Why a new id and not an amendment to INV-370.** INV-370 makes the section the one statement of how a program is created, built and run, and says nothing about what a program must be checked for before it is built. The maintainer may prefer a dated note under INV-370 instead; the wording below is written to stand alone either way.

  The drafted wording:

  **INV-NNN** — When the guide writes a program by copying or adapting another program, by hand or by adapting a copy a script wrote, it MUST, after the derived file is written and adapted and before its first build, search that file with its own file-search tool, never a shell command, for the source program's `<name>` and its top-level class, type or module name, each matched in any letter case, and for nothing else. Each hit MUST be renamed to the new program's name, or left only when it is meant to stay, such as a comment naming the program the new one was modeled on. This applies in every language, Python included, because the build is no reliable catch: a Python build reports no unresolved name, and a leftover name that still resolves builds cleanly. The check is silent: the Bootcamper is told nothing, since nothing failed. A program written fresh is not checked. The rule is stated once, in `ground-rules.md` → "Building and running a program", with no language's syntax (INV-002), and a step that derives a program points there (INV-300). Enforced by `tests/test_derived_program_leftover_names.py`. (Source: GitHub issue #96.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## failures-are-classified-by-cause-before-anything-is-shown

- **Implemented:** 2026-12-01 (**Not a spec** — a dated record of one issue-driven run, GitHub issue #99; source: feedback triage 2026-12-01, `Source: bootcamper-reported`)
- **Commit:** uncommitted
- **Files changed:** `source/skills/bootcamp-onboarding/ground-rules.md` ("Worked steers" rewritten by cause; the silent-filing section's "The same reversal can also be the module's worked steer" bullet deleted), the four Act 2 `SKILL.md` pointers (`module-04-data-collection`, `module-05-data-quality-mapping`, `module-06-data-processing`, `module-07-query-visualize-discover`), `source/skills/bootcamp-onboarding/module-completion.md` (Step 0b), `source/scripts/failed_run.py` (now also holds `evidence_line`), `source/scripts/failed-run-net.py`, `source/scripts/checkpoint-tick.py`, `source/hooks/fallbacks/failed-run-net.md`, `source/hooks/fallbacks/checkpoint-tick.md`, `source/hooks/README.md`, `source/docs/examples/bootcamp_recap.example.md` and its regenerated `.pdf`, `hosts/kiro/files/skills/bootcamp-hooks-setup/SKILL.md` (the post-tool-use hook's disclosure), `.claude/skills/auto-test/transcript_lint.py` (`check_worked_steers` and its selftest cases), `tests/test_worked_steers.py` (rewritten), `tests/test_module_completion_step_0.py`, `tests/test_example_recap_shows_every_recap_element.py`, `tests/test_failed_run_net.py`, `tests/test_transcript_lint_reports_a_skipped_step.py`, `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged. `feedback.md` → "Silent in-run append" step 4 and graduation Step 0 were read and needed no change: both still describe the reversal's `filed` mark, which #99 leaves as it was.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.47.2 (Senzing "current"), 2026-12-01, `get_capabilities`. Re-confirmed, not assumed: the change is the guide's own interaction rule about its own failures, its progress-file record, two hooks and a transcript linter. The compile failures in the source feedback (#95, #96) are separate issues and no Senzing fact from them is carried here. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** restructured around the classification (race strategy B). "Worked steers" keeps its heading and `worked-steers` anchor, so every pointer and INV-352's "→ "Worked steers"" still resolve, but its body is now one statement by cause: the two triggers; ⛔ classify first (Bootcamper-caused only when the failure's own quoted evidence names their source data, a choice they made, or a value or requirement they gave; internal otherwise; a reversal always internal); ⛔ unsure is internal; "Bootcamper-caused: tell, then ask" (two lines, `What went wrong: …` and `Caused by your choice: …`, then the pinned `👉 **How do you want to change that choice? Say it in your own words.**`, the guide writing the code, `What the AI changed: {the change}, as you asked.`, the "not sure" smallest change in one line with no second question, never asking twice, the question already due, every verbosity because it ends on a 👉); ⛔ "Internal: fix it silently"; the record; ⛔ the resume guard on `asked`. The Bootcamper-facing flow no longer calls anything a "worked steer": what is shown is a notice. The module pointers' label changed from `**Worked steer.**` to `**Failures, by cause.**`, and each states the rule in a sentence and cites INV-300 and INV-352.
- **Summary:**
  - **The record.** `steer_triggers` entries gain a required `cause` (`bootcamper|internal`) and, on Bootcamper-caused entries, `asked` (`false` when written, `true` where the 👉 is asked). Every trigger in an Act 2 hands-on module is recorded, not only the first. An entry without `cause`, from a progress file written before #99, reads as `internal`, so no migration is needed. The `Worked steer shown:` checkpoint line is no longer written or read.
  - **Module completion, Step 0b.** For each Bootcamper-caused entry with `asked: false`, one late line from its `evidence` saying what failed, which choice caused it and what was changed, with no question, then `asked: true`. An internal or cause-less entry shows nothing. The reversal filings are unchanged. The sub-step's heading is now "Bootcamper-caused failures and the reversal filings".
  - **Hooks.** `failed-run-net.py` fires exactly as before (the module's first unrecorded failed run, INV-352's #910 note); its reminder now says to classify first, fix an internal failure silently, follow "Worked steers" for a Bootcamper-caused one, and record the entry with its cause. `checkpoint-tick.py`'s repair adds `cause`, internal when unsure, and still shows nothing late. The evidence line moved into `failed_run.py` (`evidence_line`), so the hook and the linter read one definition (INV-300). Both fallbacks, `hooks/README.md` and Kiro's hook disclosure say the same.
  - **The linter.** `check_worked_steers` now reports at WATCH, in each Act 2 hands-on module the walk finished and for every failed program run it grades, any turn from the failure through the module's end that has no 👉 and either quotes the failure's evidence line or carries `What went wrong:`. A Bootcamper-caused notice ends on its 👉 and is not reported. A failure no notice follows is no longer reported. The finding code is now `INV-352-failure-narrated` (was `INV-352-steer-missing`); a turn is reported once however many failures it narrates. `--selftest` passes with three cases for it: a narrated fix fires, a silent fix and a notice ending on its question stay silent.
  - **The example recap** has no `Worked steer shown:` line, and its PDF was regenerated with the built Claude package's `generate_recap_pdf.py` (13 of 13 images embedded). A first render from `source/scripts/` left the host placeholders unrendered and failed `test_example_recap_sync`'s colophon probe; the built generator is the one that test uses.
  - **Tests.** `tests/test_worked_steers.py` is rewritten for the new rule, with negative controls for every clause, among them the two #99 names: an internal failure that shows a notice (or asks), and a Bootcamper-caused notice without its cause (the line replaced, or dropped). It also fails if any superseded clause comes back in any skill file, and if the deleted cross-reference returns. **Tests changed because they asserted the superseded rule, and only those:** in `test_worked_steers.py`, the "at most one", "never dropped", ask-first, statement-form and checkpoint-note clauses, the per-module form checks and the cross-reference requirement; in `test_module_completion_step_0.py`, the late steer's clauses and the 0b heading (now the late notice's, with controls for an internal entry shown late, a cause-less entry shown, a notice without its cause and one never marked asked); in `test_example_recap_shows_every_recap_element.py`, item 5, which required one `Worked steer shown:` line and now fails on any; in `test_transcript_lint_reports_a_skipped_step.py`, `WorkedSteerIsReported` (now `ANarratedFailureIsReported`, with a control for each marker and for a notice that ends on a 👉), the finding code, and the walks of the #921 and #928 classes and `SKIPPING_WALK`, which now narrate their fix so the cases that must be reported still are. `test_failed_run_net.py` gained `TheReminderFollowsTheCause`, with two mutant controls, and two checks that the evidence line has one definition; no assertion there was removed. `test_checkpoint_tick_missing_records`, `test_hook_statements_hold_on_every_assistant` and every other test pass unchanged.
- **Verification:** `python3 -m tools.bootcamp_build check` and `python3 -m unittest discover -s tests` were run with `HOME` set to an empty directory under `.claude/worktrees/` and `PYTHONUSERBASE` at the real user base (fpdf2 present); their verdict lines are in the run's report. `.claude/skills/auto-test/transcript_lint.py --selftest` passes. Not run on a real assistant: whether a live guide classifies a failure correctly, stays silent about an internal one and asks about a Bootcamper-caused one is `dry-run` phase 3's to observe.
- **Invariant answer:** this work implements INV-352's applied 2026-12-01 note (#99) and establishes no new invariant. It does change what two registered invariants still state, so it queues two amendments for `/review-invariants` (INV-365). The issue asked for a "`DEFERRED INVARIANT` block"; a change to an invariant already in force takes the `PROPOSED AMENDMENT` shape (`review-invariants` → "Writing one"), so that is what is written. Each block also says why it carries no NNN id, as `tests/test_deferrals_do_not_name_a_literal_next_id.py` requires of every pending block that drafts wording.

- **PROPOSED AMENDMENT to INV-352 — applied 2026-12-02 by the maintainer.**
    - ⛔ **(INV-352) Classify the cause first, before showing anything.** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **(INV-352) When unsure, the failure is internal.** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **(INV-352) Internal: fix it silently.** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-352 still says a `Worked steer shown:` line in the checkpoint MUST prevent a second steer
  after a resume, and its #856, #857 and #910 notes still describe the first-trigger record, the
  late steer and a check that reports a failure no steer follows. The 2026-12-01 note superseded
  the rule those clauses served but did not restate them, so a reader of INVARIANTS.md today
  finds a resume guard and a linter description that the plugin no longer has. Left as it is,
  the next audit reads a shipped absence of `Worked steer shown:` as a breach.

  **INV-352** — (⚠️ **Dated note, 2026-12-01 (#99, implementation): the `Worked steer shown:` resume clause above is withdrawn, replaced by the trigger record's `asked` field, and the #856, #857 and #910 notes are restated for classification by cause; the 2026-12-01 note's rule is unchanged.** Each `steer_triggers` entry is `{"kind": "failure|reversal", "cause": "bootcamper|internal", "evidence": "<one line>", "filed": true|false, "asked": true|false}`. Every trigger in an Act 2 hands-on module, and every reversal in any module, MUST be recorded; `cause` is required, and an entry without it reads as `internal`; `asked` is on Bootcamper-caused entries only, `false` when written and `true` in the write at the step boundary where its 👉 is asked. On a resumed session an entry with `asked: true` MUST NOT be asked about again, and no `Worked steer shown:` line is written or read. At module completion (`module-completion.md` Step 0b), each Bootcamper-caused entry with `asked: false` MUST be shown late as one line, built from its evidence, naming what failed, which choice caused it and what was changed, with no question, and then marked `asked: true`; an internal or cause-less entry MUST show nothing. `failed-run-net.py` fires as the #910 note says, and its reminder tells the guide to classify the failure first and record its `cause`; `checkpoint-tick.py`'s repair adds `cause`, internal when unsure, and shows nothing late. `check_worked_steers` now reports at WATCH, in each Act 2 hands-on module the walk finished, any turn from a failed program run through the module's end that has no 👉 and either quotes the failure's evidence line (`failed_run.evidence_line`, the one definition the hook also reads) or carries `What went wrong:`; it no longer reports a failure that no notice follows. It sees whether a fix was narrated, not whether a cause was classified correctly; only `dry-run` phase 3 observes that. Enforced by `tests/test_worked_steers.py`, `tests/test_module_completion_step_0.py`, `tests/test_failed_run_net.py` and `tests/test_transcript_lint_reports_a_skipped_step.py`, which cannot establish that a live guide classifies, stays silent or asks.)
  *(No id is written as NNN deliberately here: this amends INV-352, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-065 — applied 2026-12-02 by the maintainer.**
    - ⛔ **No worked steer line** — in `tests/test_example_recap_shows_every_recap_element.py`

  INV-065's 2026-10-12 note (#518) requires the example recap to carry a `Worked steer shown:`
  line in an Act 2 module's Actions Taken. INV-352's 2026-12-01 note retired that line, and the
  example no longer carries it, so INV-065 as written now names a breach the plugin ships on
  purpose.

  **INV-065** — (⚠️ **Dated note, 2026-12-01 (#99): the fifth recap element of the 2026-10-12 note, a `Worked steer shown:` line in an Act 2 module's Actions Taken, is withdrawn, and the example recap MUST carry no such line anywhere.** INV-352's 2026-12-01 note retired the line: a Bootcamper-caused failure's 👉 and its answer are an ordinary Questions & Responses line, and an internal failure leaves no trace in the recap. The other four elements, what the example is, where it ships, that its PDF stays regenerable and that it holds no personal data are unchanged. Enforced by `tests/test_example_recap_shows_every_recap_element.py`, which fails naming the retired line wherever it appears.)
  *(No id is written as NNN deliberately here: this amends INV-065, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## data-processing-composes-flag-sets-without-the-inv-268-check

- **Implemented:** 2026-12-01 (issue #95)
- **Files changed:** `source/skills/bootcamp-onboarding/ground-rules.md`,
  `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`,
  `source/skills/module-06-data-processing/phaseD-validation.md`,
  `source/skills/module-03b-truthset-visualization/visualization-api-reference.md`,
  `tests/test_module07_step2_rules_beside_action.py`,
  `tests/test_flag_representation_is_stated_once.py` (new), `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** server 1.47.2, 2026-12-01, still reproduces. Tools called:
  `get_capabilities`; `get_sdk_reference(topic='parameters', filter='get_entity_by_record_id',
  language='java')` returns `getEntity(recordKey: SzRecordKey, flags: Set<SzFlag>)`, and for the
  entity-id variant the warning *"Argument 2 type differs across bindings — csharp: SzFlag?, java:
  Set<SzFlag>, python: int, rust: Option<SzFlags>, typescript: bigint."*;
  `get_sdk_reference(topic='response_schemas', filter='why_entities', language='java')` returns
  `whyEntities(entityId1: long, entityId2: long, flags: Set<SzFlag>)` with the same divergence
  warning for argument 3; `get_sdk_reference(topic='flags',
  filter='SZ_ENTITY_INCLUDE_ALL_RELATIONS', language='java')` returns rows carrying only
  `name`, `description`, `applies_to`, `source_file`, `composite_members`, `depends_on` and
  `response_paths`, none naming a binding or a type. So the flags parameter is still a collection
  in Java and a scalar in Python and TypeScript, the two shapes the moved rule describes, and the
  moved text's claim that `topic='flags'` cannot answer the representation question still holds.
  The moved block's absence claim (no MCP route reports a binding's class layout) is carried
  verbatim, not newly made: owner-checked: `get_sdk_reference(topic='parameters',
  filter='get_entity_by_record_id', language='java')` — the route that carries per-binding
  argument types — reports the parameter as `Set<SzFlag>` and does not say which `SzFlag`
  members are `Set` fields, so which constants are composites-as-sets stays observation-only, as
  INV-268 records (`javap` on `sz-sdk.jar`, 2026-08-26).
- **Summary:** The INV-268 rule (read the flags parameter's type for the chosen binding before
  composing a flag set, and merge a collection-typed composite rather than listing it) is now
  stated once, in `ground-rules.md` → "Flag representation (INV-268)", which every module reads
  first. Before this, only Module 7 step 2 stated it, so in Data processing step 21 the guide
  listed `SzFlag.SZ_ENTITY_INCLUDE_ALL_RELATIONS` among enum constants and `javac` failed.
  - **The move.** The whole block (the rule, the `topic='parameters'` call, the two binding
    shapes, its `MCP-NEGATIVE` comment, the "`topic='flags'` cannot answer this" warning, the
    Java worked example, the plural-class ⛔ and the "sits directly on the path" ⚠️) moved
    verbatim into a new bullet immediately before "Response structures (INV-115)", indented as a
    list item. It names binding shapes, with Java as the worked illustration only (INV-002). It
    held no relative links, so none needed fixing. A three-line head says the bullet is the
    canonical statement and cites INV-300.
  - **The pointers.** Module 7 step 2 carries a pointer in the block's place. Module 6 step 21
    (`review_entities`), Module 6 "Match-key audit" (beside the composite-availability warning)
    and Module 3b "API Endpoints" (after the export flag-set discussion) each gained one. Each
    names `../bootcamp-onboarding/ground-rules.md` → "Flag representation (INV-268)" and cites
    INV-268 and INV-300, and none holds a copy of the rule.
  - **Kept in Module 7.** The `RECORD_DATA` flag→field paragraph ("And the flag→field mapping
    that makes the consequence exact") is a separate search/network rule and stays in step 2.
  - **Tests.** `tests/test_module07_step2_rules_beside_action.py` expects the pointer in place of
    the INV-268 entry in `FLAG_GUIDANCE`, also expects the `RECORD_DATA` paragraph, reads the
    sub-section whitespace-collapsed, and asserts step 2 holds no copy of the rule. Its order
    checks pass unchanged. `tests/test_flag_representation_is_stated_once.py` asserts the
    opening line appears once in `source/` (wrap-aware), in `ground-rules.md`; the bullet sits
    immediately before "Response structures (INV-115)" and holds every part of the moved block;
    the `MCP-NEGATIVE` comment exists once, in the owner; the four sites carry the pointer and no
    copy; and every pointer sentence cites INV-300. Negative controls plant a second copy (plain
    and wrapped), plant a copy inside a site, and remove each of the four pointers in turn.
  - **Coverage limit.** The guard cannot see a copy reworded so its opening line differs, a new
    flag-composing site with no pointer, or whether a pointer sits before the flag set it governs.
  - **Not touched.** The worked steer (INV-352, #99) and the second compile failure from the
    same feedback entry.
- **Establishes no new invariant** (INV-309), and proposes a change to one in force. The register
  is not edited here (INV-365). The block below records where INV-268 is now stated and that each
  flag-composing module points there (INV-300). The maintainer should run `/review-invariants`.

- **PROPOSED AMENDMENT to INV-268 — applied 2026-12-02 by the maintainer.**
    - ⛔ **(INV-268) Confirm a composite's *representation* for the chosen binding before composing a flag set — a composite is not always the same kind of thing as the flags it contains.** — in `source/skills/bootcamp-onboarding/ground-rules.md`
    - ⛔ **(INV-268) Do not reach for the plural class to escape this.** — in `source/skills/bootcamp-onboarding/ground-rules.md`

  INV-268 says what the guide must do but not where the rule is stated. It was stated only in
  Module 7 step 2, which loads after Data processing, so the guide composed a Java flag set in
  Data processing step 21 without having read it (#95). The rule now lives in the ground rules
  and four sites point there. Without a dated note, a later edit can move the rule back into one
  module, or copy it into another, and contradict no registered rule; only the test would hold
  the single statement. On applying it, `tests/test_invariant_enforcer_citations.py`'s pinned
  pair count gains one, because the note names an enforcer that cites INV-268 back.

  Drafted wording follows, under the registered id. A new rule's id would be
  written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.

  **INV-268** — (⚠️ **Dated note, 2026-12-01 (#95): stated once, in the ground rules.** The rule is stated once, in `source/skills/bootcamp-onboarding/ground-rules.md` → "Flag representation (INV-268)", which every module reads before its own steps, so the guide has read it before the first flag set it composes in any module. Every site that composes a flag set points there and carries no second copy (INV-300): Module 3b's "API Endpoints" in `visualization-api-reference.md`, Module 6 step 21 and "Match-key audit" in `phaseD-validation.md`, and Module 7 step 2 in `phase1-query-visualize.md`. The flag→field mapping for search and network calls is a separate rule and stays in Module 7 step 2. Enforced by `tests/test_flag_representation_is_stated_once.py`, which asserts the rule's opening line appears exactly once in `source/`, in `ground-rules.md`, and that the four sites carry the pointer and no copy of that line. It **cannot** see a copy reworded so its opening line differs, or a new flag-composing site that carries no pointer.)
- **Commit:** committed (hash not recorded)

## invariant-review-2026-12-02

**Not a spec.** Review session record.

- **Applied:** the PROPOSED AMENDMENTs to INV-115 (#98: an oversized `response_schemas` reply is searched where the host kept it), INV-352 (#99, implementation: the `asked` field replaces the `Worked steer shown:` resume line; the #856, #857 and #910 notes restated by cause), INV-065 (#99: the example recap's `Worked steer shown:` element withdrawn) and INV-268 (#95: the rule stated once, in the ground rules), each as drafted.
- **Registered:** INV-458 (#97: a held-apart pair's outcome comes from the stored relationship, never from the why result) and INV-459 (#96: a derived program is checked for leftover names before its first build), each as drafted.
- `EXPECTED_PAIRS` re-derived by running the extractor: 395 -> 399, each new pair present by name.
- **Held:** none new; the four held blocks were not revisited (no revisit condition met).
- **Remaining:** pending 0.
- Establishes no invariant of its own.
- **Commit:** uncommitted

## query-visualize-and-discover-takes-the-serial-comma

- **Implemented:** 2026-12-02 (**Not a spec** — a dated record of one issue-driven run, GitHub issue #109, spec revision 1; source: feedback 2026-12-02, General, `Source: bootcamper-reported`)
- **Commit:** uncommitted
- **Files changed:** the module table in `source/skills/bootcamp-preparation/SKILL.md` and every `source/` site naming the module (ground rules, module completion, onboarding, the module skills of Discover the Business Problem, SDK setup, Truth Set visualization, Data collection, Data Quality, Mapping, and Transformation, Data processing and Query, Visualize, and Discover, graduation, `source/hooks/fallbacks/failed-run-net.md`, `source/hooks/README.md`, `module_start_apparatus.py`'s `DISPLAY_NAMES`, `generate_recap_pdf.py`, and the example recap `.md` with its regenerated `.pdf`); `public/README.md`; `docs/model-selection.md`; `.claude/skills/dry-run/phase3-conversational.md`; `tests/test_canonical_module_names.py`; `tests/test_recap_module_title_alias.py` (new); 34 other tests and two fixtures that quote the name; `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged; existing `specs/IMPLEMENTED.md` entries and `feedback/PROCESSED.jsonl` keep the old spelling as dated history.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.47.2 (Senzing "current"), 2026-12-02, `get_capabilities`. Re-confirmed, not assumed: the change renames one of the bootcamp's own module display names, adds a title alias to the recap renderer and a punctuation check on the module table. It names no SDK method, attribute, flag, error code or server tool. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a).
- **Summary:** the module table spelled "Data Quality, Mapping, and Transformation" with the serial comma and "Query, Visualize and Discover" without it, and `BANNED_VARIANTS` enforced both. The module is now "Query, Visualize, and Discover" everywhere a Bootcamper or the guide reads it.
  - **The rename.** Every occurrence in the files above, including those wrapped across lines. The state token `query_visualize_discover` and the skill directory are unchanged, so a bootcamp in progress resumes normally. The two passages explaining the semicolon separator now say a comma-separated Core list reads as fifteen modules (Bootcamp preparation's Step 7 note) and that each of the two names contains two commas (graduation's content check). `--expect-modules`' help text uses the new name.
  - **The recap alias.** `generate_recap_pdf.py` gains `MODULE_TITLE_ALIASES`, one map from "Query, Visualize and Discover" to the new name, and `_module_title_key`, which folds case and runs of whitespace and then applies it. The three comparisons of a recap heading with a module name go through it: the `--expect-modules` presence check, duplicate-section detection and the "You directed" check's lookup by `DISPLAY_NAMES` name. Only the exact retired name maps. An old heading is never rewritten and renders as written; one section under each heading is reported as a duplicate. Permanent, like the Journal alias.
  - **Tests.** `tests/test_canonical_module_names.py` bans the old spelling, no longer bans the new one, and gains `TestEveryListedNameUsesTheSerialComma`: every table name with a comma must have a comma before its last "and" or "or", with a non-vacuity check, negative controls (the old name, the comma-less Data Quality name, an "or" list) and must-not-flag cases. `tests/test_recap_module_title_alias.py` (12 tests) runs `--check` as a subprocess: the old heading passes `--expect-modules` with the new name, in any case or spacing; a different spelling is still missing; a paraphrased or missing "You directed" line under the old heading is reported and the pinned form passes; one section under each heading, in either order, is a duplicate; and the alias maps a retired name to a name in both the table and `DISPLAY_NAMES`. Disabling the alias fails 7 of the 12. Restoring the old table row fails the serial-comma check and four others in `test_canonical_module_names.py`. The other test edits change the quoted name only, and `tests/test_preparation_recap_template.py` now expects "fifteen"; no assertion was removed.
  - **One citation added.** The rename reflowed `visualization-api-reference.md`'s "**caller MUST pass it**" line, so `tests/test_new_hard_rules_are_cited_or_deferred.py` read it as a new uncited hard rule. It is INV-172's dataset-wording rule (one code path serves the Truth Set and the Bootcamper's own data), so the line now cites INV-172.
  - ⚠️ **What the guards cannot establish:** that a live guide writes new recap sections under the new name. Only a walk observes that.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed. Not run on a real assistant.
- **Invariant answer:** the rename changes the text of twelve registered invariants and adds one rule with no id, so this entry queues twelve amendments and one deferral for `/review-invariants` (INV-365). INV-079 is not amended: it pins names to the table and states no spelling.

- **DEFERRED INVARIANT (resolved INV-460 and INV-461, split and registered by the maintainer 2026-12-04).** Module names in the table use the serial comma, and a renamed module's old name stays a recap alias. The rules already shipping, quoted:
    - ⛔ **every name in the table with three or more items must use the serial comma, so the two rules cannot part again** — in `tests/test_canonical_module_names.py` — **cite INV-NNN**
    - ⛔ **A recap section headed with a module's retired name still counts as that module (#109).** — in `tests/test_recap_module_title_alias.py` — **cite INV-NNN**

  **Every site a citation must reach:** the module-docstring paragraph and `TestEveryListedNameUsesTheSerialComma` in `tests/test_canonical_module_names.py`; `MODULE_TITLE_ALIASES` and its comment in `source/scripts/generate_recap_pdf.py`; the module docstring of `tests/test_recap_module_title_alias.py`. **Checked, not a site:** the module table itself, which INV-079 already governs.

  ⚠️ **Why a new id and not an amendment to INV-079.** INV-079 makes the module name the Bootcamper-facing identifier and bans numbers; the one-spelling-per-module table and `BANNED_VARIANTS` were never registered, and neither was a punctuation rule. The maintainer may prefer a dated note under INV-079 instead; the wording below is written to stand alone either way.

  The drafted wording, split in two by the maintainer's amend verdict on 2026-12-04 (two subjects, two invariants):

  **INV-NNN** — Every module display name in Bootcamp preparation's module table that lists three or more items MUST use the serial comma before its last "and" or "or" ("Data Quality, Mapping, and Transformation"; "Query, Visualize, and Discover"), and a spelling that drops it is a banned variant. Enforced by `tests/test_canonical_module_names.py`. (Source: GitHub issue #109.)

  **INV-NNN** — When a module is renamed, its state token and skill directory MUST stay as they are, and its old name MUST be added to `generate_recap_pdf.py`'s `MODULE_TITLE_ALIASES`, permanently, so a recap section already headed with the old name is never rewritten and still counts as the module wherever a recap heading is compared with a module name: `--expect-modules`, duplicate-section detection and the "You directed" check. Only the exact old name maps, in any case or spacing; the alias is not a rule that ignores punctuation. Enforced by `tests/test_recap_module_title_alias.py`. (Source: GitHub issue #109.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-065 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-065 spells the module "Query, Visualize and Discover": its 2026-10-12 note (#518) names the `**Headline entity:**` block in "Query, Visualize and Discover"'s Information Shared. #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-065 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-065** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The example recap's section for the module is headed with the new name. The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-065, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-172 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-172 spells the module "Query, Visualize and Discover": it contrasts the Truth Set's own module with the Bootcamper's own data "in Query, Visualize and Discover". #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-172 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-172** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-172, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-227 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-227 spells the module "Query, Visualize and Discover": its #905 observation says the progress file "still named Query, Visualize and Discover after graduation". #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-227 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-227** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-227, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-239 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-239 spells the module "Query, Visualize and Discover": three clauses name the module: its Acceptable possible-match threshold, its step 3b banding, and the fallback it reports on a recorded or older `synthesized` scenario. #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-239 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-239** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-239, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-352 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-352 spells the module "Query, Visualize and Discover": its list of Act 2 hands-on modules ends "Query, Visualize and Discover". #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-352 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-352** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-352, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-354 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-354 spells the module "Query, Visualize and Discover": its list of hands-on modules, its `skipped` note and its `check_directing_steps` note each name the module. #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-354 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-354** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-354, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-357 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-357 spells the module "Query, Visualize and Discover": its notes name the module three times: module completion's Step 0c and the two `check_pairs_step` sentences of the #857 note. #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-357 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-357** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-357, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-370 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-370 spells the module "Query, Visualize and Discover": its list of the modules whose programs it governs ends "Query, Visualize and Discover". #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-370 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-370** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-370, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-387 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-387 spells the module "Query, Visualize and Discover": it requires the placeholder statement "in Query, Visualize and Discover" to name `snake_case`. #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-387 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-387** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-387, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-390 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-390 spells the module "Query, Visualize and Discover": it says the value travels into "Query, Visualize and Discover step 1's query requirements". #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-390 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-390** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-390, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-413 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-413 spells the module "Query, Visualize and Discover": its Step 0 note records an unset value `skipped` "in Data Quality, Mapping, and Transformation and Query, Visualize and Discover". #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-413 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-413** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-413, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-422 — applied 2026-12-04 by the maintainer.**
    - ⛔ **| 10 | Query, Visualize, and Discover | Required — Requires "Data processing" |** — in `source/skills/bootcamp-preparation/SKILL.md`

  INV-422 spells the module "Query, Visualize and Discover": it pins "Query, Visualize and Discover step 3c's Python route" to the emit mode. #109 renamed the module
  "Query, Visualize, and Discover", so every name in the module table now uses the serial comma.
  Left as it is, INV-422 names a module the plugin no longer has, and the next audit reads the
  shipped name as a breach of it or the old name as a variant INV-079 lets the guide use.

  **INV-422** — (⚠️ **Dated note, 2026-12-02 (#109): the module this invariant names "Query, Visualize and Discover" is now named "Query, Visualize, and Discover"; the rule is unchanged.** Read every mention of the module above under the new name, which Bootcamp preparation's module table spells with the serial comma, as it spells "Data Quality, Mapping, and Transformation" (INV-079). The state token `query_visualize_discover` and the skill directory `module-07-query-visualize-discover` are unchanged, and a recap section already headed with the old name still counts as the module.)
  *(No id is written as NNN deliberately here: this amends INV-422, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## mapping-fetch-refused-by-the-host-has-one-recovery

- **Implemented:** 2026-12-02 (**Not a spec** — a dated record of one issue-driven run, GitHub issue #111, spec revision 1; source: feedback 2026-12-02, Data Quality, Mapping, and Transformation, `Source: self-observed (assistant retrospective)`)
- **Commit:** committed (hash not recorded)
- **Files changed:** `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md` (step 8), `tests/test_mapping_fetch_refusal_recovery.py` (new), `tests/test_download_resource_is_a_listing.py` (its pinned count of `download_resource(` call sites re-derived by running the extractor: 5 -> 6, the new site being step 8's `inline` call, which cites the ground rules' listing statement as that test requires), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** still reproduces, server `sz-mcp-coworker` 1.47.2 (Senzing "current"), 2026-12-02, `get_capabilities`, `mapping_workflow(action='start', file_paths=['customers.csv'], workspace_dir='data/mapping')`, and `download_resource`'s declared parameters as the tool manifest serves them. Each resource still comes with `fetch` = `curl -fsSL --create-dirs -o data/mapping/<file> https://mcp.senzing.com/resources/<file>`, a `dest` and a `hash`. Its `on_failure` still reads "Only if it cannot reach mcp.senzing.com … call download_resource with filenames=[…], inline=true, workspace_dir=\"data/mapping\" … and you then write that content to `dest` yourself". The declared `inline` parameter still says "NEVER the first call: run the resource's `fetch` command first, and set inline=true only if that command could not reach the server". Step 1's instructions still say "`fetch` is a POSIX-shell command; on Windows PowerShell write `curl.exe` instead of `curl`". The `hash` is the file's SHA-256: `sz_verbatim_check.py` fetched from its `url` into the scratchpad gave `8fba0256…d421` under `sha256sum`, equal to the served `hash`; the response does not name the algorithm. Nothing contradicts the issue, so it was built as written. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a). One prose change in step 8 and one guard.
- **Summary:** on one assistant the host's command guard refused the guide's `curl` download of the mapping workflow's scripts twice, a typed approval did not lift it, and the guide improvised a recovery that cost three extra turns before any mapping began. Step 8 assumed the downloads succeed.
  - **Download the workflow's resources.** Step 8 now says where the `fetch` commands come from and to use them as the response gives them. Every assistant but one runs them and, on a refusal, follows the new branch. In a `host:only kiro` block (with its `host:except kiro` counterpart) the guide runs none: one pinned 👉 step hands the bootcamper every `fetch` command for their own terminal, with `curl.exe` for `curl` on Windows PowerShell, and `inline` is offered only for a file whose command could not reach the server, after their run. The block names no assistant.
  - **When the host refuses a `fetch` command.** Stated once, under its own ⛔ heading. A host refusal (a command guard, a denied permission) is not a network failure and not the write-gate. It counts as a failed fetch, so the server's "NEVER the first call" rule is met and `inline` is open; the rule is quoted and dated. The refused command is not retried, no typed approval is asked for, and only the missing files are recovered. Off that assistant, one pinned 👉 question (INV-051, INV-056) offers the `inline` route or the exact commands, with a "Handling each answer (INV-284)" entry for each. The `inline` route is `download_resource(filenames=[…], inline=true, workspace_dir='data/mapping')`, each file written to its `dest`, and it cites the ground rules' chunked-reply procedure (INV-234, INV-300) without restating it.
  - **The hash check.** Every file a recovery route brought in must match its `hash`, the file's SHA-256, before anything runs or reads it: `sha256sum` on Linux, `shasum -a 256` on macOS, `Get-FileHash -Algorithm SHA256` in Windows PowerShell, compared without regard to case. A file the guide fetched itself is not checked (out of scope).
  - **Edge cases.** Hash mismatch: delete, do not run, try the other route once for that file, then stop and say which file failed and what was tried. The write-gate's case (a `dest` in a temp directory or outside the project) restarts with the project-local `workspace_dir` per rule 1 and does not open the branch. Both routes declined: offer step 11's skip-source route (item 8, INV-363). An unreachable network keeps the resource's own `on_failure` route.
  - **Tests.** `tests/test_mapping_fetch_refusal_recovery.py`, 13 tests, stdlib only. `shared_problems` reads step 8 in `source/` for every shared clause above (one heading in the file, no restated chunk procedure). `package_problems` renders the file for every assistant with the build's own `render_text` and checks the right form reaches each: the two-option question with both handlers off Kiro, the hand-over step with no question on Kiro, one heading and the `curl.exe` note everywhere. Negative controls on mutated text: a second heading, a wrong macOS command, a restated `next_offset`, the skip-source route dropped, a retry allowed, the host block retargeted, an "or" question, a handler dropped, `inline` allowed before the run, and the PowerShell note dropped.
  - **Wording the existing guards required.** The write-gate is named in its conditional form ("where it runs", "If the plugin write-gate blocked"), as `tests/test_hook_statements_hold_on_every_assistant.py` requires; the prose names no `data/mapping/` path, which `tests/test_handed_over_paths_can_travel.py` would read as a hand-over; and the skip-source line links the `mapping_status` definition, as `tests/test_skipped_mapping_status.py` requires.
  - ⚠️ **What the guard cannot establish:** that a live host refuses the command, that a live guide follows the branch, or that typed approval never lifts the guard (an observation from one session, not checked against that assistant's documentation). `dry-run` phase 3 observes the first two.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and of `citations.py verify` (run after this entry was written) are in the run's report. `lint-workflows` was not run locally: it is a remote reusable workflow and no workflow file changed. Not run on a real assistant.
- **DEFERRED INVARIANT (resolved INV-462, registered by the maintainer 2026-12-04).** A host that refuses the mapping workflow's `fetch` commands gets one stated recovery, and every recovered file is checked against its `hash` before it runs. The rule already shipping, quoted:
    - ⛔ **When the host refuses a `fetch` command** — in `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md` — **cite INV-NNN**
    - ⛔ **Do not run the refused command again** — in `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md` — **cite INV-NNN**
    - ⛔ **Check every recovered file before it runs.** — in `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md` — **cite INV-NNN**
    - ⛔ **Do not run the `fetch` commands yourself.** — in `source/skills/module-05-data-quality-mapping/phase2-data-mapping.md` — **cite INV-NNN**

  **Every site a citation must reach:** step 8's heading, which ships as #### ⛔ When the host refuses a `fetch` command, and its hash-check paragraph, and the `host:only kiro` block above it, all in `phase2-data-mapping.md`. **Checked, not a site:** `ground-rules.md` → "Three tools answer with a listing instead of content, and exactly one of them accepts `inline`" states the chunked reply (INV-234) and is cited, not changed; Module 5 Phase 1 Step 3's entity-specification fetch is a separate route and is unchanged.

  ⚠️ **Why a new id and not an amendment to INV-234.** INV-234 says what an `inline` reply is and how to put it back together. It says nothing about when a host refusal opens the route, what is asked, or that a recovered file is hash-checked before it runs. The maintainer may prefer a dated note under INV-234; the wording below stands alone either way.

  The drafted wording:

  **INV-NNN** — When the host refuses to run a `fetch` command that `mapping_workflow(action='start')` returned (a command guard or a denied permission, as opposed to a network failure or the plugin's write-gate), the guide MUST treat it as a failed fetch: it MUST NOT run the refused command again or ask the Bootcamper to type an approval, and it MUST recover only the missing files, through one pinned 👉 question offering `download_resource(filenames=[…], inline=true, workspace_dir='data/mapping')` or the exact `fetch` commands for the Bootcamper's own terminal (`curl.exe` on Windows PowerShell). On an assistant whose guard is known to refuse them, the guide MUST NOT run the commands at all: one pinned 👉 step hands them to the Bootcamper, and `inline` is offered only for a file their run could not fetch from the server. Every file a recovery route brings in MUST match its resource's `hash` (SHA-256) before it is run or read, by a command for each platform; a mismatched file is deleted, the other route is tried once for it, and a second mismatch stops with the file named and what was tried. A Bootcamper who declines both routes is offered step 11's skip-source route (INV-363). The rule is stated once, in Module 5 Phase 2 step 8, which cites the chunked-reply procedure (INV-234) rather than restating it (INV-300). Enforced by `tests/test_mapping_fetch_refusal_recovery.py`. (Source: GitHub issue #111.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## sdk-setup-finds-its-container-runtime-with-one-probe

- **Implemented:** 2026-12-02 (**Not a spec** — a dated record of one issue-driven run, GitHub issue #110, spec revision 3; source: feedback 2026-12-02, SDK setup, "Improvement: Offer containerization alternatives to Docker for PostgreSQL", `Source: bootcamper-reported`)
- **Commit:** uncommitted
- **Files changed:** `source/skills/module-02-sdk-setup/SKILL.md` (the new `container-runtime-probe` statement in Step 3; Step 2's Windows route rule, rule 1's macOS sentence and a new "The SDK container's runtime" paragraph; the `docker` path's record bullet; the naming rule's item 3; Step 7's database question, PostgreSQL branch, pinned question, Option 1 and answer 1's handling), `tests/test_container_runtime_probe_is_shared.py` (new), `tests/test_windows_python_route_is_chosen.py`, `tests/test_recorded_container_commands_use_the_recorded_runtime.py`, `tests/test_container_names_are_project_derived.py`, `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md`, `source/scripts/docker_lifecycle.py` (its `KNOWN_RUNTIMES` and commands), the hooks and the progress-file format are unchanged.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.47.2 (Senzing "current"), 2026-12-02, `get_capabilities`. Re-confirmed, not assumed: the change is how SDK setup detects and starts a container runtime (`docker version`, `podman version`, `container system status` and the four backend start commands) and how it runs the official `postgres` image (`PGDATA`, `pg_isready -U`). None is a Senzing fact. The Senzing values Option 1 already carried (`POSTGRES_USER=senzing`, `POSTGRES_DB=G2`, the schema DDL taken from MCP at runtime) are unchanged, and the readiness poll's `-U senzing` reuses that existing role. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a). One anchored statement, following the pattern of the file's `container-naming` and `visualization-port` statements, and links from each site that needs a runtime.
- **Summary:** on macOS with a Docker CLI and no daemon, and Colima installed but stopped, Step 7 dropped the PostgreSQL container option, because it probed `docker version` only. The Windows route rule claimed "the same probe Step 7 makes" while naming another, and rule 1 sent macOS Python to a container with no runtime named.
  - **The probe** (`#container-runtime-probe`, Step 3, before the naming rule). For `docker`, `podman` and Apple `container` (macOS only) it states answering, installed but stopped, and absent, with the probe for each as the issue gives it. ⛔ A closed list of backends the guide may start, only once the Bootcamper agrees: `colima start`, `podman machine start`, `container system start --enable-kernel-install` (the flag taken from `--help` and not run, as the spec records; the kernel download is disclosed before the Bootcamper agrees) and `docker desktop start --timeout 120`. Any other stopped backend is named for the Bootcamper to start, and the guide never runs `sudo` or installs a runtime. A start is followed by a second probe; a failed or timed-out start, or a runtime that still does not answer, counts as not startable. The choice among several: the SDK container's recorded runtime (INV-195), else `docker` → `podman` → `container`, stated in one line and never asked (INV-006).
  - **Step 7.** The PostgreSQL branch links the probe and no longer restates `docker version`. Option 1 reads "**In a container (<runtime>)**", or names "`<backend>`, which I'll start first" (and Apple `container`'s first-start kernel download) for a startable stopped runtime, inside the same pinned question, still a neutral lead plus a numbered list (INV-051/INV-056). With no runtime, or only one the probe cannot start, Option 1 is left out with a one-line reason. Answer 1 starts the backend first; a failed or timed-out start asks the question again without Option 1. The `database_switch` detour's `7-postgresql` entry starts at the same question, so it gets the same behavior.
  - **Option 1's commands** use `<pg-runtime>` throughout (`container-name bootcamp-postgres --runtime <pg-runtime>`, `<pg-runtime> run -d --name <pg-container> …`), set `-e PGDATA=/var/lib/postgresql/data/pgdata` on every runtime with the reason (a bind mount at the data directory itself fails under Apple `container`), and poll `pg_isready -U senzing`. The mount is unchanged, so the data stays in the project (INV-200); existing containers are restarted, never recreated, and keep their layout. The naming rule's item 3 quotes Apple `container`'s name-in-use error.
  - **Windows and the SDK container.** The Windows route rule links the probe; a stopped runtime counts as present and is named as stopped. A new Step 2 paragraph, "The SDK container's runtime", sends every `platform='docker'` resolution (rule 1's container route on macOS and Windows, rules 2 and 4, route answer 1) to the probe before Step 3. The probe's item 4 makes the start offer for the SDK container as one pinned yes-or-no 👉 question, asked before Step 3 so the EULA-gated install still runs without stopping.
  - **Assumptions taken where the spec was silent** (recorded on the issue): the SDK container's start offer is its own yes-or-no question before Step 3, since that path has no existing question to carry it; when no runtime answers, the first stopped runtime with a startable backend, in the same order, is chosen; on Windows with both environments present, the stopped runtime is named in the line before the pinned route question, whose options stay unchanged. Step 7's database question and the closing "especially via Docker" now say "container" too.
  - **Tests.** `tests/test_container_runtime_probe_is_shared.py`, 19 tests, stdlib only, reading `source/` (so it holds for every assistant): the probe's every clause and start command; the link from Step 7, the Windows rule, rule 1's macOS sentence, the SDK container paragraph and Option 1; no probe or start command anywhere in the file outside the probe; the pinned question's numbered list with a runtime-neutral Option 1; Option 1's commands, `PGDATA` and `-U senzing`; the naming rule's quoted error. Each check has a negative control on mutated text. **Tests changed because they pinned the superseded wording, and only those:** `test_windows_python_route_is_chosen.py` (what makes a container present; the macOS message); `test_recorded_container_commands_use_the_recorded_runtime.py` (Option 1's heading, the poll, and the creation, which it pinned as `docker run`/`--runtime docker` and now pins as `<pg-runtime>`, with a control that puts either Docker literal back); `test_container_names_are_project_derived.py` (Option 1's heading, the creation and the poll).
  - ⚠️ **What the guards cannot establish:** that a live guide probes, reads a runtime's state correctly, or starts a backend only after a yes; that the commands behave as stated on a real host (no container runtime runs in the suite). The Apple `container` probe, `PGDATA` under a bind mount, `container exec -i … psql < file` and the name-in-use message were verified by the maintainer on `container` 1.7.1 (macOS 27.2.1 arm64); `--enable-kernel-install` and `docker desktop start --timeout 120` are from their `--help` and have not been run. Not run on a real assistant.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of `citations.py verify` (run after this entry was written) are in the run's report. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **Invariant answer:** this work ships one new rule, the shared container-runtime probe, and queues it as a `DEFERRED INVARIANT` below. It also makes INV-195's 2026-10-15 note false where it says Option 1 still creates PostgreSQL with `docker run`, so it queues a `PROPOSED AMENDMENT` to INV-195. **Checked, not amended:** INV-349 (its naming, conflict walk and never-touch rule are unchanged; item 3 now quotes Apple `container`'s name-in-use error, and its "cannot establish" clause stays true, since no test runs `container`), INV-101 (its Docker-only scope is already superseded by INV-195, and its recording and warn-and-continue guarantees are unchanged), and INV-051/INV-056/INV-006 (the question keeps its neutral lead, numbered list and single ask).

- **DEFERRED INVARIANT (resolved INV-463, registered by the maintainer 2026-12-04).** SDK setup finds the container runtime it uses with one shared probe, and starts only a backend on a closed list, only after the Bootcamper agrees. The rule already shipping, quoted:
    - ⛔ **Only a backend on this closed list is ever started by the guide, and only once the Bootcamper has agreed.** — in `source/skills/module-02-sdk-setup/SKILL.md` — **cite INV-NNN**
    - ⛔ **The guide never runs `sudo` and never installs a container runtime.** — in `source/skills/module-02-sdk-setup/SKILL.md` — **cite INV-NNN**

  **Every site a citation must reach:** the probe statement (`#container-runtime-probe`) in Step 3 and its item 1, which carries both rules above; Step 2's Windows route rule ("Otherwise, check what is present"), rule 1's macOS sentence and "The SDK container's runtime" paragraph; the `docker` path's record bullet; Step 7's PostgreSQL branch, its pinned question's lead-in and answer 1's handling; Option 1's step 1 (`<pg-runtime>`). **Checked, not a site:** `source/scripts/docker_lifecycle.py` (`KNOWN_RUNTIMES` is the runtime set the probe walks, unchanged, and it runs no probe), the hooks (they dispatch on the recorded runtime, INV-195, and start nothing).

  ⚠️ **Why a new id rather than a note on INV-195 or INV-349.** INV-195 says every lifecycle action dispatches on the runtime a container records; INV-349 says how a container is named and that an unrecorded one is never touched. Neither says how the runtime is found before anything is recorded, which runtimes count, which stopped backends the guide may start, or in what order several are chosen; #110's defect happened with both satisfied. The maintainer may prefer a dated note under INV-195; the wording below stands alone either way.

  The drafted wording:

  **INV-NNN** — Wherever SDK setup needs a container runtime (Step 7's PostgreSQL Option 1, the Windows route rule, rule 1's macOS container route and the SDK container on the `docker` path), it MUST find it with the one probe statement anchored `container-runtime-probe` in `module-02-sdk-setup/SKILL.md`, and every such site MUST link it and restate none of its commands (INV-300). The probe MUST tell three states apart for each runtime `docker_lifecycle.py` records: answering (`docker version` or `podman version` succeeds; Apple `container`'s `container system status` exits 0), installed but stopped (the CLI is on PATH and that check fails), and absent. ⛔ The guide MUST start a stopped backend only from a closed list — Colima (`colima start`), Podman's machine (`podman machine start`), Apple `container`'s service (`container system start --enable-kernel-install`, whose kernel download is disclosed first) and Docker Desktop (`docker desktop start --timeout 120`) — and only once the Bootcamper has agreed: for PostgreSQL by picking an Option 1 that names the backend ("which I'll start first"), for the SDK container by a yes to one yes-or-no question before Step 3. Any other stopped backend MUST be named for the Bootcamper to start, and the guide MUST NOT run `sudo` or install a container runtime. After a start the runtime MUST be probed again; a start that fails, times out, or leaves the runtime not answering MUST be reported in one line, and Step 7 MUST then ask its question again without Option 1. A bootcamper with an answering or startable runtime MUST NOT be left without the container option silently. When several runtimes are usable, the SDK container's recorded runtime MUST win (INV-195), else the first answering in the order `docker` → `podman` → `container`; the choice MUST be stated in one line and never asked (INV-006). The runtime used MUST be the one recorded. Enforced by `tests/test_container_runtime_probe_is_shared.py`, which reads the shipped text and **cannot** establish that a live guide probes, reads a state correctly or waits for agreement, nor what a real runtime does. (Source: GitHub issue #110.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-195 — applied 2026-12-04 by the maintainer.**
    - ⛔ **Option 1's creation uses the runtime the probe chose** — in `tests/test_recorded_container_commands_use_the_recorded_runtime.py`

  INV-195's 2026-10-15 note (#613) says "Creating a container is not covered, since nothing is
  recorded before it exists: Module 2 Option 1 still creates PostgreSQL with `docker run`." After
  #110 Option 1 creates PostgreSQL with `<pg-runtime> run` and names it with
  `--runtime <pg-runtime>`, so the note now describes a command the plugin no longer ships, and
  its enforcer pins the opposite. Left as it is, the next audit reads `<pg-runtime> run` as a
  departure from the note.

  **INV-195** — (⚠️ **Dated note, 2026-12-02 (#110): a container's creation now uses the runtime SDK setup's container-runtime probe chose; the #613 note's "still creates PostgreSQL with `docker run`" is withdrawn, and the rules above still bind.** Nothing is recorded before a container exists, so its creation is still not a command on a recorded container; but Module 2 Option 1 MUST create PostgreSQL with `<pg-runtime> run` and name it with `container-name bootcamp-postgres --runtime <pg-runtime>`, where `<pg-runtime>` is the runtime the shared probe (`#container-runtime-probe`) chose, and record that same value as the entry's `runtime`. No literal `docker run` or `--runtime docker` remains in Option 1. Enforced by `tests/test_recorded_container_commands_use_the_recorded_runtime.py` and `tests/test_container_runtime_probe_is_shared.py`, which read the skills as text and **cannot** establish that the commands work under podman or Apple `container`.)
  *(No id is written as NNN deliberately here: this amends INV-195, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## banners-are-emitted-in-a-text-fence

- **Implemented:** 2026-12-03 (**Not a spec** — a dated record of one issue-driven run, GitHub issue #107, spec revision 1; source: feedback 2026-12-02, General / onboarding preface, `Source: bootcamper-reported`)
- **Commit:** uncommitted
- **Files changed:** `source/skills/bootcamp-onboarding/ground-rules.md` (the rule, as the first bullet of "Module start banners and transitions"); the banner sites, each gaining a pointer: `bootcamp-onboarding/onboarding-flow.md`, `bootcamp-preparation/SKILL.md`, `module-00-entity-resolution-concepts/concepts.md`, `module-03b-truthset-visualization/phase1-visualization.md`, `module-03-system-verification/phase2-report-close.md`, `graduation/SKILL.md` (two banners), `bootcamp-onboarding/feedback.md` (two), `bootcamp-onboarding/notes.md` (two); `source/skills/bootcamp-onboarding/module-completion.md` (blank lines around the completion line, and why); the reminders in `source/scripts/module_start_apparatus.py` (both forms), `source/scripts/feedback-capture.py` (feedback and note) and `source/hooks/fallbacks/module-start-reminder.md`; `tests/test_banners_are_fenced.py` (new); `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.47.2 (Senzing "current"), 2026-12-03, `get_capabilities`. Re-confirmed, not assumed: the change is about how the bootcamp's own banners and completion line are laid out in a chat reply. It names no SDK method, attribute, flag, error code or server tool. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a). One rule stated once, pointers at each site (INV-300), reminder wording, and one guard.
- **Summary:** in Kiro the WELCOME banner reached the Bootcamper as one line instead of three. Every banner in `source/` already sat in a ```` ```text ```` fence, but only as an example; nothing said the fence is part of the output, and a guide that printed the banner as plain Markdown had its three lines joined by the renderer. The bold module-completion line, unfenced on purpose, collapsed the same way.
  - **The rule.** `ground-rules.md` → "Module start banners and transitions" now opens with it: every pinned banner is emitted inside a `text` code fence, exactly as pinned, because the fence is what keeps its lines apart. It names every banner and its file, says a placeholder is filled in, says what follows a banner (the WELCOME version line, the line after END OF SENZING BOOTCAMP, the saved confirmations) stays outside the fence, and says no verbosity preset suppresses a banner or removes its fence. It names the completion line as the one exception and why.
  - **Eleven banners at twelve sites, not ten.** The issue says "ten pinned banners" but its list names eleven (WELCOME TO THE SENZING BOOTCAMP!, BOOTCAMP PREPARATION, ENTITY RESOLUTION CONCEPTS, MODULE:, SYSTEM VERIFICATION COMPLETE, BOOTCAMP GRADUATION, END OF SENZING BOOTCAMP, BOOTCAMP FEEDBACK, FEEDBACK SAVED — BACK TO THE BOOTCAMP, BOOTCAMP NOTE, NOTE SAVED — BACK TO THE BOOTCAMP), and MODULE: appears at two sites. The rule names all eleven and states no count. It names END OF SENZING BOOTCAMP by its role, "the terminal banner that ends the bootcamp", because `tests/test_graduation_ending_surfaces.py` treats every file holding that title as a surface describing graduation's ending (INV-057) and holds it to that ending's order; the first CI run of this change named the title and failed seven of its cases on `ground-rules.md`. The guard was not changed; the new guard records the role name as a named exemption.
  - **Pointers.** Each banner site outside `ground-rules.md` says the banner goes "in its `text` fence as `ground-rules.md` → "Module start banners and transitions" requires", with no copy of the reason. The module-start banner in `ground-rules.md` sits in the rule's own section, below it.
  - **Reminders.** The MODULE: and BOOTCAMP GRADUATION clauses of the module-start reminder, both banner clauses of the feedback and note reminders, and the fallback text each say the banner goes inside a `text` code fence so its lines stay apart.
  - **The completion line.** `module-completion.md` Step 3 now has a blank line between each `─` rule and the bold line, still bold and still wrapped in the thin rule (INV-079), and says why: a fence would show the `**`, so the blank lines keep its three lines apart.
  - **Tests.** `tests/test_banners_are_fenced.py` (21 tests) reads `source/`: every line of `source/**/*.md` with a run of three `━` or a `╔`/`║`/`╚` lies in a ```` ```text ```` fence; the banners are derived by scan (a `text` fence opening and closing on a border, INV-246) and must equal the rule's set, file by file; the rule states each element and appears in no other file; every site carries the pointer within six lines of its fence, across a wrap; the five reminders name the fence (the Python ones read with `ast`, never imported, INV-108); and the completion line has its blank lines. Each check runs on mutated copies as negative controls (INV-265).
  - **Named exemptions, each with its reason, where the issue's wording is literal.** The issue's criterion fails "any line containing a run of three or more `━`" outside a fence. `module-completion.md` mentions the banner's glyph in prose as the inline code span `` `━━━` ``, which is a mention, not a banner; the guard removes inline code spans before it reads an unfenced line. Data Quality, Mapping, and Transformation's assessment block uses `━` as rules inside a `text` fence; it is checked as fenced but is not a banner, because it does not open on a border. The `─` rule is not matched, as the issue says.
  - ⚠️ **What the guards cannot establish:** that a live guide emits the fence, or that a given renderer keeps the completion line's three paragraphs apart. Only a walk (`dry-run` phase 3 or `auto-test`) observes that.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed. Not run on a real assistant.
- **Invariant answer:** the fenced-banner rule and the completion line's blank lines ship with no id, so this entry queues one deferral for `/review-invariants` (INV-365). INV-079 is not amended: it says the completion line is bold and "wrapped in a thin `─` rule", and the blank lines keep both true, so its text stays accurate. The banners' wording, glyphs and widths are unchanged (INV-022, INV-047, INV-073, INV-074, INV-079, INV-255).

- **DEFERRED INVARIANT (resolved INV-464, registered by the maintainer 2026-12-04).** Every pinned banner is emitted inside a `text` code fence, and the module-completion line keeps its lines apart with blank lines. The rules already shipping, quoted:
    - ⛔ **Every banner is emitted inside a `text` code fence, exactly as pinned: the fence is part of the output.** — in `source/skills/bootcamp-onboarding/ground-rules.md` — **cite INV-NNN**
    - ⛔ **so it stays unfenced and keeps its three lines apart with blank lines instead** — in `source/skills/bootcamp-onboarding/ground-rules.md` — **cite INV-NNN**

  **Every site a citation must reach:** the rule's bullet in `ground-rules.md` → "Module start banners and transitions" (it cites INV-300 today, for the single statement, not for the rule); the module docstring of `tests/test_banners_are_fenced.py`. **Checked, not a site:** the twelve pointer sites and five reminders, which point at the rule rather than state it; INV-079, which governs the completion line's words and highlighting and is not changed.

  ⚠️ **Why a new id and not an amendment.** INV-022, INV-047, INV-073, INV-074, INV-079 and INV-255 each pin one banner's or line's wording; none says how a banner is emitted, and the fence was only ever an example. The completion line's clause could instead be a dated note under INV-079; it is drafted here because its reason is the same as the banners' (a renderer joins consecutive lines), and the maintainer may split it out.

  The drafted wording:

  **INV-NNN** — Every pinned banner (WELCOME TO THE SENZING BOOTCAMP!, BOOTCAMP PREPARATION, ENTITY RESOLUTION CONCEPTS, MODULE: [NAME], the SYSTEM VERIFICATION COMPLETE box, BOOTCAMP GRADUATION, END OF SENZING BOOTCAMP, BOOTCAMP FEEDBACK, FEEDBACK SAVED — BACK TO THE BOOTCAMP, BOOTCAMP NOTE and NOTE SAVED — BACK TO THE BOOTCAMP) MUST be emitted inside a `text` code fence, exactly as pinned, with any placeholder filled in, because outside a fence a chat renderer joins the banner's lines into one. The fence holds the banner's lines only; what follows a banner stays outside it as ordinary text, and no verbosity preset suppresses a banner or removes its fence. The rule is stated once, in `ground-rules.md` → "Module start banners and transitions" (INV-300); every banner site points there, and every reminder that names a banner says the fence. A new banner is added to that statement. The module-completion line (INV-079) is not fenced, because a fence would show its bold markers, and MUST have a blank line between each `─` rule and the bold line. Enforced by `tests/test_banners_are_fenced.py`, which finds the banners by scan; it cannot establish that a live guide emits the fence, which a walk observes. (Source: GitHub issue #107, 2026-12-03.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## a-scene-can-carry-a-spoken-form-for-piper

- **Implemented:** 2026-12-03 (**Not a spec** — a dated record of one issue-driven run, GitHub issue #115, spec revision 1, a sub-issue of #113)
- **Commit:** uncommitted
- **Files changed:** `source/scripts/generate_recap_video.py`; `source/skills/graduation/SKILL.md`; `tests/test_recap_video.py`; `tests/test_graduation_video_step.py`; `tests/test_graduation_no_voice_guidance.py`; `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.47.2 (Senzing "current"), 2026-12-03, `get_capabilities`. Re-confirmed, not assumed: the change adds a storyboard field, a text transform, a bracket check and a `--sample` flag to the bundled video renderer, and a pronunciation step to graduation. Piper, its `[[ … ]]` phoneme syntax and the platform speech engines are not Senzing; the change names no SDK method, attribute, flag, error code or server tool. The test fixtures' phonemes for the word "Senzing" are test data, not a claim about Senzing. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** two approaches raced (Phase 5b); the winner, A, keeps the renderer's structure and adds `piper_text`, a `speak_to_wav` split of `synthesize_pcm` that the render and `--sample` share, and a `--sample` branch in `main`. The comparison is issue comment 3.
- **Summary:** a scene can carry an optional spoken form, `speech`, that Piper speaks in place of `narration` while the caption keeps the written text, and the renderer can voice one line as a sample clip so a changed pronunciation is heard before the video is rendered again.
  - **The field.** `COMMON_FIELDS` gains an optional `speech` text field, which `--schema` lists under `every_scene`; the module docstring's storyboard section documents it.
  - **Piper.** `voice_with_piper` speaks `piper_text(scene.get("speech") or scene["narration"])`. `piper_text` is the one place for Piper's text transforms: today it spells numbers out (`spell_numbers`) only outside `[[ … ]]` spans, which reach Piper as written.
  - **Everything else reads the narration.** `plan_timeline` is unchanged, so the platform engine, the re-voice after a Piper failure, the no-voice estimate and the caption (`caption`, else the narration) never see `speech`.
  - **Validation.** `phoneme_bracket_problem` is called from `validate_storyboard`, which `--check` and the render share: an unbalanced `[[` or `]]` in `speech` is `scenes[<i>].speech: unbalanced …` (`INVALID:`, exit 1).
  - **`--sample "<text>"`.** It finds Piper with `find_piper_voice` (`--voice-model`, `--project-root`), runs it with the render's arguments through `speak_to_wav` and `piper_text`, reads the clip's length from the WAV header, and only then moves the clip to `data/temp/video-check/sample-<n>.wav`, `<n>` the next free number from 1. It prints `SAMPLE: <path> (<seconds> s, <voice>)` and exits 0. With Piper out (`--no-voice` included) it prints `find_piper_voice`'s reason, runs no engine, writes nothing and exits 2. Beyond the issue's text, an empty or unbalanced line exits 1 and a Piper failure exits 3, each writing nothing; both are "Under `--sample`:" notes in the exit-code table, and the meanings of 0 to 3 are unchanged. It needs no storyboard, Pillow or ffmpeg.
  - **Graduation, Step 1c.** A new "When a word sounds wrong" subsection, after "Verify the video": Piper only (any other voice gets one line and nothing more); write a `speech` form and leave `narration` and `caption`; `--sample` each candidate and end the turn on the pinned "Which clip sounds right?", repeating until one does; re-render the full video once and verify it as "Verify the video" says; and the budget note against `TARGET_SECONDS` + `TOLERANCE_SECONDS`. "Out of tolerance" is unchanged. The worker added the verify sentence to the race winner's text, because a re-rendered video is a deliverable INV-129 requires verifying.
  - **Tests.** `tests/test_recap_video.py` gains `PiperTextHoldsEveryPiperTransform`, `PiperSpeaksTheSpokenForm`, `TheSpokenFormReachesOnlyPiper`, `TheSpokenFormIsValidated`, `TheSchemaDocumentsSpeech` and `TheSampleClip`, each with negative controls; its Piper fake now writes a real 44-byte WAV header, so the fake decode's `[44:]` is unchanged. `tests/test_graduation_video_step.py` gains `APronunciationFixIsSampledBeforeOneReRender`, which also matches the `SAMPLE:` form Step 1c states against what `sample_main` prints, and seven mutations as negative controls. Step 1c now asks four pinned questions, so the two guards that count them (`test_no_question_asks_about_the_model` and `test_the_three_offers_stay_the_only_questions`) expect 4 and name the new one; no assertion was removed. Reverting `voice_with_piper` to the narration, or dropping the bracket check, fails 9 of the new tests.
  - ⚠️ **What the guards cannot establish:** that real Piper 1.8.0 accepts every `[[ … ]]` form a guide writes, or that a live guide follows the subsection. The tests run a Piper fake; only a live walk observes either.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed. Not run on a real assistant.
- **Invariant answer:** this work establishes no new invariant. It changes what two registered invariants state, so it queues two `PROPOSED AMENDMENT` blocks for `/review-invariants` (INV-365). The renderer's half extends INV-342, whose 2026-10-02 (#341) note already says numbers are spelled out "in Piper's speech text only, with the captions and the platform engines given the narration unchanged": `speech` changes what Piper's text is, and that same clause is what keeps it from every other path, so a new id would split one rule in two. `--check`'s `VOICE:` line (#853) and the plan check (#854) were added to INV-342 the same way, as dated notes. The bracket check is INV-342's own "validate the storyboard … naming the field at fault and exiting 1". The graduation half is INV-340's subject, Step 1c, where the #341 note put the Piper offer. Two subjects, two amendments.

- **PROPOSED AMENDMENT to INV-342 — applied 2026-12-04 by the maintainer.**
    - ⛔ **Only Piper reads it: the platform engines and the no-voice estimate use the narration, and the caption never shows it.** — in `source/scripts/generate_recap_video.py`
    - ⛔ **each ``[[`` closed by a ``]]`` before the next opens (an unbalanced one is an invalid storyboard)** — in `source/scripts/generate_recap_video.py`
    - ⛔ **When Piper is out it prints why, as ``--check``'s ``VOICE:`` line does, writes nothing and exits 2: only Piper reads ``speech``, so no platform engine stands in.** — in `source/scripts/generate_recap_video.py`

  INV-342's #341 note says Piper's text is the narration with numbers spelled out, and that the captions and platform engines get the narration unchanged. With #115 Piper speaks a scene's `speech` when it has one, numbers are spelled out only outside `[[ … ]]`, and the renderer gains `--sample` with its own exit behavior. Left as it is, INV-342 describes Piper's text wrongly, says nothing that keeps `speech` out of the caption and the platform engines, and leaves `--sample`'s exit 2 and its "no platform engine stands in" free to drift.

  **INV-342** — (⚠️ **Dated note, 2026-12-03 (#115): the spoken form and the sample clip; the exit codes' meanings and the narration, caption, offline, audio-contract, `VOICE:` and plan rules above are unchanged.** A scene MAY carry an optional `speech` text field, which `--schema` MUST list. Piper MUST speak a scene's `speech` when it has one, else its narration, through one function, `piper_text`, which holds every Piper-only text transform; numbers MUST be spelled out only outside `[[ … ]]` phoneme spans, which reach Piper as written. Every other path MUST read the narration and never `speech`: the platform engines, the re-voice after a Piper failure included, the no-voice length estimate, and the burned-in caption, which stays `caption` or else the narration. `validate_storyboard`, which `--check` and the render share, MUST reject a `speech` whose `[[` and `]]` are unbalanced (each `[[` closed by a `]]` before the next opens), naming `scenes[<i>].speech`, as an invalid storyboard. `--sample "<text>"` MUST voice that one line with Piper only, found as the render finds it (`--voice-model`, `--project-root`), run with the render's arguments and spoken through `piper_text`. It MUST write the clip to `data/temp/video-check/sample-<n>.wav` under `--project-root`, `<n>` the next free number from 1, print `SAMPLE: <path> (<seconds> s, <voice>)` and exit 0. When Piper is out, `--no-voice` included, it MUST print why, as `--check`'s `VOICE:` line does, run no engine, write nothing and exit 2; no platform engine stands in. An empty or unbalanced line MUST exit 1 and a Piper failure exit 3, each writing nothing. It needs no storyboard, Pillow or ffmpeg. The rules above still bind. Enforced by `tests/test_recap_video.py` (`PiperTextHoldsEveryPiperTransform`, `PiperSpeaksTheSpokenForm`, `TheSpokenFormReachesOnlyPiper`, `TheSpokenFormIsValidated`, `TheSchemaDocumentsSpeech`, `TheSampleClip`).)
  *(No id is written as NNN deliberately here: this amends INV-342, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

- **PROPOSED AMENDMENT to INV-340 — applied 2026-12-04 by the maintainer.**
    - ⛔ **only when the render's `Voice:` line named Piper. With any other voice, say in one line that a pronunciation fix needs the Piper voice, and offer nothing more.** — in `source/skills/graduation/SKILL.md`
    - ⛔ **re-render the full video once, after the bootcamper has chosen, never once per candidate.** — in `source/skills/graduation/SKILL.md`

  INV-340 governs Step 1c and allows "at most one re-render" while verifying a video. #115 adds a pronunciation fix there: a fourth pinned question and a re-render the Bootcamper asks for. Left as it is, INV-340 says nothing about when the fix is offered, that every candidate is sampled before one re-render, or how this re-render relates to the verification's one re-render, so the next audit could read either as a breach.

  **INV-340** — (⚠️ **Dated note, 2026-12-03 (#115): a word that sounds wrong; the offer, storyboard, budget, verification, no-voice, Piper, screenshot and Intro rules above are unchanged.** When the Bootcamper says a word in the rendered video sounds wrong, Step 1c MUST offer a pronunciation fix only when the render's `Voice:` line named Piper; with any other voice it MUST say in one line that the fix needs the Piper voice and offer nothing more. With Piper it MUST write a `speech` form (a respelling, or Piper phonemes in `[[ … ]]`) in each scene that says the word, leaving `narration` and `caption` unchanged; run the renderer's `--sample` on each candidate and give the Bootcamper the clip paths; end the turn on the pinned question "Which clip sounds right?", repeating until one does (INV-056); and then re-render the full video once, never once per candidate, and verify it as any rendered video is verified (INV-129). When the clip's added seconds would push the video past `TARGET_SECONDS` + `TOLERANCE_SECONDS`, it MUST trim narration elsewhere before re-rendering. This re-render is the Bootcamper's request, not the verification's one re-render for a length out of tolerance, which is unchanged. The rules above still bind. Enforced by `tests/test_graduation_video_step.py` (`APronunciationFixIsSampledBeforeOneReRender`).)
  *(No id is written as NNN deliberately here: this amends INV-340, which is registered, so the note needs no new id. Should the maintainer register it as a new invariant instead, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## kiro-page-says-how-to-reduce-approval-prompts

- **Implemented:** 2026-12-02 (**Not a spec** — a dated record of one issue-driven run, GitHub issue #108, spec revision 1; source: feedback 2026-12-02, General / onboarding preface, `Source: bootcamper-reported`)
- **Commit:** committed (hash not recorded)
- **Files changed:** `hosts/kiro/fragments/site-tips.html` (new tip `approval-prompts`), `hosts/kiro/host.json` (new `options.approval_tip_sources`), `tests/test_kiro_approval_prompts_tip.py` (new), `specs/IMPLEMENTED.md`. Nothing in `source/` changed, no other assistant's files changed, and `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.47.2 (Senzing "current"), 2026-12-02, `get_capabilities`. Re-confirmed, not assumed: the tip states Kiro's settings, not Senzing's. It names the `senzing` MCP server entry and the `submit_feedback` tool only to say the bootcamp still asks before its feedback flow sends anything; `get_capabilities` lists `submit_feedback`, whose own contract says to show the exact message and get confirmation before sending, and `source/skills/bootcamp-onboarding/feedback.md` → "Show the exact message and ask" still asks for a yes on a pinned 👉 question before item 4 calls it. No absence claim is made about the server, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Kiro documentation check:** re-read on 2026-12-02 (the date recorded in `approval_tip_sources`). https://kiro.dev/docs/permissions/ names the per-chat modes Supervised, Accept file changes and Approve for me; Settings → Agent → Agent Autonomy (`kiroAgent.agentAutonomy`) for the mode a new chat starts in; **Always allow** creating a persistent allow rule; and that an untrusted workspace asks before every shell command and MCP tool call "even when a saved rule or `autoApprove` allows it". It gives workspace-trust steps only for the Kiro CLI. https://kiro.dev/docs/mcp/configuration/ names the user-level `~/.kiro/settings/mcp.json`, merged with the workspace file, which takes precedence, and `autoApprove` with `"*"` approving every tool. Neither page mentions `KIRO_HOME`; https://kiro.dev/docs/configuration/ says an absolute `KIRO_HOME` replaces `~/.kiro` for Kiro's global configuration. No page gives a Windows settings path. Nothing contradicted the spec.
- **Approach:** implemented directly (Phase 5a), following the update-uninstall tip (INV-444) and `options.skill_location_sources` (INV-252's #11 note).
- **Summary:** a Kiro bootcamper saw approval prompts again and again, and calls canceled at the prompt interrupted the hook install and Senzing lookups. The bootcamp deliberately names no interface control in the conversation (INV-247), and the Kiro install page said nothing about approvals.
  - **The tip.** The Kiro tips fragment gains an "Approval prompts" tip (id `approval-prompts`), between "Optional hooks" and "Update or uninstall". It names the three per-chat modes and Agent Autonomy (`kiroAgent.agentAutonomy`); **Always allow**; `"autoApprove": ["*"]` for the `senzing` server in `~/.kiro/settings/mcp.json`, or `settings/mcp.json` inside the folder `KIRO_HOME` names, and on Windows `.kiro` in the user folder (`%USERPROFILE%`), marked as the folder the Power is installed under because Kiro documents no Windows settings path; that `["*"]` approves `submit_feedback` too and the bootcamp still asks for a yes before its feedback flow sends anything; and, in one sentence, that an untrusted workspace still asks. It says the settings are optional, set before you start and not asked for by the bootcamp, that they come from Kiro's documentation and this page has not verified them in a run, and links https://kiro.dev/docs/permissions/ for everything else. The tip's items are paragraphs, not a list: `site/install.css` styles `.tip > p` and no list inside a tip, and changing the shared stylesheet would change every assistant's page.
  - **The record.** `options.approval_tip_sources` in `hosts/kiro/host.json` has `linux`, `macos` and `windows` entries, each `documented`, dated 2026-12-02, naming the three kiro.dev pages and saying no recorded run in `hosts/kiro/checks.json` observed these settings. The `windows` entry says no page gives a Windows settings path. The build does not emit it.
  - **Kept.** The Model tip's "The bootcamp never asks you to switch models or change settings along the way." is unchanged. No onboarding pointer to the tip (an INV-247 exception is out of scope). No sample `permissions.yaml` rules, trust steps or per-tool `autoApprove` list.
  - **Tests.** `tests/test_kiro_approval_prompts_tip.py`, 11 tests, stdlib only. It reads the Kiro fragment (one `approval-prompts` tip, its heading, each required phrase, the `href` to the permissions page), the built Kiro page (the id once), every other assistant's fragment and built page (no such tip), the record (three platforms, keys, status, date, both kiro.dev pages and the no-run sentence for `documented`, a matching `checks.json` run for `observed`, the Windows sentence) and the built Kiro package (no `approval_tip_sources`). Negative controls: the id renamed or doubled, the heading changed, the link changed, "has not verified" turned into a claim, each required phrase removed in turn, the tip pasted into another assistant's fragment, a platform dropped, the record emptied, a source without its link, an `observed` entry without a run, and a Windows entry without its sentence.
  - ⚠️ **What the guard cannot establish:** that Kiro still has these settings under these names, or that they reduce the prompts. Only a run on Kiro recorded in `hosts/kiro/checks.json` would show that, and none was made.
- **Verification:** both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify` (run after this entry was written); their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow and no workflow file changed. Not run on Kiro.
- **DEFERRED INVARIANT (resolved INV-465, registered by the maintainer 2026-12-04).** The Kiro install page says which Kiro settings reduce approval prompts, from Kiro's documentation, with the check recorded per platform, and no other assistant's page carries that tip. The rules already shipping, quoted:
    - ⛔ **The Kiro tips fragment holds exactly one tip with the id `approval-prompts`, headed "Approval prompts".** — in `tests/test_kiro_approval_prompts_tip.py` — **cite INV-NNN**
    - ⛔ **The tip links Kiro's permissions page, says its settings come from Kiro's documentation, and says this page has not verified them.** — in `tests/test_kiro_approval_prompts_tip.py` — **cite INV-NNN**
    - ⛔ **`options.approval_tip_sources` in `hosts/kiro/host.json` records the documentation check for `linux`, `macos` and `windows`.** — in `tests/test_kiro_approval_prompts_tip.py` — **cite INV-NNN**
    - ⛔ **No other assistant's tips fragment carries an `approval-prompts` tip.** — in `tests/test_kiro_approval_prompts_tip.py` — **cite INV-NNN**

  **Every site a citation must reach:** the four bullets above in the module docstring of `tests/test_kiro_approval_prompts_tip.py`. The tip in `hosts/kiro/fragments/site-tips.html` is reader-facing HTML and carries no invariant id, as the update-uninstall tip carries none for INV-444. **Checked, not a site:** `hosts/kiro/host.json` is JSON and cites nothing, as `skill_location_sources` cites nothing.

  ⚠️ **Why a new id and not an amendment to INV-444.** INV-444 is about one tip every page has; this rule is about a tip only one page may have, and a record of a documentation check. It applies INV-444's principle (no vendor-documented setting presented as followed) but has a second subject, the per-platform record, which INV-252's #11 note states only for the skill location. The maintainer may prefer a dated note under INV-444 instead; the wording below stands alone either way.

  The drafted wording:

  **INV-NNN** — The Kiro tips fragment (`hosts/kiro/fragments/site-tips.html`) MUST hold exactly one tip with the id `approval-prompts`, headed "Approval prompts". It names the per-chat permission modes and Agent Autonomy (`kiroAgent.agentAutonomy`), **Always allow**, `"autoApprove": ["*"]` for the `senzing` server in `~/.kiro/settings/mcp.json` with its `KIRO_HOME` and Windows forms, and that an untrusted workspace still asks; it says the bootcamp still asks for a yes before its feedback flow calls `submit_feedback`, that the settings are optional and set before the bootcamp starts, and that the bootcamp does not ask for them. Every setting it names MUST come from Kiro's documentation, the tip MUST say so and that the page has not verified them, and it MUST link https://kiro.dev/docs/permissions/. The check MUST be recorded as `options.approval_tip_sources` in `hosts/kiro/host.json`, one entry each for `linux`, `macos` and `windows` with `status`, `source` and `date`: `documented` names the kiro.dev pages read and claims no run, `observed` only with a matching run in `hosts/kiro/checks.json`. The record MUST NOT reach the built package. No other assistant's tips fragment may carry an `approval-prompts` tip, because the settings are Kiro's. The tip changes nothing the bootcamp says in the conversation (INV-247). ⚠️ Limits: the enforcer finds the words, the link and the record; it **cannot** establish that Kiro still has these settings or that they reduce the prompts. Enforced by `tests/test_kiro_approval_prompts_tip.py`. (Source: GitHub issue #108, 2026-12-02.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## headless-chrome-runs-on-a-disposable-profile

- **Implemented:** 2026-12-02 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #112, spec revision 1; source: feedback 2026-12-02, Truth Set visualization, `Source: self-observed (assistant retrospective)`)
- **Commit:** committed (hash not recorded)
- **Files changed:** `source/scripts/capture_screenshots.py`, `tests/test_chrome_runs_on_a_disposable_profile.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.47.2 (Senzing "current"), 2026-12-02, `get_capabilities`. Re-confirmed, not assumed: the change is about how the screenshot helper launches a local headless browser (its profile folder and its stderr). It names no SDK method, attribute, flag, error code or server tool. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a), as the refined issue specified.
- **Summary:** on macOS arm64 the helper found Chrome, every headless capture failed with a `path_service.cc` error, and it exited 2 with no reason. No launch passed `--user-data-dir`, so Chrome resolved the bootcamper's own profile, and every launch threw Chrome's stderr away.
  - **The profile.** One folder per `main()` run, made lazily with `tempfile.mkdtemp(prefix="chrome-profile-")` under `data/temp/` in the current directory, at the first Chrome launch. Every Chrome CLI launch (measure, capture, `--verify-scale`) and the Selenium options take `--user-data-dir=<it>` and `--no-first-run` from `_chrome_profile_args()`, a context manager held for as long as the launch runs (for Selenium, until the driver quits). `main()` is now a thin wrapper that opens the run and removes the folder in a `finally`; the old body is `_main()`. `data/` and `data/temp/` are removed afterwards only when this run created them and they are empty, so a project's own `data/temp/` is untouched and a test run leaves nothing in the repository. A launch made outside a `main()` run, as several tests make, gets a folder for that launch alone, removed after it. If `data/temp/` cannot be made, the run goes on with `--no-first-run` only and says so once on stderr. A failed removal is tried three times, 0.5 s apart (a Windows file lock can outlive the browser for a moment), then prints one stderr warning naming the folder; the exit code is unchanged.
  - **The reason.** `_chrome_reason` takes the last stderr line containing `ERROR` or `FATAL`, else the last non-empty line, cut to 300 characters; empty stderr reads "the browser printed no error output", and a timeout "timed out after 90 s" (600 s for `--verify-scale`). `_capture_chrome_cli` records it for the tab in flight, `capture()` keeps it per failed tab, and `main()` appends it to the exit-2 "A browser was found" message (which no longer sends the reader to "the browser's own error output" when a reason is known) and to the "no image for: …" line. Identical reasons print once; different ones are each kept, with their tabs. `_scale_dom` raises `_BrowserRunFailed` with the reason when Chrome times out or prints no DOM, and `run_scale_check` reports it in the error every `scale-check:` row carries. The measure pass shares the profile and adds no message. Exit codes are unchanged: a failed capture still exits 2, a partial one 0, a failed `--verify-scale` run 3.
  - **Not changed:** Playwright (it already launches with a fresh temporary profile), wkhtmltoimage, Selenium's exception text, tab handling and the manifest (INV-122).
  - **Tests.** `tests/test_chrome_runs_on_a_disposable_profile.py`, 28 tests, stdlib only, with `subprocess.run` and Selenium faked so no browser is launched. The launch sites are found by scanning the script with `ast` (every list or tuple holding a `--headless` argument, and every `subprocess.run` list starting with `exe`), at least four must be found, and each must splice in `_chrome_profile_args()`; negative controls drop the splice from one site and add a fifth launch. Behavior: each of the four launches carries the profile, which exists while Chrome runs; one run shares one folder under `data/temp/`, two runs get two, and it is gone after success, a failed capture and a backend that raises; a project's own `data/temp/` survives; an uncreatable `data/temp/` continues without the profile and says so once; a failed removal warns once and keeps exit 0. The reason: line choice, the 300-character cut and empty stderr; the exit-2 message with a reason, a timeout and empty stderr; the "no image for: …" line with one shared reason (printed once) and two different ones; `--verify-scale` with a failed run and a 600 s timeout. All 28 fail or error against the pre-change script except the two that cannot (a fifth launch is found; a project's own `data/temp/` is kept). The existing capture tests, including the real-Chrome ones on this machine, pass unchanged.
  - ⚠️ **What the guard cannot establish:** that a real Chrome on macOS now captures. That is #114.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **DEFERRED INVARIANT (resolved INV-466 and INV-467, split and registered by the maintainer 2026-12-04).** Every headless Chrome run the screenshot helper starts uses a disposable per-run profile, and a Chrome run that produces nothing reports Chrome's own reason. The rules already shipping, quoted:
    - ⛔ **Every headless Chrome run uses a disposable profile of its own.** — in `source/scripts/capture_screenshots.py` — **cite INV-NNN**
    - ⛔ **A Chrome run that produces nothing reports Chrome's own reason.** — in `source/scripts/capture_screenshots.py` — **cite INV-NNN**

  **Every site a citation must reach:** the two ⛔ comment lines in `source/scripts/capture_screenshots.py`, `# ⛔ **Every headless Chrome run uses a disposable profile of its own.**` beside `_PROFILE_PARENT` and `# ⛔ **A Chrome run that produces nothing reports Chrome's own reason.**` beside `_CHROME_TIMEOUT_S`, and the module docstring's sentence on the profile. No shipped Markdown states either rule; `module-completion.md`'s exit-2 branch ("a browser was found but every capture failed") reads the message and needs no change.

  ⚠️ **Why a new id and not an amendment to INV-122.** INV-122 governs what is captured (one image per tab, named for it), what is skipped and the three exit codes. It says nothing about which browser profile a capture runs on, and its only clause on messages is that the reason distinguishes "no headless capability" from "no requested tab exists". This change keeps every INV-122 clause and adds a rule about the launch itself. The maintainer may prefer a dated note under INV-122, or to split the two bullets into two invariants (profile, and reason), since they are two subjects; the wording below is written so either split stands.

  The drafted wording:

  Split in two by the maintainer's amend verdict on 2026-12-04 (two subjects, two invariants):

  **INV-NNN** — Every headless Chrome, Chromium or Edge run `capture_screenshots.py` starts, through its CLI (the measure pass, the capture and `--verify-scale`) or through Selenium, MUST pass `--user-data-dir` naming a disposable profile folder and `--no-first-run`, and MUST NOT run on the user's own browser profile. The folder MUST be made once per run with `tempfile.mkdtemp` under `data/temp/` in the current directory, shared by every launch in that run, and removed when the run ends, whether it succeeded, captured nothing or raised; folders the run created on the way are removed only if empty. If `data/temp/` cannot be made, the run MUST continue without `--user-data-dir` and say so on stderr, and a failed removal MUST print one stderr warning naming the folder; neither changes the exit code (INV-122). Playwright, which launches with its own temporary profile, is exempt. Enforced by `tests/test_chrome_runs_on_a_disposable_profile.py`, which finds the launch sites by scanning the script, so a new launch without the profile fails it. It **cannot** establish that a real Chrome on macOS captures with the profile (#114). (Source: GitHub issue #112.)

  **INV-NNN** — When a Chrome CLI capture in `capture_screenshots.py` writes no image, the browser's own reason MUST appear in the exit-2 "A browser was found" message and, when other tabs captured, in the "no image for: …" line; a `--verify-scale` run whose browser run fails MUST report it in its error. The reason is the last stderr line containing `ERROR` or `FATAL`, else the last non-empty line, cut to about 300 characters; a timeout is reported as "timed out after N s" and empty stderr in words; identical reasons for several tabs are printed once. Enforced by `tests/test_chrome_runs_on_a_disposable_profile.py`. It **cannot** establish what a real Chrome prints when it fails. (Source: GitHub issue #112.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## piper-says-the-terms-every-bootcamp-says

- **Implemented:** 2026-12-03 (**Not a spec** — a dated record of one issue-driven run, GitHub issue #116, spec revision 2, a sub-issue of #113)
- **Commit:** uncommitted
- **Files changed:** `source/scripts/generate_recap_video.py`; `tests/test_recap_video.py`; `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** still reproduces, server `sz-mcp-coworker` 1.47.2 (Senzing "current"), 2026-12-03, `get_capabilities`. The one Senzing fact the change carries is the set of languages the bootcamp offers, which the table must cover: the server still lists Python, Java and C# (official) and Rust and TypeScript/Node.js (community-maintained wrappers), the set `source/skills/bootcamp-preparation/SKILL.md:288` offers. How Piper or espeak-ng says a word is not a Senzing fact, and the word "Senzing" in the table is a pronunciation entry, not a claim about Senzing. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a): one module, an existing pattern to copy (`spell_numbers`), and one design in the issue.
- **Summary:** Piper says the terms every bootcamp says from one module-level table, applied only to Piper's speech text.
  - **The table.** `PRONUNCIATIONS` has an entry for each of Python, Java, C#, Rust, TypeScript, Node.js, Senzing and data. A value is a respelling, Piper phonemes in `[[ … ]]`, or the marker `KEEP_ESPEAK_DEFAULT`, which records that the term was checked and needs nothing. The starting values are the issue's: Java `[[ dʒˈɒvʌ ]]`, C# "C sharp", Node.js "Node J S", and the marker for the other five.
  - **Where it applies.** `piper_text` applies `pronounce` after `spell_numbers`, to the text outside `[[ … ]]` spans only, so the render and `--sample` both carry it, for `speech` or `narration` and for every Piper voice. The platform engines, the no-voice estimate and the captions still read the narration as written.
  - **Matching.** One case-insensitive pattern over the table's terms; no letter or digit may touch a match on either side, so "C#" and both halves of "TypeScript/Node.js" match and "metadata" does not. A possessive `'s` or `’s` is part of the match: a phoneme override takes a `z` inside its brackets ("Java's" → `[[ dʒˈɒvʌz ]]`), a respelling keeps the `'s` as typed ("C#'s" → "C sharp's"), and a marker term is left as written.
  - **Docstring.** The Piper fallback paragraph names the table, and `#116` joins the source issues.
  - **Tests.** `tests/test_recap_video.py` gains `TheTableCoversTheTermsEveryBootcampSays`, `PiperTextAppliesTheTable`, `PiperTextHandlesPossessives`, `TheTableReachesOnlyPiper`, `TheTableNeverReachesAPlatformEngineOrACaption`, `TheSampleClipAppliesTheTable` and `TheDocstringNamesTheTable`, with negative controls (a term touching a letter or digit, marker terms, a platform engine's text). A marker term's matching is shown by patching an override in for the test.
  - ⚠️ **What the guards cannot establish:** how the overrides sound. The tests run a Piper fake; the issue's listening check, each entry voiced with `--sample` on `en_US-ljspeech-high`, is the maintainer's, and its verdicts are recorded in the pull request.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed. Not run on a real assistant.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365).

- **DEFERRED INVARIANT (resolved INV-468, registered by the maintainer 2026-12-04).** Piper's pronunciation table covers every language the bootcamp offers, and applies to every bootcamp the same way. The rule already shipping, quoted:
    - ⛔ **Every language the bootcamp offers has an entry, whatever language was chosen.** — in `source/scripts/generate_recap_video.py` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ comment line in `source/scripts/generate_recap_video.py`, `# ⛔ **Every language the bootcamp offers has an entry, whatever language was chosen.**` beside `PRONUNCIATIONS`, and the module docstring's Piper fallback sentence naming the table. No shipped Markdown states the rule.

  ⚠️ **Why a new id and not a dated note under INV-342.** INV-342's #341 note keeps Piper's transforms (numbers spelled out) out of the captions and the platform engines, and #115's pending amendment makes `piper_text` the one place for them; this table rides inside that rule and needs no change to it. What is new is a coverage rule: the table must grow with the offered languages, and must not be tuned to one bootcamper's choice (INV-001, INV-002). The maintainer may prefer it as a further dated note under INV-342; the wording below is written so either stands.

  The drafted wording:

  **INV-NNN** — The recap-video renderer's `PRONUNCIATIONS` table MUST hold an entry for every programming language the bootcamp offers (the set bootcamp-preparation reads from `get_capabilities`), for Node.js, and for Senzing and data. Each entry MUST be an override (a respelling, or Piper phonemes in balanced `[[ … ]]`) or the explicit `KEEP_ESPEAK_DEFAULT` marker, and a language added to the offered set MUST gain an entry in the same change. The table MUST apply through `piper_text` only, to whole words ignoring case, outside `[[ … ]]` spans, for every Piper voice and every bootcamp alike, and no entry MAY depend on the language the bootcamper chose. Enforced by `tests/test_recap_video.py` (`TheTableCoversTheTermsEveryBootcampSays`, `PiperTextAppliesTheTable`, `TheTableReachesOnlyPiper`, `TheTableNeverReachesAPlatformEngineOrACaption`).
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## chrome-uses-a-mock-keychain-on-macos

- **Implemented:** 2026-12-03 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #132, spec revision 1; source: the maintainer, during #128's diagnosis)
- **Commit:** uncommitted
- **Files changed:** `source/scripts/capture_screenshots.py`, `tests/test_chrome_uses_a_mock_keychain_on_macos.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-03. Re-confirmed by reading the change: it adds one Chrome command-line flag on macOS and names no SDK method, attribute, flag, error code or server tool. The Senzing MCP server was not called, because its tools are not available in this session; with no Senzing fact in the change, nothing depends on it. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a): one module, and an existing pattern to copy (`_chrome_profile_args()` and its launch-site scan).
- **Summary:** on macOS every Chrome launch the screenshot helper makes passes `--use-mock-keychain`, so a keychain prompt cannot stall a capture.
  - **The helper.** `_chrome_platform_args()` returns `["--use-mock-keychain"]` when `sys.platform == "darwin"` and `[]` otherwise.
  - **The five launches.** The three Chrome CLI command lines (`_measure_chrome_cli`, `_capture_chrome_cli`, `_scale_dom`) and the Selenium options splice in `*_chrome_platform_args()`; Playwright launches with `p.chromium.launch(args=_chrome_platform_args())`, explicitly rather than through a library default.
  - **Tests.** `tests/test_chrome_uses_a_mock_keychain_on_macos.py`, 8 tests, stdlib only, no browser launched. The helper returns the flag for `darwin` and nothing for `linux` or `win32`. An `ast` scan of every `source/scripts/*.py` finds each launch site (a list or tuple holding a `--headless` argument, a `.launch(` call, or a `ChromeOptions(` call), requires all five known ones, and fails on any that does not use the helper; negative controls drop the splice from one command line, revert Playwright to a bare `launch()`, and plant a new launch. Against the pre-change script the new tests fail (3 failures, 3 errors).
  - **Not changed:** the Chrome launches in five test files (for example `tests/test_viz_tab_consolidation.py`), which the issue scopes out; wkhtmltoimage, which is not Chrome.
  - ⚠️ **What the guard cannot establish:** that the flag cures the empty-`HOME` hang seen in #128. That hang did not recur after a reboot, so there was nothing left to reproduce against.
- **Verification:** the verdict lines of both CI legs and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365).

- **DEFERRED INVARIANT (resolved INV-469, registered by the maintainer 2026-12-04).** On macOS every Chrome launch the screenshot helper makes passes `--use-mock-keychain`. The rule already shipping, quoted:
    - ⛔ **On macOS every Chrome launch passes `--use-mock-keychain` (#132).** — in `source/scripts/capture_screenshots.py` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ comment line in `source/scripts/capture_screenshots.py`, `# ⛔ **On macOS every Chrome launch passes `--use-mock-keychain` (#132).**` beside `_chrome_platform_args()`. No shipped Markdown states the rule.

  ⚠️ **Why a separate block and not a clause in #112's pending one.** The `headless-chrome-runs-on-a-disposable-profile` entry's DEFERRED INVARIANT is still unregistered, so there is nothing to amend yet. The two rules govern the same launches; the maintainer may fold this one into that draft at `/review-invariants` (it would then cover Playwright too, which that draft exempts). The wording below is written so either stands.

  The drafted wording:

  **INV-NNN** — On macOS (`sys.platform == "darwin"`), every Chrome, Chromium or Edge launch `capture_screenshots.py` makes, through its CLI (the measure pass, the capture and `--verify-scale`), Selenium or Playwright, MUST pass `--use-mock-keychain`, taken from the one helper `_chrome_platform_args()`; on every other platform the helper MUST return nothing. Playwright MUST receive it explicitly through `launch(args=...)`, never through a library default. Enforced by `tests/test_chrome_uses_a_mock_keychain_on_macos.py`, which finds the launch sites by scanning `source/scripts/*.py`, so a new launch that skips the helper fails it. It **cannot** establish that the flag prevents every keychain stall on a real Mac. (Source: GitHub issue #132.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## macos-temp-symlinks-and-browser-isolation-in-tests

- **Implemented:** 2026-12-03 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #129, a sub-issue of #128, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `source/scripts/write-gate.py`, `.claude/skills/dry-run/scaffold_project.py`, `tests/test_write_gate.py`, `tests/test_dry_run_scaffold.py`, `tests/test_container_route_build_and_run.py`, `tests/test_recap_video.py`, `tests/test_windows_browser_discovery.py`, `tests/test_auto_test_harness.py`, `.claude/skills/auto-test/autotest.py`, `.claude/skills/auto-test/SKILL.md`, `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-03. Re-confirmed by reading the change: it is about how paths compare where macOS temp folders are symlinks, and how a test isolates the host's browsers. It names no SDK method, attribute, flag, error code or server tool. The Senzing MCP server was not called, because its tools are not available in this session; with no Senzing fact in the change, nothing depends on it. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a).
- **Summary:** 13 tests that failed only on macOS now pass there, with no assertion weakened. Two causes were product gaps, two test-only.
  - **Write gate (product, 3 tests).** `location()` compared the target with `os.getcwd()` lexically, and `getcwd()` comes back resolved, so on macOS an in-project target spelled `/var/folders/...` or `/tmp/...` was blocked as outside the project. It now also exempts a target whose `realpath` lies inside the `realpath` of the working directory (POSIX paths only). Every target the lexical test already exempted is still exempt, and the only newly allowed targets are ones whose writes land in the project anyway.
  - **Dry-run scaffold (product, 1 test).** `TEMP_PREFIXES` is matched against the resolved path, so macOS's `/private/tmp` and `/private/var/tmp` were never refused. Both are now listed. The per-user temp directory (`/private/var/folders/...`) is still not refused, so `--run-root` behaves as before.
  - **Container route (test, 1 test).** The form prints the logical `pwd`; the test now compares `realpath` on both sides.
  - **Recap video (test, 4 tests).** The script resolves `--project-root`; `Project.root` and `TheSampleClip.root` are now resolved too.
  - **Windows browser discovery (test, 4 tests).** On a faked Windows the macOS `/Applications/...` candidates are still searched, and on a Mac with Chrome the real one answered. `resolve_on_fake_windows` now also patches `os.path.exists` to see only the fake install root; the lookup is unchanged.
  - **The auto-test harness's stated reason (consequence).** `tests/test_auto_test_harness.py` pinned the old gate behavior: an in-project file spelled through a symlink was blocked. Since the gate now resolves both sides, that test is renamed `test_an_unresolved_spelling_of_the_project_is_inside_it_to_the_gate` and asserts the file is allowed through either spelling. `make_run_root` still resolves its root, so the report names each path one way; its docstring, the module docstring of `.claude/skills/auto-test/autotest.py` and the matching row in `.claude/skills/auto-test/SKILL.md` now give that reason rather than the gate.
  - **New tests.** `AProjectReachedThroughASymlink` in `tests/test_write_gate.py` builds its own symlink, so it holds on every POSIX host: an in-project target spelled through the link is allowed, and a neighbor the link leads to is still blocked (negative control). `TestMacOSTempSpellingsAreRefused` in `tests/test_dry_run_scaffold.py` pins `/private/tmp` and `/private/var/tmp` as refused and `/private/var/folders/...` as not (negative control). With the two product changes reverted, the new tests and the three formerly failing write-gate cases fail and the scaffold refusal fails.
- **Verification:** the verdict lines of both CI legs and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **Invariant answer:** this work establishes no new invariant. The write-gate change brings the gate into line with INV-200, which already requires the gate to "resolve first, then compare"; its wording needs no change. The scaffold refusal is a maintainer-tool guard (#840) that no invariant governs, and this change extends it to the macOS spellings of the same two folders.

## scripts-cite-no-specs-path

- **Implemented:** 2026-12-03 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #126, spec revision 1; seen on a real Mac in #114)
- **Commit:** uncommitted
- **Files changed:** `source/scripts/capture_screenshots.py`, `tests/test_settle_signal_is_reported.py`, `tests/test_scripts_cite_no_specs_path.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-03, server `sz-mcp-coworker` 1.48.1, tool called: `get_capabilities`. Re-confirmed by reading the change: it replaces a file path in a stderr warning with two invariant ids and adds a static scan of string literals; it names no SDK method, attribute, flag, error code or server tool. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a).
- **Summary:** the `unsettled` capture warning no longer sends the reader to a `specs/` file. The file it named, `specs/graph-capture-budget-does-not-converge-at-truth-set-density.md`, does not exist in this repository, and a bootcamper's project has no `specs/` folder at all.
  - **The warning.** Its closing parenthesis now reads `(INV-298, INV-299)`; nothing else in the message changes. The stale "Do NOT re-run … headless virtual time does not advance it" explanation stays, because #125 owns it.
  - **The test docstring.** `tests/test_settle_signal_is_reported.py` now cites `specs/INVARIANTS.md` INV-298 instead of the missing file.
  - **The guard.** `tests/test_scripts_cite_no_specs_path.py`, 11 tests, stdlib only. It parses every `source/scripts/*.py` with `ast` and fails on any string literal (str or bytes, including each part of an f-string and implicitly concatenated literals) that contains `specs/` and is not a docstring, naming the file and line. A docstring is the first statement of a module, class or function body when it is a plain string; comments never reach `ast`. Controls cover a plain literal, a concatenated one, an f-string part, bytes, all four docstring positions (exempt), a comment (exempt), a string statement after the docstring (found) and an f-string in docstring position (found). A second test pins that the `unsettled` warning ends with `(INV-298, INV-299).\n`. Against the pre-change script the guard fails (2 failures), naming `source/scripts/capture_screenshots.py:2196`.
  - **Not changed:** the same missing path in the docstring of `.claude/skills/dry-run/measure_label_occlusion.py`, a maintainer tool outside `source/scripts/` and outside this issue's scope; docstrings and comments in `source/scripts/`, which are for maintainers.
- **Verification:** the verdict lines of both CI legs and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365).

- **DEFERRED INVARIANT (resolved INV-470, registered by the maintainer 2026-12-04).** No message a bundled script can print names a `specs/` path. The rule already shipping, quoted:
    - ⛔ **No message a bundled script can print names a ``specs/`` path (#126).** — in `tests/test_scripts_cite_no_specs_path.py` — **cite INV-NNN**

  **Every site a citation must reach:** the first line of the module docstring of `tests/test_scripts_cite_no_specs_path.py`. No shipped file states the rule; the scripts it governs carry no ⛔ line for it, because the rule is about what they must not say.

  **Why it is not an existing invariant:** INV-108 keeps dev-only tests out of `source/` and INV-307 freezes `specs/`; neither says what a shipped script may print. INV-298 and INV-299 govern the capture itself, not the citation in its warning.

  The drafted wording:

  **INV-NNN** — No string literal in `source/scripts/*.py` other than a docstring MAY contain `specs/`: a message a bundled script can print MUST NOT send the reader to a `specs/` path, because a bootcamper's project has no `specs/` folder; it cites the invariant id instead. Docstrings and comments, which are for maintainers, are exempt. Enforced by `tests/test_scripts_cite_no_specs_path.py`, which parses each script with `ast`, so f-string parts and implicitly concatenated literals are covered. It **cannot** see a path assembled at run time from parts that do not each contain `specs/`, nor scripts outside `source/scripts/` or in other languages. (Source: GitHub issue #126.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## capture-refuses-a-server-that-does-not-answer

- **Implemented:** 2026-12-03 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #127, spec revision 1; source: a real Mac run, #114)
- **Commit:** uncommitted
- **Files changed:** `source/scripts/capture_screenshots.py`, `source/skills/bootcamp-onboarding/module-completion.md`, `tests/test_capture_refuses_a_server_that_does_not_answer.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-03, server `sz-mcp-coworker` 1.48.1, tools called: `get_capabilities` (for the version only). Re-confirmed by reading the change: it is about whether a local HTTP server answers before a browser captures it, and names no SDK method, attribute, flag, error code or server tool. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a): one script, one shipped step, and an existing pattern to copy (the deep-linking pre-flight in `_main`, which also writes the manifest and stops before any backend).
- **Summary:** a `--url` capture of a server that does not answer now writes no PNG and exits 2, instead of exiting 0 with pictures of the browser's error page under the tab names.
  - **The check.** `_server_not_answering(url)` sends one GET to the URL with a 5 second timeout (`_ANSWER_TIMEOUT_S`) and returns `""` for any HTTP response, 4xx, 5xx and redirects included. A redirect is never followed, so the request goes nowhere but the local URL. It returns the reason otherwise: connection refused, connection reset, no answer within 5 seconds, or the connection closed without an HTTP response. It refuses a non-local URL itself, before sending anything (INV-091). An `https` local URL is checked without certificate verification, so a self-signed local server is not reported as down.
  - **Where it runs.** In `_main`, once, right after the INV-091 locality check and before the tab pre-flight and every backend; only for `--url`, never for `--html`. When the server does not answer, the helper prints a message naming the URL and the failure, writes the manifest with every requested tab under `failed` and that reason, and exits 2.
  - **The shipped step.** `module-completion.md`'s INV-122 exit-code block keeps its three exit-2 reasons and the do-not-install rule word for word (`tests/test_capture_exit_codes_are_not_conflated.py` and `tests/test_coherence_sweep_523.py` pin them), and adds a sub-bullet, "A fourth exit-2 reason: the server did not answer". For that reason only, it says to re-run the same capture against the `--html` snapshot (same `--name` and tab list), and to skip screenshots only if that run also exits non-zero. The text names no assistant. The script's docstring lists the new exit-2 reason too.
  - **Tests.** `tests/test_capture_refuses_a_server_that_does_not_answer.py`, 16 tests, stdlib only, every server bound to 127.0.0.1 on an OS-chosen port, no network beyond localhost. Nothing listening on a free port: exit 2, the URL and "connection refused" on stderr, no PNG, no backend called, and the manifest's failed reason. A server answering 500 is captured (exit 0, a fake backend reached); 404, 500, 503 and a 302 to a remote host all count as answering with exactly one request; the check runs once for three tabs; a silent socket times out; a hang-up counts as not answering; a remote URL raises before sending; `--html` never calls the check; the `module-completion.md` text, which keeps the three earlier reasons. Against the pre-change script the new tests fail (6 failures, 10 errors). `tests/test_capture_exit_codes_are_not_conflated.py` still passes unchanged.
  - **Not changed:** Module 3b's line "Capturing from a port nothing is listening on exits 2", which was false before this change and is true now; Module 3b and Module 7 defer to `module-completion.md` for the exit-2 response, so the fallback reaches them by reference. Why the server exited at start in #114 is out of scope.
- **Verification:** the verdict lines of both CI legs (empty `HOME` outside `/tmp`) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed. Not run on a real assistant.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365). It changes the wording of neither INV-122 nor INV-091: INV-122's exit codes keep their meanings (a server that did not answer is "nothing capturable", exit 2, and its reason is reported distinctly, as INV-122 already requires of exit-2 reasons), and the check sends nothing to a non-local host.

- **DEFERRED INVARIANT (resolved INV-471, registered by the maintainer 2026-12-04).** A `--url` capture of a server that does not answer writes no PNG and exits 2, and the capture step falls back to the snapshot. The rule already shipping, quoted:
    - ⛔ **A `--url` capture of a server that does not answer writes no PNG and exits 2 (#127).** — in `source/scripts/capture_screenshots.py` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ line in the docstring of `_server_not_answering()` in `source/scripts/capture_screenshots.py`, and the "**A fourth exit-2 reason: the server did not answer**" sub-bullet in `source/skills/bootcamp-onboarding/module-completion.md`'s INV-122 exit-code block.

  ⚠️ **Why a new id and not a dated note under INV-122.** INV-122 governs tab naming and what each exit code means, and both are unchanged; INV-168 set the precedent of a separate invariant for a further exit-2 reason ("found but produced nothing"). What is new is a pre-capture liveness rule with its own response at the call site. The maintainer may prefer it as a dated note under INV-122; the wording below is written so either stands.

  The drafted wording:

  **INV-NNN** — Before any backend runs, a `--url` capture by `capture_screenshots.py` MUST send exactly one HTTP request, after the INV-091 locality check, to the target URL, following no redirect. Any HTTP response within 5 seconds, 4xx and 5xx included, counts as answering and capture proceeds. When the server does not answer (connection refused or reset, no answer within 5 seconds, or no HTTP response), the helper MUST write no PNG, MUST name the URL and the failure on stderr and in the manifest's `failed` reasons, and MUST exit 2. `--html` captures MUST NOT make the check. The capture step in `module-completion.md` MUST list "the server did not answer" as an exit-2 reason distinct from the others, and for that reason only MUST re-run the capture against the `--html` snapshot, skipping screenshots only if that run also exits non-zero. Enforced by `tests/test_capture_refuses_a_server_that_does_not_answer.py`. (Source: GitHub issue #127, from #114.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## ci-proves-a-browser-is-found

- **Implemented:** 2026-12-04 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #131, spec revision 1; follows #128 and #130)
- **Commit:** uncommitted
- **Files changed:** `.github/workflows/test-suite.yaml`, `tests/test_ci_workflow_browser_guard.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-04, server `sz-mcp-coworker` 1.48.1, tool called: `get_capabilities`. Re-confirmed by reading the change: it adds a CI step that looks up a browser and a text-level test of the workflow; it names no SDK method, attribute, flag, error code or server tool. No absence claim about Senzing is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a), copying the shape of the existing "Confirm fpdf2 really is absent" step.
- **Summary:** both CI legs now prove they found a browser before the suite runs. #128 assumed CI had no Chrome, so the browser-gated tests always skipped there. GitHub's `ubuntu-latest` image (Ubuntu 26.04, image `20261122.9.1`) lists Google Chrome 158.0.8127.36, Chromium 158.0.8127.0 and Microsoft Edge 158.0.4370.33, and `main`'s fpdf2-present leg skipped 15 tests against 64 on a Mac where the browser tests run, so CI very likely runs them already. What was missing is proof, and protection against a silent skip if the image or the lookup ever changes.
  - **The step.** "Confirm a headless browser is found", with no `if:`, so both fpdf2 legs run it, placed before "Run the test suite", with `shell: bash`. It loads `source/scripts/capture_screenshots.py` from its path, as the tests do, and calls `_chrome_exe()`. It fails with `::error::` when that returns nothing. Otherwise it prints the path and runs `--version`, and fails with `::error::` when that does not run. It adds no action and no permission.
  - **Run locally**, the step's own script (extracted from the parsed YAML) exits 0 and prints `Google Chrome 157.0.8103.52` on macOS. With the lookup replaced by an empty result it exits 1 with the "No headless Chrome" error; with `/usr/bin/false` as the browser it exits 1 with the "did not run" error.
  - **The guard.** `tests/test_ci_workflow_browser_guard.py`, 12 tests, stdlib only, reading the workflow as text as `test_ci_workflow_guards_the_fpdf2_matrix.py` does. They check that the step exists, has no `if:`, precedes the suite, loads the script from its path, calls `_chrome_exe()`, declares bash, errors on no browser and on a browser that will not run, prints the path and `--version`, and adds no `uses:`. Against the pre-change workflow 8 of them fail.
  - **Not changed:** the tests, `capture_screenshots.py` and the browser lookup. No browser is installed or pinned in CI.
- **Verification:** the verdict lines of both local CI legs and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` runs a remote reusable workflow and cannot run locally; this change edits a workflow file, so it runs on the PR. Which browser the runner finds is recorded by the step's first CI run, not here.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365).

- **DEFERRED INVARIANT (resolved INV-472, registered by the maintainer 2026-12-04).** Every CI leg proves it found a browser before the suite runs. The rule already shipping, quoted:
    - ⛔ **Every CI leg proves it found a browser before the suite runs (#131).** — in `tests/test_ci_workflow_browser_guard.py` — **cite INV-NNN**

  **Every site a citation must reach:** the first line of the module docstring of `tests/test_ci_workflow_browser_guard.py`, and the comment above the "Confirm a headless browser is found" step in `.github/workflows/test-suite.yaml`.

  **Why it is not an existing invariant:** INV-305 covers the two-cell fpdf2 matrix, the absent cell's negative control, its notice and its skip count; it says nothing about a browser. The maintainer may prefer this as a dated note under INV-305, since both rules keep a CI leg from passing without testing what it claims to; the wording below stands either way.

  The drafted wording:

  **INV-NNN** — Every leg of `.github/workflows/test-suite.yaml` MUST, before the test suite runs, look the browser up with `capture_screenshots._chrome_exe()` loaded from `source/scripts/capture_screenshots.py`, print the path it found and that browser's `--version`, and fail the job with `::error::` when no browser is found or `--version` fails. The step MUST NOT be limited to one leg by an `if:`. Enforced by `tests/test_ci_workflow_browser_guard.py`, which reads the workflow as text. It **cannot** show that the runner has a browser or that the step passed; each CI run's log shows that. (Source: GitHub issue #131.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## unsettled-warning-names-both-causes

- **Implemented:** 2026-12-04 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #125, spec revision 2; seen on a real Mac in #114). **Partial:** the wording half only. The fresh Java capture on a current build, which the issue's first three acceptance criteria need, is left to the maintainer's real run, and #125 stays open for it.
- **Commit:** uncommitted
- **Files changed:** `source/scripts/capture_screenshots.py`, `tests/test_settle_signal_is_reported.py`, `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-04, server `sz-mcp-coworker` 1.48.1, tool called: `get_capabilities`. Re-confirmed by reading the change: it rewords a stderr warning about the visualization page's `data-graph-settled` signal; it names no SDK method, attribute, flag, error code or server tool. No absence claim about Senzing is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a). Decisions from the maintainer: build only the wording now (the PR says "Part of #125"), and replace the old "Do NOT re-run" explanation rather than keep it.
- **Summary:** the `unsettled` capture warning no longer blames the layout alone. It reports that the page never set `data-graph-settled`, and names both causes a missing signal cannot tell apart: the layout did not settle, or the server or snapshot predates INV-298 (generated before 2026-11-14, when the signal entered `source/` in `55971ad`) and never sets it. It tells the reader to regenerate from a current build and capture again: if it still warns, the layout did not settle.
  - **Removed:** the "Do NOT re-run expecting a different result" explanation and its 2026-09-03 measurement (the layout advancing ~5 of ~300 ticks under headless virtual time). It predates the capture render (INV-299), which finishes the layout synchronously, and it told the reader not to do the one thing that separates the two causes.
  - **Kept:** the opening phrase "captured … BEFORE the layout reported itself settled", which existing tests use to find the warning, and the `(INV-298, INV-299)` ending that #126 pinned.
  - **The test:** `test_the_warning_names_both_causes_and_how_to_tell_them_apart` in `tests/test_settle_signal_is_reported.py` asserts the two causes, the 2026-11-14 date and the regenerate advice, and that "Do NOT re-run" is gone. It reads the stderr with whitespace collapsed. Against the pre-change script it fails 4 times (3 subtests and the absence check). The module docstring's paragraph on the 2026-09-03 measurement is reworded to match.
  - **Not done here:** the fresh Java capture and its result on #125, and any follow-up issue it calls for.
- **Verification:** the verdict lines of both CI legs and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **Invariant answer:** this work establishes no new invariant. It rewords a message the existing INV-298 (report a capture taken without the settled signal) and INV-299 (the capture render) already govern, and changes neither rule's wording or reach.

## macos-jvm-launcher-avoids-the-java-stub

- **Implemented:** 2026-12-04 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #140, spec revision 1; found in the fresh Java run for #125)
- **Commit:** uncommitted
- **Files changed:** `source/skills/module-02-sdk-setup/SKILL.md`, `source/skills/module-03b-truthset-visualization/visualization-api-reference.md`, `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`, `tests/test_server_launch_warns_about_protected_launchers.py`, `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** server now contradicts the plugin's corrected guidance. 2026-12-04, server `sz-mcp-coworker` 1.48.1, tool called: `sdk_guide(topic='install', platform='macos_arm', language='java')`. Its `gotchas[]` entry reads: "Java on macOS: -Djava.library.path alone is insufficient. DYLD_LIBRARY_PATH must be set at the shell level before JVM launch. Run: java -cp \"${SENZING_ROOT}/sdk/java/sz-sdk.jar:myapp.jar\" MyApp". Its bare `java` is `/usr/bin/java` on a Mac whose JDK `bin` is not first on `PATH`, and that stub strips `DYLD_LIBRARY_PATH`. The stub's behavior is a macOS fact, not a Senzing one, so it is recorded as an environment observation (INV-080/INV-149). No absence claim is made, so no `owner-checked:` is owed.
  - **Upstream:** sent 2026-12-04 via `submit_feedback` (category `bug`), with the maintainer's explicit yes for this message; re-checked first against `sdk_guide(topic='install', platform='macos_arm', language='java')` the same day, whose gotcha was unchanged. The server reports submissions as anonymous, so no follow-up will come through it. The sent text expands this draft with the SDK cask version (4.4.4) and the other JDK stubs. Original draft: "sdk_guide(topic='install', platform='macos_arm', language='java') gotcha says 'Run: java -cp \"${SENZING_ROOT}/sdk/java/sz-sdk.jar:myapp.jar\" MyApp'. On macOS, bare `java` resolves to /usr/bin/java whenever the JDK's bin is not first on PATH. /usr/bin/java is Apple's SIP-protected stub, which strips DYLD_* before exec'ing the JDK, so the program fails with 'UnsatisfiedLinkError: no Sz in java.library.path' even though DYLD_LIBRARY_PATH is set in the shell, the exact failure the gotcha is warning about. Verified on macOS 27.2.1 arm64, SIP enabled: System.getenv(\"DYLD_LIBRARY_PATH\") is null through /usr/bin/java and the Senzing lib path through $(/usr/libexec/java_home)/bin/java. Suggest the gotcha run \"$JAVA_HOME/bin/java\" or \"$(/usr/libexec/java_home)/bin/java\" and say why /usr/bin/java cannot be used."
- **Approach:** implemented directly (Phase 5a). Decisions from the maintainer in the refine session: resolve `$JAVA_HOME/bin/java`, then `$(/usr/libexec/java_home)/bin/java`; stop when neither works; draft the upstream message unsent.
- **Summary:** a Java bootcamper's launcher on macOS no longer runs `/usr/bin/java`.
  - **Module 2** ("macOS + a JVM language") gains a ⛔ bullet. It says why the stub cannot be used (it strips `DYLD_*` even in the foreground) and gives the resolution snippet: `$JAVA_HOME/bin/java` when executable, else `$(/usr/libexec/java_home)/bin/java`, else stop with "No JDK found: install a JDK, or set JAVA_HOME to one." A `JAVA_HOME` without an executable `bin/java` counts as unset, and the other JDK stubs (`javac`, `jshell`, `jar`) are named.
  - **`visualization-api-reference.md`** ("Server lifetime") names `/usr/bin/java` and the other JDK stubs as protected wrappers, in the rule's heading and its list, pointing at Module 2 for the resolution. "Foreground programs work throughout" now says they work only through the JDK's own binary, with this run's demonstration.
  - **Module 7**'s pointer names the stub alongside `nohup`, `env` and `bash -c`.
  - **Run locally** on macOS 27.2.1 arm64, the snippet (with its `exec` line replaced by a print) resolved the Homebrew JDK with no `JAVA_HOME`, with a valid one, and with `JAVA_HOME=/nonexistent`. With `java_home` replaced by a failing command it printed the message and exited 1.
  - **The guard:** `tests/test_server_launch_warns_about_protected_launchers.py` adds `` `/usr/bin/java` `` to the protected launchers the contract must name, and a new class `TheJvmLauncherNeverUsesTheJavaStub` (3 tests). Those tests check that Module 2's section names the stub and its foreground failure, that `JAVA_HOME` is tried before `java_home` in the snippet, and that the snippet stops with a message and never runs plain `java`. Its docstring's foreground paragraph is corrected. Against the pre-change guidance the file fails 3 tests with 1 error.
  - **Not changed:** C# on macOS, Linux and Windows. Projects generated earlier keep their launcher.
- **Verification:** the verdict lines of both CI legs and of `citations.py verify` (run after this entry was written) are in the PR. The macOS behavior itself cannot run in CI (Linux, INV-108); it rests on the demonstration above. `lint-workflows` was not run locally, because no workflow file changed.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365).

- **DEFERRED INVARIANT (resolved INV-473, registered by the maintainer 2026-12-04).** On macOS a Java bootcamper's launcher runs the JDK's own `java`, never `/usr/bin/java`. The rule already shipping, quoted:
    - ⛔ **On macOS the launcher runs the JDK's own `java`, never `/usr/bin/java` (#140).** — in `source/skills/module-02-sdk-setup/SKILL.md` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ bullet in `source/skills/module-02-sdk-setup/SKILL.md` ("macOS + a JVM language"); the "Server lifetime" rule in `source/skills/module-03b-truthset-visualization/visualization-api-reference.md`; the pointer in `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`; and the docstring of `tests/test_server_launch_warns_about_protected_launchers.py`.

  **Why it is not an existing invariant:** the "direct child of the shell" rule this extends cites only INV-001 (every platform is first-class) and INV-002 (the rule is about the launcher, not the language); no registered invariant states which binaries strip `DYLD_*` or how the JVM is resolved. INV-199 keeps the fix inside the project, which a project-local launcher honors. The maintainer may prefer to register the protected-launcher rule and this one together.

  The drafted wording:

  **INV-NNN** — On macOS, every JVM program the bootcamp starts MUST be launched through the JDK's own `java`: `$JAVA_HOME/bin/java` when `JAVA_HOME` is set and that file is executable, otherwise `$(/usr/libexec/java_home)/bin/java`. When neither yields an executable, the launcher MUST stop before starting Java with a message naming the fix, and MUST NOT fall back to `java` on `PATH`. `/usr/bin/java` and the other JDK stubs in `/usr/bin` MUST NOT be used, because each is a protected binary and System Integrity Protection strips `DYLD_*` when it execs the JDK, so the native library is not found even in the foreground. Enforced by `tests/test_server_launch_warns_about_protected_launchers.py`, which reads the guidance as text; it **cannot** observe SIP, which CI on Linux does not have. (Source: GitHub issue #140.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## release-is-done-when-promotion-merges

- **Implemented:** 2026-12-04 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #135, spec revision 2; this run delivers one acceptance criterion only, chosen by the maintainer, and the pull request refers to #135 without closing it)
- **Commit:** uncommitted
- **Files changed:** `.claude/skills/release/SKILL.md`, `tests/test_release_is_done_when_promotion_merges.py`, `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact). Confirmed: the change is one step in the maintainer's release checklist, about the public repository's pull request; it states nothing about the Senzing SDK, the MCP server or entity resolution.
- **Approach:** implemented directly (Phase 5a). The rest of #135 (tag a release, `/propagate-to-public`, the promotion pull request to `Senzing/bootcamp`, the post-merge install checks) waits on a tagged release; none exists on 2026-12-04, and the issue's open question (which version, and when) is the maintainer's.
- **Summary:** the release skill's "After it runs" list gains step 4: ⛔ a release is not done until its promotion pull request to `Senzing/bootcamp` merges (signed commit, code-owner review). Until then the public repository serves the previous version or nothing, and `copilot plugin marketplace add Senzing/bootcamp` finds no marketplace. "Steps 2 and 3 are the maintainer's to run" becomes "Steps 2 to 4". `/release` still never pushes or publishes (INV-301).
  - **The guard:** `tests/test_release_is_done_when_promotion_merges.py` (4 tests) reads the "After it runs" section, whitespace-flattened, and requires the statement as numbered step 4, the public repository's name, "Steps 2 to 4 are the maintainer's to run", and no wording that has `/release` push, open or merge. Against the pre-change skill it fails 3 tests.
- **Verification:** the verdict lines of both CI legs and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because no workflow file changed.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365).

- **DEFERRED INVARIANT (resolved INV-474, registered by the maintainer 2026-12-04).** A release is not done until its promotion pull request to the public repository merges. The rule already shipping, quoted:
    - ⛔ **A release is not done until its promotion pull request merges (#135).** — in `.claude/skills/release/SKILL.md` — **cite INV-NNN**

  **Every site a citation must reach:** step 4 of "After it runs" in `.claude/skills/release/SKILL.md`, and the docstring of `tests/test_release_is_done_when_promotion_merges.py`.

  **Why it is not an existing invariant:** INV-301 says `/release` does not publish, and stays true; it says nothing about when a release counts as finished. No registered invariant ties a release's completion to the public repository.

  The drafted wording:

  **INV-NNN** — A release MUST NOT be reported or treated as done until its promotion pull request to `Senzing/bootcamp` has merged. `/release` itself still never pushes or publishes (INV-301): the promotion, the pull request and its merge are the maintainer's steps, and the release skill MUST list the merge among them. Enforced by `tests/test_release_is_done_when_promotion_merges.py`, which reads the skill as text; it **cannot** observe the public repository or a maintainer's actions. (Source: GitHub issue #135.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## invariant-review-2026-12-04

- **Commit:** uncommitted
- **Date:** 2026-12-04 (**Not a spec**: a dated record of one `/review-invariants` session. A review record mints ids and adds citations; it establishes no invariant of its own. Every invariant registered here was established by the earlier implementation named in its Source.)
- **Registered (15 ids):**
  - INV-460 and INV-461, from `query-visualize-and-discover-takes-the-serial-comma` (#109). **Amended by splitting:** one draft held two subjects (the serial comma, and a retired module name staying a recap alias). INV-460 needed a shipped site, so a sentence stating the serial comma was added under Bootcamp preparation's module table.
  - INV-462, from `mapping-fetch-refused-by-the-host-has-one-recovery` (#111).
  - INV-463, from `sdk-setup-finds-its-container-runtime-with-one-probe` (#110).
  - INV-464, from `banners-are-emitted-in-a-text-fence` (#107).
  - INV-465, from `kiro-page-says-how-to-reduce-approval-prompts` (#108).
  - INV-466 and INV-467, from `headless-chrome-runs-on-a-disposable-profile` (#112). **Amended by splitting** into the disposable profile and the browser's own reason, as the draft itself suggested.
  - INV-468, from `piper-says-the-terms-every-bootcamp-says` (#116); the draft's missing Source was added.
  - INV-469, from `chrome-uses-a-mock-keychain-on-macos` (#132); a "why not a note under INV-466" sentence was added.
  - INV-470, from `scripts-cite-no-specs-path` (#126).
  - INV-471, from `capture-refuses-a-server-that-does-not-answer` (#127); a "why not a note under INV-122" sentence was added.
  - INV-472, from `ci-proves-a-browser-is-found` (#131).
  - INV-473, from `macos-jvm-launcher-avoids-the-java-stub` (#140). The wider protected-launcher list (`nohup`, `env`, `bash -c`) remains unregistered.
  - INV-474, from `release-is-done-when-promotion-merges` (#135).
- **Amendments applied (15 dated notes):** INV-065, INV-172, INV-227, INV-239, INV-352, INV-354, INV-357, INV-370, INV-387, INV-390, INV-413 and INV-422 (the #109 rename note; INV-065's mentions the example recap, the other eleven carry identical text, which the maintainer chose to apply together); INV-195 (#110); INV-342 and INV-340 (#115).
- **Held:** none this session. The four blocks held earlier stay held, their revisit conditions unmet.
- **Remaining:** pending 0.
- **Test changes this session forced:**
  - `tests/test_invariant_enforcer_citations.py` `EXPECTED_PAIRS` 399 → 415, re-derived by the extractor at each step.
  - `tests/test_supersession_has_one_syntax.py` gained INV-195 in `REVIEWED_NOT_A_SUPERSESSION`: its #110 note withdraws a sentence of its own #613 note.
  - `tests/test_any_language_contract_complete.py` gained INV-466, INV-467, INV-469 and INV-471 in `APPARATUS_EXEMPT`: each binds `capture_screenshots.py`, plugin-side capture apparatus.
  - Where a test pins a line's exact opening, the citation was placed beside the pinned text rather than inside it; no assertion was changed.
- **Verification:** `citations.py verify` clean at 471 invariants; `coverage_reports.py shipped` lists none of the new ids; `python3 -m unittest discover -s tests` `OK (skipped=192)`; `tools.bootcamp_build check` OK.
- **Not committed:** the session left every change in the working tree (INV-310).

## a-dead-port-no-longer-loses-every-image

- **Implemented:** 2026-12-04 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #147, spec revision 1; follows #127, INV-471)
- **Commit:** uncommitted
- **Files changed:** `source/skills/module-03b-truthset-visualization/phase1-visualization.md`, `source/skills/bootcamp-onboarding/module-completion.md`, `tests/test_capture_refuses_a_server_that_does_not_answer.py`, `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-04, server `sz-mcp-coworker` 1.48.2, tools called: `get_capabilities` (for the version only). Re-confirmed by reading the change: it is about what the bootcamp says happens when the screenshot helper finds no local server answering, and names no SDK method, attribute, flag, error code or server tool. No absence claim is made, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** implemented directly (Phase 5a): two sentences of shipped text and one existing enforcer to extend.
- **Summary:** no capture site now says a server that did not answer loses every image.
  - **Module 3b.** The capture step said a port nothing is listening on "exits 2 and loses every image for this module". It now says the capture is re-run against the standalone snapshot (`--html`), as `module-completion.md` → "Capturing visualization screenshots" states (INV-471), and that what is lost is the live Search / Probe results, which cannot be re-taken after teardown.
  - **`module-completion.md`.** The exit-2 bullet opened with "nothing was captured: skip screenshots", which its own fourth-reason sub-bullet contradicts. It now skips for the first three reasons and says the fourth has its own response. The fourth-reason bullet is unchanged.
  - **Tests.** `NoCaptureSiteLosesEveryImageToADeadServer` scans every `.md` under `source/` and fails on a sentence pairing a server-not-answering phrase (nothing is listening, did not answer, not answering, wrong / dead port) with a total-loss phrase (lose / loses / lost every image or screenshot, all images, every screenshot). It guards its own patterns against the #147 wording and checks the module 3b sentence cites INV-471, `--html` and Search / Probe. `test_the_exit_two_heading_does_not_skip_for_every_reason` pins the heading change. All three failed against the text before the fix (negative control) and pass after it. The existing INV-471 assertions are unchanged.
  - **Not changed.** `capture_screenshots.py`; module 7 (`phase1-query-visualize.md`) and module 3b's later exit-2 paragraph, which defer to `module-completion.md` and state no loss claim; the failure message in `tests/test_module_instructions_do_not_hardcode_the_port.py`, which says a dead port "loses every screenshot" but is test text, outside `source/` and outside the issue's scope.
- **Verification:** the verdict lines of both CI legs and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **Invariant answer:** this work establishes no new invariant. The new scan enforces INV-471 together with INV-300: INV-471 already requires the `--html` re-run for a server that did not answer, so a sentence saying that case loses every image contradicts it, and INV-300 keeps the procedure stated once, in `module-completion.md`. INV-471's wording needs no change, and its `Enforced by` already names the extended test file.

## skill-scripts-cite-only-existing-specs

- **Implemented:** 2026-12-04 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #145, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `.claude/skills/dry-run/measure_label_occlusion.py`, `tests/test_skill_scripts_cite_only_existing_specs.py`, `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact). Confirmed: the change replaces one citation in a maintainer script's docstring and adds a test over `.claude/skills/**/*.py`; it states nothing about the Senzing SDK, the MCP server or entity resolution. The cited INV-298 and INV-299 are the plugin's own rules, read from `specs/INVARIANTS.md`.
- **Approach:** implemented directly (Phase 5a), following #126. The docstring's trap-1 note now ends `— INV-298, INV-299.)` and keeps the rest of its wording.
- **Summary:** `.claude/skills/dry-run/measure_label_occlusion.py` no longer names `specs/graph-capture-budget-does-not-converge-at-truth-set-density.md`, which is not in this repository's `specs/`. A new sibling of the INV-470 guard scans every `.py` under `.claude/skills/` line by line, docstrings and comments included, and fails naming file and line on any `specs/<name>.md` absent from the local `specs/`.
  - **Assumption, where the issue and the tree differ:** the issue puts the other non-local `specs/` paths out of scope because they resolve in the archive. Three more archive slugs sit in `.claude/skills/` scripts (`coverage_reports.py`, `widened_scope.py`, `transcript_lint.py`) and one placeholder (`foo.md`, in a `--help` example in `feedback_ledger.py`); a guard that failed on them would be red on the fixed tree. They are listed in the test's `ARCHIVED` map, pinned to their file, and a stale entry fails the test. Citing them differently is left to a later issue.
- **Verification:** the new test fails 2 of 8 tests against the pre-change script (restored by stash) and passes after. The verdict lines of both CI legs and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because no workflow file changed.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365).

- **DEFERRED INVARIANT (resolved INV-475, registered by the maintainer 2026-12-05).** No maintainer script under `.claude/skills/` cites a `specs/<name>.md` that is absent from this repository's `specs/`. The rule already shipping, quoted:
    - ⛔ **A script under `.claude/skills/` MAY name a `specs/<name>.md` only if the file exists here, or is listed in the guard's `ARCHIVED` map (#145).** — in `tests/test_skill_scripts_cite_only_existing_specs.py` — **cite INV-NNN**

  **Every site a citation must reach:** the docstring of `tests/test_skill_scripts_cite_only_existing_specs.py`, and the docstring of `tests/test_scripts_cite_no_specs_path.py`, its sibling for `source/scripts/`.

  **Why it is not an existing invariant:** INV-470 bars a `specs/` path from a string literal in `source/scripts/*.py`, because a bootcamper has no `specs/` folder; it exempts docstrings and comments and does not reach `.claude/skills/`. The maintainer-tool rule is the opposite shape: the reader has `specs/`, and the fault is a citation that resolves to nothing. The maintainer may prefer to register it as a note under INV-470.

  The drafted wording:

  **INV-NNN** — A `.py` file under `.claude/skills/` MUST NOT name a `specs/<name>.md` path, in a docstring, comment or string literal, unless that file exists under this repository's `specs/` or the guard lists it as an archive citation or a placeholder. A citation to a record that is not here cites the invariant or ledger entry instead. Enforced by `tests/test_skill_scripts_cite_only_existing_specs.py`, which reads the scripts as text and the local `specs/` only; it **cannot** see a path assembled at run time, a spec named without the `specs/` prefix, or scripts outside `.claude/skills/`. (Source: `skill-scripts-cite-only-existing-specs`, GitHub issue #145.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## the-test-suite-states-and-enforces-its-minimum-python

- **Implemented:** 2026-12-05 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #146, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `README.md`, `tests/test_000_python_version.py` (new), `.github/workflows/test-suite.yaml`, `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-05, server `sz-mcp-coworker` 1.48.2, tool called: `get_capabilities`. Re-confirmed by reading the change: it states the Python version the maintainer commands need, adds a discovery-time guard and a README pin under `tests/`, and adds a Python axis to the CI matrix; it names no SDK method, attribute, flag, error code or server tool. No absence claim is made, so no `owner-checked:` is owed. Nothing goes upstream.
- **Approach:** implemented directly (Phase 5a), as the issue specified it. The run was attended: #146 was blocked by the 2026-12-04 unattended run because its workflow change makes `lint-workflows` run, which cannot run locally; the maintainer accepts that gap at Gate 2.
- **Summary:** the everyday commands need Python 3.11 or newer, and the suite now says so instead of failing 74 tests with `AttributeError: … 'enterContext'` on the macOS `/usr/bin/python3` (3.9).
  - **The README.** "Everyday commands" now reads "They need Python 3.11 or newer." instead of "They need only Python 3."
  - **The guard.** `tests/test_000_python_version.py` sorts first, so `unittest discover` imports it first. On a Python older than `MIN_PYTHON = (3, 11)` it writes one line to stderr, naming the minimum, the running version and `sys.executable`, and calls `os._exit(2)`. `sys.exit` would be caught by the loader's bare `except:` and the run would go on. The guard runs before every import but `os` and `sys`, and the file parses as Python 3.7 (a test checks with `ast.parse(..., feature_version=(3, 7))`), so an old interpreter shows the message, not a `SyntaxError`.
  - **The pin.** A test reads the README's "Everyday commands" section (heading to next `## ` heading outside a code fence) and fails unless every `Python X.Y or newer` it states equals `MIN_PYTHON`, or if it states none. The phrase is matched across line wraps through `_wrapped_text.collapsed_blocks` (INV-346).
  - **CI.** A test checks that the `python:` matrix axis includes `MIN_PYTHON` and that `setup-python` uses it. `test-suite.yaml` adds `python: ["3.11", "3.12"]` to the matrix, so four jobs run, and each job's name shows its Python version: `tests (Python 3.11, fpdf2 present)` and so on. The fpdf2 present/absent steps are unchanged. `main` has no branch protection, so the renamed jobs break no required check.
  - **Not changed, as the issue scoped it:** `tools.bootcamp_build` (it runs on 3.9.6 today), direct module runs that bypass discovery, and `source/`.
- **Verification:** on the real Python 3.9.6, `python3 -m unittest discover -s tests` printed `The test suite needs Python 3.11 or newer, but this is Python 3.9 (/Library/Developer/CommandLineTools/usr/bin/python3).` and exited 2. The README pin finds no version in the README before this change, so it would fail there, and finds `(3, 11)` after. The verdict lines of both CI legs on 3.12 and of `citations.py verify` (run after this entry was written) are in the PR. Not run locally: the 3.11 jobs (no 3.11 interpreter on this machine) and `lint-workflows` (a remote reusable workflow); both run on the PR.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365).

- **DEFERRED INVARIANT (resolved INV-476, registered by the maintainer 2026-12-05).** The test suite states and enforces its minimum Python. The rule already shipping, quoted:
    - ⛔ **The test suite MUST stop before running any test on a Python older than `MIN_PYTHON`, and `README.md`'s "Everyday commands" MUST state that same version (#146).** — in `tests/test_000_python_version.py` — **cite INV-NNN**

  **Every site a citation must reach:** the docstring of `tests/test_000_python_version.py`; the comment above the `python:` matrix axis in `.github/workflows/test-suite.yaml`.

  **Why it is not an existing invariant:** INV-108 says how the suite runs (`python3 -m unittest discover -s tests`, stdlib only) and names no interpreter version. INV-305 fixes the fpdf2 axis of the CI matrix and says nothing about the Python axis. INV-433 states the Python requirement on each assistant's install page, which is the bootcamper's side, not the maintainer suite's. The maintainer may prefer to register the CI half as a note under INV-305.

  The drafted wording:

  **INV-NNN** — The test suite's minimum Python is `MIN_PYTHON` in `tests/test_000_python_version.py`. Run through `python3 -m unittest discover -s tests` on an older interpreter, the suite MUST stop before running any test, with one message naming the minimum, the running version and the interpreter, and exit status 2. `README.md`'s "Everyday commands" MUST state that same version, and CI MUST run the suite on that version as well as the newer one it pins. Enforced by `tests/test_000_python_version.py`, which runs its guard under a faked `sys.version_info` pins the README's stated version, and checks that the CI matrix's `python:` axis includes `MIN_PYTHON`; it **cannot** see a run that bypasses discovery (`python3 -m unittest tests.test_x`), and it reads the workflow as text, so it cannot establish that the jobs run or pass. (Source: `the-test-suite-states-and-enforces-its-minimum-python`, GitHub issue #146.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## invariant-review-2026-12-05

- **Commit:** uncommitted
- **Date:** 2026-12-05 (**Not a spec**: a dated record of one `/review-invariants` session. A review record mints ids and adds citations; it establishes no invariant of its own. Every invariant registered here was established by the earlier implementation named in its Source.)
- **Registered (2 ids):**
  - INV-475, from `skill-scripts-cite-only-existing-specs` (#145). Registered as drafted; a "why not a note under INV-470" sentence carries the block's rejected-citation reasoning. Cited at the rule in `tests/test_skill_scripts_cite_only_existing_specs.py`, which cites it back, and in the docstring of its sibling `tests/test_scripts_cite_no_specs_path.py`.
  - INV-476, from `the-test-suite-states-and-enforces-its-minimum-python` (#146). Registered as drafted, the three conditions kept in one invariant because they state one fact, the suite's floor; the maintainer chose this over splitting the CI half into a note under INV-305. Cited at the rule in `tests/test_000_python_version.py`, which cites it back, and in the comment above the `python:` matrix axis in `.github/workflows/test-suite.yaml`.
- **Amendments applied:** none.
- **Held:** none this session. The four blocks held earlier stay held, their revisit conditions unmet.
- **Remaining:** pending 0.
- **Test changes this session forced:** `tests/test_invariant_enforcer_citations.py` `EXPECTED_PAIRS` 415 → 417, re-derived by the extractor at each step. No assertion was changed.
- **Verification:** `citations.py verify` clean at 474 invariants; `coverage_reports.py shipped` lists neither new id; `python3 -m unittest discover -s tests` on Python 3.12 with an empty `HOME`, fpdf2 absent: `Ran 10604 tests` / `OK (skipped=192)`; `tools.bootcamp_build check` OK. The system `python3` here is 3.9, which INV-476's guard now stops by design.
- **Not committed:** the session left every change in the working tree (INV-310).

## github-copilot-page-says-how-to-reduce-approval-prompts

- **Implemented:** 2026-12-07 (**Not a spec** — a dated record of one issue-driven run, GitHub issue #154, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `hosts/copilot/fragments/site-tips.html` (new tip `approval-prompts`), `hosts/copilot/host.json` (new `options.approval_tip_sources`), `tests/test_copilot_approval_prompts_tip.py` (new), `tests/test_kiro_approval_prompts_tip.py` (its "no other assistant" check now skips Copilot), `specs/IMPLEMENTED.md`. Nothing in `source/` changed, no other assistant's files changed, and `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), server `sz-mcp-coworker` 1.48.6 (Senzing "current"), 2026-12-07, `get_capabilities`. Re-confirmed, not assumed: the tip states Copilot CLI options, not Senzing's, and names no Senzing tool or fact. No absence claim is made about the server, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Copilot documentation check:** `copilot help permissions` was run locally (read-only) on 2026-12-07, GitHub Copilot CLI 1.0.112. It says the CLI asks before it runs shell commands, edits files, uses paths or URLs outside what is allowed, or calls MCP tools; that file access is limited to the working directory and the system temp directory and `--add-dir` adds a directory; that the approval answer "Yes, and don't ask again for <command> in this repo (or in this directory)" is saved in `~/.copilot/permissions-config.json`; that `--allow-all` and `--yolo` equal `--allow-all-tools --allow-all-paths --allow-all-urls`; and that in autopilot and `-p` runs a tool permission request that would prompt is denied. It states no Windows path. Nothing contradicted the spec.
- **Approach:** implemented directly (Phase 5a), following the Kiro tip and its `approval_tip_sources` record (#108, INV-465) and the update-uninstall tip (INV-444).
- **Summary:** testing the Copilot plugin from `dist/`, the CLI asked for approval on every read of the bootcamp's rules files (they live in the plugin directory, outside the project), and `copilot -p` denied them, so the bootcamp could not start. The Copilot install page said nothing about approvals.
  - **The tip.** The Copilot tips fragment gains an "Approval prompts" tip (id `approval-prompts`), between "Model" and "Update or uninstall". It says it covers the Copilot CLI only; what the CLI asks about and that the rules files are outside the project; `--add-dir <plugin directory>`; "Yes, and don't ask again" and `~/.copilot/permissions-config.json`; `--allow-all` / `--yolo` with what they equal, named as the blunt option and not as the recommended one; that `copilot -p` denies what no rule allows; that the options are optional, set before you start and not asked for by the bootcamp; that they come from the CLI's own help and this page has not verified them in an interactive run; and `copilot help permissions` for everything else. Paragraphs, not a list, as in the Kiro tip.
  - **The record.** `options.approval_tip_sources` has `linux`, `macos` and `windows` entries, each `documented`, dated 2026-12-07, naming `copilot help permissions` and the CLI version and saying no recorded run in `hosts/copilot/checks.json` observed these options. The `windows` entry says the help states no Windows path. The build does not emit it. No run was added to `hosts/copilot/checks.json`: none happened.
  - **Kept.** The Model tip's sentence is unchanged. No onboarding pointer, nothing in `source/`, no other assistant's page.
  - **Tests.** `tests/test_copilot_approval_prompts_tip.py`, 11 tests, stdlib only, patterned on the Kiro test: the fragment (one tip, heading, each required phrase), the built page (id once), every assistant but Copilot and Kiro (no such tip), the record (three platforms, keys, status, date, help command and CLI version, no-run sentence, a matching run for `observed`, the Windows sentence) and the built package (no record). Negative controls for each. **The Kiro test changed:** its check that no other assistant carries the tip now also skips Copilot, since the issue gives Copilot its own tip; Kiro's other assertions are untouched.
  - ⚠️ **What the guard cannot establish:** that the Copilot CLI still has these options under these names, or that they reduce the prompts. Only a run on Copilot recorded in `hosts/copilot/checks.json` would show that, and none was made.
- **Verification:** both CI legs on Python 3.11 and 3.12 (empty `HOME` outside `/tmp`, fpdf2 present and absent), `tools.bootcamp_build check` and `citations.py verify` (run after this entry was written); their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow and no workflow file changed. Not run on a real assistant.
- **Invariant answer:** ships one new rule set and changes one invariant already in force, so it queues a `DEFERRED INVARIANT` block and a `PROPOSED AMENDMENT` block for `/review-invariants` (INV-365). Nothing was registered here.
- **PROPOSED AMENDMENT to INV-465 — applied 2026-12-07 by the maintainer.**
    - ⛔ **No other assistant's tips fragment carries an `approval-prompts` tip.** — in `tests/test_kiro_approval_prompts_tip.py`

  INV-465 says only Kiro's page may carry an `approval-prompts` tip, "because the settings are Kiro's". Issue #154 gives the Copilot page its own tip of that id, about the Copilot CLI's options, so the sentence is false as written, and the Kiro test's check had to skip Copilot to stay green. The rest of INV-465 is about the Kiro tip and the Kiro record and is unchanged.

  **INV-465** — (Amended 2026-12-07, #154 and #155: the Copilot tips fragment carries its own `approval-prompts` tip, about the Copilot CLI's options and the GitHub Copilot app's settings, so the sentence "No other assistant's tips fragment may carry an `approval-prompts` tip" reads: no assistant's tips fragment other than Kiro's and Copilot's may carry one. Copilot's tip is held by INV-477.) *(Amended by the maintainer at review before it was applied: the drafted text named the Copilot tip's rules as a queued `DEFERRED INVARIANT`, registered as INV-477 in the same review, and covered the CLI only.)*
  *(The id above is real, since INV-465 exists. Where the deferral below needs one, it is written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.)*
- **DEFERRED INVARIANT — superseded by `github-copilot-page-says-how-the-app-asks-for-approval` (#155), registered as INV-477 by the maintainer 2026-12-07.** The Copilot install page says which Copilot CLI options reduce approval prompts, from the CLI's own help, with the check recorded per platform. The rules already shipping, quoted:
    - ⛔ **The Copilot tips fragment holds exactly one tip with the id `approval-prompts`, headed "Approval prompts".** — in `tests/test_copilot_approval_prompts_tip.py` — **cite INV-NNN**
    - ⛔ **The tip points to `copilot help permissions`, says its options come from the CLI's own help, and says this page has not verified them in an interactive run.** — in `tests/test_copilot_approval_prompts_tip.py` — **cite INV-NNN**
    - ⛔ **`options.approval_tip_sources` in `hosts/copilot/host.json` records the documentation check for `linux`, `macos` and `windows`.** — in `tests/test_copilot_approval_prompts_tip.py` — **cite INV-NNN**

  **Every site a citation must reach:** the three bullets above in the module docstring of `tests/test_copilot_approval_prompts_tip.py`. The tip in `hosts/copilot/fragments/site-tips.html` is reader-facing HTML and carries no invariant id. **Checked, not a site:** `hosts/copilot/host.json` is JSON and cites nothing.

  ⚠️ **Why a new id and not a note under INV-465.** INV-465 is written about Kiro's settings, its modes and its `mcp.json`; Copilot's options, help command and record are a second subject with their own sources. The maintainer may prefer a dated note under INV-465 instead; the wording below stands alone either way.

  The drafted wording:

  **INV-NNN** — The Copilot tips fragment (`hosts/copilot/fragments/site-tips.html`) MUST hold exactly one tip with the id `approval-prompts`, headed "Approval prompts". It says it covers the Copilot CLI only, and names `--add-dir <plugin directory>`, the "Yes, and don't ask again" answer saved in `~/.copilot/permissions-config.json`, `--allow-all` / `--yolo` with what they equal, and that a `copilot -p` run denies a request no rule allows; it says the options are optional and set before the bootcamp starts, and that the bootcamp does not ask for them. Every option it names MUST come from the CLI's own help, the tip MUST say so and that the page has not verified them in an interactive run, and it MUST point to `copilot help permissions`. The check MUST be recorded as `options.approval_tip_sources` in `hosts/copilot/host.json`, one entry each for `linux`, `macos` and `windows` with `status`, `source` and `date`: `documented` names `copilot help permissions` and the CLI version and claims no run, `observed` only with a matching run in `hosts/copilot/checks.json`. The record MUST NOT reach the built package. The tip changes nothing the bootcamp says in the conversation (INV-247). ⚠️ Limits: the enforcer finds the words, the pointer and the record; it **cannot** establish that the Copilot CLI still has these options or that they reduce the prompts. Enforced by `tests/test_copilot_approval_prompts_tip.py`. (Source: GitHub issue #154, 2026-12-07.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## promotion-records-its-provenance

- **Implemented:** 2026-12-07 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #153, spec revision 2)
- **Commit:** uncommitted
- **Files changed:** `tools/bootcamp_build/promote.py`, `tools/bootcamp_build/__main__.py`, `tests/_dev_repo.py` (new), `tests/test_bootcamp_build_promote.py`, `tests/test_bootcamp_build_checks.py`, `.claude/skills/propagate-to-public/SKILL.md`, `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-07, server `sz-mcp-coworker` 1.48.6, tool called: `get_capabilities`. Re-confirmed by reading the change: it records this repository's version, git tag and commit in the public repository and gates `promote --apply` on git state; it names no SDK method, attribute, flag, error code or server tool. No absence claim is made, so no `owner-checked:` is owed. Nothing goes upstream.
- **Approach:** raced (Phase 5b), two implementations judged against a rubric written before the race. Approach A won: helpers inside `promote.py` and the existing plan accounting, over B's new `provenance.py` module, on fit with the existing code and diff size. B's assertion that a single-cause refusal does not mention the other cause was folded into A's tests.
- **Summary:** a promotion now leaves a record in the public repository of the build it came from, and refuses a build that cannot be traced to one release.
  - **The file.** `promote()` takes `record=` and writes it as `PROVENANCE.json` at the public root through `_single`, which now accepts content as well as a path, so the file is added, changed or unchanged in the plan like the catalogs and root files. It holds `version` (from `source/`), `tag` (the tag at `HEAD`, preferring `<version>` or `v<version>` when several point there) and `commit` (the full `HEAD` sha), in that order, as `json.dumps(..., indent=2)` plus a trailing newline, with no timestamp, so promoting the same release again changes nothing.
  - **The gate.** `provenance_problems()` returns one reason per cause: an untagged `HEAD`, a working tree with uncommitted or untracked changes (`git status --porcelain`), or no commit at all. `promote --apply` checks it before building anything and fails with `refusing to promote: <reasons>` and exit 2, writing nothing. Without `--apply`, each reason is printed as a warning and the plan still runs.
  - **Tests.** `Provenance`, `ProvenanceProblems` and `PromoteCommand` in `tests/test_bootcamp_build_promote.py` build throwaway tagged repositories (`tests/_dev_repo.py`) and patch the CLI's `REPO_ROOT`, so no test reads this checkout's git state. Each refusal cause is tested alone, and asserts the other cause is not mentioned; a tagged clean repository is the negative control. `PromotionGate` in `tests/test_bootcamp_build_checks.py` now promotes from a tagged clean repository too, so the on-assistant gate it tests is the only one in play on an untagged CI checkout.
  - **Assumption, where the issue and the tree differ:** the issue says "dirty"; the gate also counts untracked, non-ignored files, because the build reads untracked files under `source/`. The skill says "uncommitted or untracked". Any tag at `HEAD` satisfies the gate; checking that the tag names the version is not asked for and is not done.
  - **Not changed:** the promote path mapping, `source/`, and running the promotion (#135).
- **Verification:** the verdict lines of the four CI legs (Python 3.11 and 3.12, fpdf2 present and absent) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365).

- **DEFERRED INVARIANT (resolved INV-479, registered by the maintainer 2026-12-07).** A promotion is applied only from a tagged commit with a clean working tree, and records which. The rule already shipping, quoted:
    - ⛔ **`promote --apply` enforces this: it refuses, writing nothing, when `HEAD` has no tag or the working tree has uncommitted or untracked changes, and says which.** — in `.claude/skills/propagate-to-public/SKILL.md` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ line in `.claude/skills/propagate-to-public/SKILL.md` → "How to run" step 1; the docstring of `provenance_problems` in `tools/bootcamp_build/promote.py`; the docstring of `PromoteCommand` in `tests/test_bootcamp_build_promote.py`.

  **Why it is not an existing invariant:** INV-301 makes a release move the version, changelog and tag as one operation, but says nothing about what a promotion may build from. INV-474 says a release is not done until its promotion merges; it governs when a release ends, not whether the promoted build is the tagged one. INV-304 limits what the mirror publishes, not where the build came from. The maintainer may prefer to register it as a note under INV-301.

  The drafted wording:

  **INV-NNN** — `python3 -m tools.bootcamp_build promote --apply` MUST refuse, before building or writing anything and with an error naming each cause, when this repository's `HEAD` has no tag or its working tree has uncommitted or untracked changes; without `--apply` it MUST still plan and print a warning for each cause. Every applied promotion MUST write `PROVENANCE.json` at the public root holding exactly `version`, `tag` and `commit` (the full `HEAD` sha), with no timestamp, secret or bootcamper data, and it MUST appear in the plan as added or changed like any other managed file. Enforced by `tests/test_bootcamp_build_promote.py` (`Provenance`, `ProvenanceProblems`, `PromoteCommand`), which runs the real CLI against throwaway tagged repositories; it **cannot** see whether the tag at `HEAD` names the version being built, or a promotion done by hand outside the tool. (Source: `promotion-records-its-provenance`, GitHub issue #153.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## invariant-review-2026-12-07

- **Commit:** uncommitted
- **Date:** 2026-12-07 (**Not a spec**: a dated record of one `/review-invariants` session. A review record mints ids and adds citations; it establishes no invariant of its own. Every invariant registered here was established by the earlier implementation named in its Source.)
- **Registered (3 ids):**
  - INV-477, from `github-copilot-page-says-how-the-app-asks-for-approval` (#155), registered as drafted; its "why not a note under INV-465" sentence is kept in the invariant. It replaces #154's deferral of the same rules (`github-copilot-page-says-how-to-reduce-approval-prompts`), whose header now reads `— superseded by` the #155 entry; that block was not registered. Cited at the five rule bullets of `tests/test_copilot_approval_prompts_tip.py`, which names it back in its opening paragraph.
  - INV-478, from `project-directories-exist-before-any-write` (#152), registered as drafted, with the block's rejected citations (INV-012, INV-227, INV-167) kept in the invariant. Cited at both rules in `source/skills/bootcamp-onboarding/onboarding-flow.md` (first inside each rule's bold, where `test_deferral_quotes_match_their_source.py` strips it; a first try at the end of the bold left "any file ." and failed that guard), at the "Project setup" line of `source/skills/bootcamp-onboarding/SKILL.md`, and back in the docstring of `tests/test_project_directories_exist_before_any_write.py`.
  - INV-479, from `promotion-records-its-provenance` (#153), registered as a new id rather than a note under INV-301 (the maintainer's choice), with the block's rejected citations (INV-301, INV-474, INV-304) kept in the invariant. Cited at the ⛔ line in `.claude/skills/propagate-to-public/SKILL.md`, in the docstring of `provenance_problems` in `tools/bootcamp_build/promote.py`, and back in the docstring of `PromoteCommand` in `tests/test_bootcamp_build_promote.py`.
- **Amendments applied (1):** INV-465, from #154, **amended at review** before it was applied: the drafted note named the Copilot tip's rules as a queued deferral (registered as INV-477 earlier in this session) and covered the CLI only. The applied note says the Copilot tip covers the CLI's options and the GitHub Copilot app's settings, and is held by INV-477. Its block header reads `— applied 2026-12-07 by the maintainer.`; the sentences in `tests/test_kiro_approval_prompts_tip.py` and `tests/test_copilot_approval_prompts_tip.py` that called it pending now state it as applied.
- **Held:** none this session. The four blocks held earlier stay held, their revisit conditions unmet.
- **Remaining:** pending 0.
- **Test changes this session forced:** `tests/test_invariant_enforcer_citations.py` `EXPECTED_PAIRS` 417 → 420, re-derived by the extractor at each step. `tests/test_project_directories_exist_before_any_write.py`: its negative control's search literal now carries the `(INV-478)` prefix the rule gained, so the control still finds the step. `tests/test_supersession_has_one_syntax.py`: INV-465 joins `REVIEWED_NOT_A_SUPERSESSION`, as every earlier dated amendment did, because its note carries "Amended 2026-12-07" and supersedes nothing. No assertion was changed.
- **Verification:** `citations.py verify` clean at 477 invariants; `coverage_reports.py shipped` lists none of the three new ids; `pending_invariants.py check` 0 mismatched, 0 unresolved, 0 unparsed; `tools.bootcamp_build check` OK; `python3 -m unittest discover -s tests` on Python 3.12 with an empty `HOME` outside `/tmp`, fpdf2 present: `Ran 10647 tests` / `OK (skipped=13)`. A first full run failed 2 tests (the INV-478 citation placement and INV-465's missing reviewed entry, both under "Test changes" above) and was rerun green after the fixes. Each of the four registration commits was also checked alone: citations clean and the citation, quote, index and amendment guards green.
- **Not committed:** the session left every change in the working tree (INV-310).

## module-7-counts-a-relationship-total-once

- **Implemented:** 2026-12-09 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #165, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `source/skills/module-07-query-visualize-discover/phase2-discover.md`, `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`, `tests/test_module7_relationship_total.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** still reproduces, 2026-12-09, server `sz-mcp-coworker` 1.48.6, tools called: `get_capabilities`, `search_docs('RELATED_ENTITIES relationship reported from both entities perspective SON_OF FATHER_OF')`. Senzing's published guidance still reports one disclosed relationship from each entity's side ("From the child entity's perspective the relationship to the parent is then reported as `(SON_OF:FATHER_OF)` … and from the parent's perspective it is `(FATHER_OF:SON_OF)`"), so a sum over every entity's `RELATED_ENTITIES` counts it twice. That a discovered relationship also appears on both sides stays observation-only (the reported run), so the shipped text says a relationship "can" appear on each side. No absence claim is made, so no `owner-checked:` is owed. Nothing goes upstream.
- **Approach:** direct (Phase 5a), a straightforward text change.
- **Summary:** every total number of relationships Module 7 reports is counted one way, stated once.
  - **The rule.** Step 4a in `phase2-discover.md` gains a paragraph under the anchor `relationship-total`: a total number of relationships, in the console output, the Module 7 recap section or `docs/bootcamp_data_discoveries.md`, counts each unordered pair of entity IDs once and calls the unit "relationships", never "pairs" or "link-ends"; disclosed and discovered subtotals are counted the same way. A count per entity and the checkpoint's K (a count of entities) are not totals and do not change. It cites INV-300 as the one statement.
  - **The links.** `phase1-query-visualize.md` → "Data-discoveries deliverable (produced on every path)" and → "Module completion" (the Module 7 recap paragraphs) each link to the anchor in one sentence citing INV-300, without restating the rule. The Discover-declined path reaches the rule through the deliverable section's link.
  - **Tests.** `tests/test_module7_relationship_total.py` checks the rule's wording inside step 4a, that it is stated exactly once, and that both sections link to it and carry none of its wording. Negative controls drop the anchor, the rule, the unit or either link, and add a second copy of the rule to either section; each is reported.
  - **Not changed:** the checkpoint key `module_7_query.steps.4a.patterns_found.relationships` and its meaning, the progress-file schema, per-entity counts.
- **Verification:** the verdict lines of the four CI legs (Python 3.11 and 3.12, fpdf2 present and absent) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed. The post-merge check (a Discover run on a real assistant, recorded in `hosts/<assistant>/checks.json`) has not happened and is not recorded.
- **Invariant answer:** this work establishes no invariant. The counting rule is a step-4a instruction, not a ⛔ rule, and the maintainer decided in spec revision 1 of #165 that no new invariant is wanted: its single statement and the two pointers to it are governed by INV-300, and reading where relationships sit in the response before counting them by INV-115, both already in force. No `DEFERRED INVARIANT` or `PROPOSED AMENDMENT` block is queued.

## quality-iteration-gates-read-earlier-rounds

- **Implemented:** 2026-12-09 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #163)
- **Commit:** uncommitted
- **Files changed:** `source/scripts/quality_iteration_rounds.py` (new), `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`, `source/skills/module-06-data-processing/phaseD-validation.md`, `tests/test_quality_iteration_unchanged_rounds.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** n/a (no Senzing fact), 2026-12-09, server `sz-mcp-coworker` 1.48.6, tool called: `get_capabilities`. Re-confirmed by reading the change: it compares the bootcamp's own recorded `before` and `after` indicators in `config/bootcamp_progress.json` and changes the wording of two gates; it names no SDK method, attribute, flag, error code or server tool. No absence claim is made, so no `owner-checked:` is owed. Nothing goes upstream.
- **Approach:** raced (Phase 5b), two implementations judged against a rubric written before the race. Approach B won: a bundled read-only helper that applies the test the route states once, over A's prose-only comparison, which added record and entity counts to `before`/`after`, a change the refined issue puts out of scope.
- **Summary:** both quality-iteration gates now read their own `quality_iterations` list before asking, and stop recommending a round that changed nothing.
  - **The one statement.** "The quality-iteration route" in Module 7 step 3b gains an anchored block, `#the-unchanged-test` (INV-300): a round is unchanged when its `after` equals its `before` on every field `before` holds, by exact equality, and N counts the consecutive unchanged rounds at the end of the list. It runs `{{host.scripts_dir}}/quality_iteration_rounds.py <return_to>` (fallback `{{host.scripts_relative}}`, INV-252), which prints `unchanged <N>`, `changed` or `none`, and gives the statement ("The last N rounds didn't change your results.") and the line naming what would have to change, both before the 👉.
  - **Module 6 Phase D.** One paragraph links the block with `module_6_phase_d`. On `unchanged <N>`, option 1 loses *(recommended)* and option 2 gains it on every branch that asks (accuracy shortfall, 80–89%, <80%, UAT not established).
  - **Module 7 step 3b.** The cause check's outcome 1 links the block with `module_7_step_3b` before the Poor and Marginal questions; neither gains a marker. Module 7 now writes `after` before presenting the verdict, replacing "at step 3b's checkpoint".
  - **Assumption, where the issue and the change differ:** on an unchanged round, Module 6's "I recommend …" sentence (on the <80%, shortfall and UAT-not-established branches) is replaced by the statement and line, so the gate does not recommend iterating in prose while marking "Move forward" *(recommended)*. The pinned questions' wording is unchanged.
  - **Not changed:** the record's shape, the questions' options, the uncapped return (INV-284), and Module 5 Step 7b.
- **Verification:** the verdict lines of the CI mirror (both test-suite legs, fpdf2 present and absent) and of `citations.py verify` (run after this entry was written) are in the PR. `lint-workflows` was not run locally, because it is a remote reusable workflow and no workflow file changed.
- **Invariant answer:** this work ships one new rule and queues it for `/review-invariants` (INV-365). Nothing was registered here.

- **DEFERRED INVARIANT (resolved INV-480, registered by the maintainer 2026-12-10).** A quality-iteration gate never recommends repeating a round that changed nothing. The rules already shipping, quoted:
    - ⛔ **On `unchanged <N>`, its statement and line take the place of the branch's "I recommend …" sentence where it has one, before the 👉** — in `source/skills/module-06-data-processing/phaseD-validation.md` — **cite INV-NNN**
    - ⛔ **Before either question, run [the unchanged test](#the-unchanged-test) with `module_7_step_3b`, and on `unchanged <N>` give its statement and line before the 👉.** — in `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md` — **cite INV-NNN**
    - ⛔ **(INV-284) The test changes what a gate recommends, never what it offers:** — in `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md` — **cite INV-NNN**

  **Every site a citation must reach:** the "After a round that changed nothing." paragraph in `source/skills/module-06-data-processing/phaseD-validation.md`; the `#the-unchanged-test` block and the cause check's outcome 1 in `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md`; the module docstring of `source/scripts/quality_iteration_rounds.py`; the module docstring of `tests/test_quality_iteration_unchanged_rounds.py`.

  **Why it is not an existing invariant:** INV-284 requires a gate to ask rather than state a recommendation and offer only moving on, and allows the return with no cap; it says nothing about what a gate recommends after a round that changed nothing. INV-300 is why the test is stated once, not the rule itself. The maintainer may prefer a dated note under INV-284.

  The drafted wording:

  **INV-NNN** — Never recommend repeating a quality-iteration round that changed nothing. Before either quality-iteration gate (Module 6 Phase D's iterate-vs-proceed gate and its UAT-not-established question; Module 7 step 3b's Poor and Marginal questions) is asked, the gate MUST read its own `quality_iterations` list with the bundled `quality_iteration_rounds.py`, applying the unchanged test stated once in "The quality-iteration route" (`#the-unchanged-test`): a round is unchanged when its `after` equals its `before` on every field `before` holds, by exact equality, and N counts the consecutive unchanged rounds at the end of the list. When the latest round is unchanged, the gate MUST say so as a statement before the 👉 and name what would have to change. Module 6 MUST move *(recommended)* from "Iterate now" to "Move forward" on every branch that asks, and Module 7 MUST add no marker. With no earlier round, a changed latest round, or a latest entry with no `after`, each gate reads as it does without the test. Module 7 MUST write `after` before presenting the verdict. The route is still offered with no cap (INV-284), and each question keeps its neutral lead and numbered options (INV-051/INV-056). Enforced by `tests/test_quality_iteration_unchanged_rounds.py`, which tests the helper's verdicts and the text at every site, with negative controls (INV-265); it **cannot** see whether a guide actually runs the helper or reads its line correctly in a live session. (Source: `quality-iteration-gates-read-earlier-rounds`, GitHub issue #163.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## postgres-container-is-checked-from-the-host-before-engine-work

- **Implemented:** 2026-12-09 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #164, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `source/scripts/docker_lifecycle.py` (the `db-check` subcommand, `DB_CHECK_POINTER`, `resume_summary()` wording), `source/scripts/module_start_apparatus.py` (`database_check_reminder()`), `source/skills/module-02-sdk-setup/SKILL.md` (the anchored check and its verdict table, replacing Option 1's "On a later resume" paragraph; item 2's recording sentence; item 3's link; the `SENZ1001` clause), `source/skills/bootcamp-onboarding/ground-rules.md`, `source/skills/bootcamp-onboarding/SKILL.md`, the Error Handling of `module-03-system-verification`, `module-03b-truthset-visualization`, `module-05-data-quality-mapping`, `module-06-data-processing` and `module-07-query-visualize-discover`, `tests/test_database_reachability_check.py` (new), `specs/IMPLEMENTED.md`. `specs/INVARIANTS.md` is unchanged.
- **MCP re-check:** still reproduces, server `sz-mcp-coworker` 1.48.6 (Senzing "current"), 2026-12-09, tools called: `get_capabilities`, `explain_error_code(error_code='SENZ1001')`. It returned "EAS_ERR_CRITICAL_DATABASE_ERROR: Critical Database Error '{0}'", common causes "Database connection failure, Database schema mismatch, Database permission issues", and first resolution step "Verify database is running and accessible", as the issue said. The Colima port-forward behavior is not a Senzing fact; it is recorded as an observation (Colima on macOS, 2026-12-09). No absence claim is made about the server, so no `owner-checked:` is owed. Nothing is upstream-bound.
- **Approach:** raced (Phase 5b), two implementations judged against a rubric written before the race. B won: a read-only `db-check` that prints one verdict, and one verdict table the guide acts on, over A's bare `port-open` probe, which could not unit-test the stopped and runtime-missing cases.
- **Summary:** the recorded PostgreSQL container was checked only from inside the container (`pg_isready` through `exec`) and only at creation, so an unforwarded Colima port and a container stopped by INV-101's session-end stop both reached engine work and failed there (`SENZ1001`).
  - **The helper.** `docker_lifecycle.py db-check` finds the last `docker_containers` entry named `bootcamp-postgres` or `bootcamp-postgres-*` (no `runtime` means `docker`, no `host_port` means `5432`), and prints one line, `<verdict> container=<name> runtime=<rt> host_port=<port>[ hint=colima]`, exit 0. Verdicts: `no-container`, `runtime-down`, `missing`, `stopped`, `bad-record`, `state-unknown` (Apple `container`, which has no verified `ps`, with the port closed), `running-port-closed` (`hint=colima` only when the runtime is `docker` and `docker context show` prints exactly `colima`) and `running-reachable`. The host-port probe is `socket.create_connection` to `127.0.0.1:<host_port>` (INV-052). Its only container commands are `ps`, `docker context show` and `container system status`; it never starts, stops, removes or runs a container (INV-349).
  - **The guide.** `module-02-sdk-setup/SKILL.md#database-reachability-check` states once what the guide does per verdict: on `stopped` (and `state-unknown`) it restarts the recorded container with `<pg-runtime> start` without asking, says so in one line, waits up to 60 seconds with item 3's ready check, runs `db-check` again, and says a running visualization server may need restarting; `runtime-down` goes to INV-463's probe; `running-port-closed` is reported as a port the runtime does not forward, never as a database that is down, and only with `hint=colima` and after a yes does the guide run the Lima `ssh -L` forward; `missing` and `bad-record` are said and asked. The old "On a later resume, restart the recorded container" paragraph is folded into the `stopped` row with its port-in-use rule.
  - **Links (INV-300).** After creation (item 3), module start (`ground-rules.md` and `module_start_apparatus.reminder()`, clause (4) only when a PostgreSQL entry is recorded), resume (`bootcamp-onboarding/SKILL.md` and `resume_summary()`, which share `DB_CHECK_POINTER` and no longer say "Offer to restart"), and the `SENZ1001` clause of the Error Handling in Modules 2, 3, 3b, 5, 6 and 7.
  - **Where the change departs from the issue:** the issue has the subcommand start the container and print `restarted` and `not-ready`; INV-349 lets the helper issue only read-only queries, so the guide runs the start and the wait, and the verdict list differs (`ok` → `running-reachable`, `port-not-forwarded` → `running-port-closed`). The proposed amendment below lets the maintainer keep or change that. Modules 1 and 4 make no engine call and get no `SENZ1001` link. The pinned sentence in `tests/test_hook_statements_hold_on_every_assistant.py` ("so the SessionEnd hook stops it on exit and SessionStart offers to restart it") sits on its `RETIRED` list of sentences that must never return, so it was left there; the shipped sentence it guards changed.
  - **Tests.** `tests/test_database_reachability_check.py`, 31 tests, stdlib only: each verdict with `which`, `subprocess` and `socket.create_connection` mocked (stopped, port closed, port open, runtime missing included), the Colima hint on the default profile only, the defaults, the last entry winning, a read-only-commands guard with a negative control, the CLI line, a real loopback listener, the hook text, the statement, every link, and mutants with a link removed or a verdict restated.
  - ⚠️ **What the guard cannot establish:** that a live guide runs the check at each site, restarts without asking, or waits for a yes before the forward; nor that the forward fixes a real Colima VM.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify` (run after this entry was written); their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow and no workflow file changed. Not run on a real assistant.
- **Invariant answer:** ships one new rule and touches one invariant already in force, so it queues a `DEFERRED INVARIANT` block and a `PROPOSED AMENDMENT` block for `/review-invariants` (INV-365). Nothing was registered here.
- **PROPOSED AMENDMENT to INV-349 — applied 2026-12-10 by the maintainer.**
    - ⛔ **Never remove, stop, start or reuse a container that this project's `docker_containers` does not record.** — in `source/skills/module-02-sdk-setup/SKILL.md`

  INV-349 says "the helper issues no container command but the read-only `ps` probe". `db-check` also reads `docker context show` (for the Colima hint) and Apple `container`'s `container system status` (whether its service answers), both read-only, so the sentence is narrower than what ships. This change keeps INV-349's point as is: the helper starts nothing, and the restart a `stopped` verdict calls for is run by the guide. If the maintainer would rather the helper start the recorded container itself (the issue's wording), that is a different amendment and a code change; it is not made here.

  **INV-349** — (Amended 2026-12-09, #164: the helper's read-only container commands are `ps`, `docker context show` and `container system status`, the last two read by `db-check`. It still never starts, stops, removes or runs a container: the restart its `stopped` verdict calls for is run by the guide on the recorded container, never by the helper.)
  *(The id above is real, since INV-349 exists. Where the deferral below needs one, it is written as NNN deliberately; for the next free one, read it off `INVARIANTS.md`.)*
- **DEFERRED INVARIANT (resolved INV-481, registered by the maintainer 2026-12-10).** Before engine work on SDK setup's recorded PostgreSQL container, the guide checks it from the host with one read-only helper and acts on its verdict as one anchored statement says. The rules already shipping, quoted:
    - ⛔ **(INV-349) The helper only reads.** — in `source/skills/module-02-sdk-setup/SKILL.md` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ line and the "The database reachability check" paragraph in `source/skills/module-02-sdk-setup/SKILL.md`; the `db-check` section comment and `db_check()` docstring in `source/scripts/docker_lifecycle.py`; `database_check_reminder()` in `source/scripts/module_start_apparatus.py`; the "The database before engine work" bullet in `source/skills/bootcamp-onboarding/ground-rules.md`; and the module docstring of `tests/test_database_reachability_check.py`. **Checked, not a site:** the `SENZ1001` clauses and the resume link point at the anchor and carry no rule of their own.

  **Why it is not an existing invariant:** INV-101 records and stops containers; INV-195 dispatches on the recorded runtime; INV-349 names containers and keeps the helper read-only; INV-463 finds and starts a runtime before anything is recorded. None says the recorded database must be checked from the host before engine work, that a stopped one is restarted without asking, or how an unforwarded port is told apart from a down database; #164 happened with all four satisfied.

  The drafted wording:

  **INV-NNN** — Before engine work on SDK setup's recorded PostgreSQL container (Option 1), the guide MUST run `docker_lifecycle.py db-check` and act on its verdict as stated once in `module-02-sdk-setup/SKILL.md#database-reachability-check`: after Step 7's ready check when the container is created or restarted, at every module start before the first engine call, on resume, and when an engine call fails with `SENZ1001` while that container is recorded. Every such site MUST link the statement and restate none of it (INV-300). `db-check` MUST issue only read-only container queries (`ps`, `docker context show`, `container system status`) and one standard-library TCP connect to `127.0.0.1:<host_port>`, and MUST NOT start, stop, remove or run a container (INV-349). On `stopped` the guide MUST restart the recorded container with `<pg-runtime> start <pg-container>` without asking, say so in one line, wait a bounded time with `pg_isready -U senzing`, and never `run` a fresh one; a start that fails because the port is in use MUST be said and asked. `running-port-closed` MUST be reported as a port the runtime does not forward, never as a database that is down; the only fix the guide may run for it is `ssh -F ~/.colima/_lima/colima/ssh.config -f -N -L 127.0.0.1:<port>:127.0.0.1:<port> lima-colima`, only with `hint=colima` (Colima's default profile) and only after the Bootcamper's yes; on any other runtime or profile the guide names the problem and asks. `runtime-down` MUST go to INV-463's probe. INV-101's session-end stop stands, and no container is created with `--restart`. Enforced by `tests/test_database_reachability_check.py`, which mocks every runtime call and **cannot** establish that a live guide runs the check at each site, restarts without asking or waits for the yes, nor what a real Colima VM does. (Source: `postgres-container-is-checked-from-the-host-before-engine-work`, GitHub issue #164.)
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id — read it off `INVARIANTS.md` rather than trusting a number written here.)*

## copilot-stop-hook-is-off-and-the-adapter-waits-for-a-settled-turn

- **Implemented:** 2026-12-09 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #161, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `hosts/copilot/host.json` (`"stop": null`), `hosts/_shared/hook_adapter.py` (`tool_requests()`; `final_message()` accepts only a newest message without `toolRequests`; `canonical_transcript()` writes `tool_use` blocks), `source/hooks/fallbacks/stop-nudge.md` (Copilot leaves both marker lists), `hosts/copilot/checks.json` (the real run), `tests/test_hook_adapter.py`, `tests/test_host_payloads.py`, `tests/test_partial_shipping_has_a_reason.py`, `tests/test_hooks_under_a_legacy_code_page.py` (a package that registers no stop hook runs nothing on one, and at least one package must still hold a stop)
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-09: the change is hook plumbing and a host mapping, and asserts nothing about Senzing.
- **Approach:** direct (Phase 5a). The complexity test pointed at a race (`host.json` is configuration); the maintainer approved implementing directly at Gate 1, since the spec fixes the design to the line.
- **Summary:** on GitHub Copilot the stop hook's block reason reached the chat as a user turn, after turns that had already ended on a 👉 question.
  - **The race.** Copilot's `agentStop` payload has no `last_assistant_message`, so the adapter read `events.jsonl`, and `final_message()` returned the first non-empty text after the last prompt, often an interim note whose `toolRequests` showed the turn was still running. It now returns only the newest `assistant.message`, and only when that message asks for no tool; `assistant.turn_end` is not consulted, because one follows a tool-requesting message once its tool has run. `canonical_transcript()` writes each `toolRequests` entry as a `tool_use` block, so `stop-nudge.py`'s own unsettled-turn check sees it.
  - **The display.** Copilot shows a stop block as a user turn, so `hosts/copilot/host.json` maps `stop` to null and the package registers no `agentStop`. INV-450's marker lists in `source/hooks/fallbacks/stop-nudge.md` drop `copilot`, so its package carries the "nothing does this" wording. The spec put hand edits to shared hook text out of scope on the belief that the build derives that wording alone; it derives it from these lists, which the INV-450 tests hold equal to the mappings, so the list edit is the one shared-text change.
  - **Tests.** Replays of an interim message with `toolRequests` followed by `assistant.turn_end` (None), of a newest message without them (returned), and of the `tool_use` blocks; the real `stop-nudge.py` behind the adapter as a process stays silent on the interim message, with a negative control that a settled reply without 👉 still blocks. Three of these fail on the old adapter. `test_host_payloads` excuses a captured event only when the profile maps its canonical event to an explicit null, with a control that only `agentStop` is excused; `test_partial_shipping_has_a_reason`'s event-name control uses `userPromptSubmitted` in place of `agentStop`.
  - **The real run.** Copilot CLI 1.0.112, `copilot --plugin-dir` on the built package, "Start the bootcamp": a multi-step turn (19 tool executions), 30 hook runs, none for `agentStop`, no nudge text; recorded in `hosts/copilot/checks.json`. Replaying the fixed `final_message()` on that log cut after its interim message returned None.
  - ⚠️ **What the guard cannot establish:** the reports came from the GitHub Copilot app; the run was in the CLI.
- **Verification:** `tools.bootcamp_build check`, both CI legs on Python 3.11 and 3.12 (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no new invariant. It changes how one already in force is met on one assistant, so it queues a `PROPOSED AMENDMENT` to INV-054 for `/review-invariants` (INV-365). Nothing was registered here.
- **PROPOSED AMENDMENT to INV-054 — applied 2026-12-10 by the maintainer.**
    - ⛔ **A message is the turn's final one only when it is the newest ``assistant.message`` since the last ``user.message`` and asks for no tool (#161).** — in `hosts/_shared/hook_adapter.py`

  INV-054 makes the hook silent whenever the final text is not decisive, and its 2026-11-06 note makes a `last_assistant_message` string decisive by itself. On Copilot that string is filled in by the adapter, not the assistant, so the note let an interim message through as decisive. The amendment says what the adapter may hand over as final, and records that an assistant which shows a stop block to the Bootcamper does not register the hook.

  **INV-054** — (Amended 2026-12-09, #161: where the adapter supplies `last_assistant_message` from an `event-data` transcript, it MUST supply only the newest `assistant.message` since the last `user.message`, and only when that message carries no `toolRequests`; otherwise it supplies nothing, and the hook stays silent. An assistant that shows a stop hook's block reason to the Bootcamper as a user turn (GitHub Copilot) MUST NOT register the hook: its mapping sets `stop` to null. Enforced by `tests/test_hook_adapter.py` and `tests/test_host_payloads.py`.)
  *(The id above is real, since INV-054 exists, so no id is written as NNN deliberately here; for any new one, read it off `INVARIANTS.md`.)*

## step-7-lists-every-container-runtime-and-helps-install-a-missing-one

- **Implemented:** 2026-12-09 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #162, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `source/skills/module-02-sdk-setup/SKILL.md` (the probe's rule 1, its `sudo` rule, rule 3 and item 5; the new install table anchored `installing-a-container-runtime`; Step 7's PostgreSQL question and its answer handling), `tests/test_container_runtime_probe_is_shared.py`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-09: runtime detection and installation are the bootcamp's own logic, and the change asserts nothing about Senzing.
- **Approach:** direct (Phase 5a), approved at Gate 1: one file of shared text and its guard, on #110's existing probe.
- **Summary:** Step 7's PostgreSQL question offered a single "In a container" option naming only the runtime the probe chose, and dropped it when nothing answered, so a Bootcamper on an Apple-silicon Mac with Docker running never learned that Podman or Apple `container` were options.
  - **The question.** One numbered line per runtime that runs on the platform (Docker, Podman, and Apple `container` on Apple silicon only), each with its state: running, installed but stopped (startable or not), or not installed. The probe's rule 3 choice is listed first and marked recommended; with nothing usable, none is. The local, existing-server and SQLite options follow and continue the numbering. "Option 1" to "Option 4" still name the setup sections; the answer handling has a numbered entry per reply (INV-284), answers 2 and 3 pointing to answer 1, with the off-Apple-silicon renumbering stated. Outside Step 7, #110's sentence "The guide never runs `sudo` and never installs a container runtime." still ships word for word, scoped to the SDK container's offer and Step 2, so the resolved #110 block's quote stays true.
  - **Installing.** One table next to the probe, a row per runtime and platform (INV-300). Only the macOS `brew` rows are guide-run, after a yes. Every Linux row, Apple's `.pkg`, and both Windows `winget` rows are handed off: Docker Desktop's installer asks for admin elevation, and Podman's may (the maintainer's Gate 1 answer). Every command is marked unverified. After any install the guide probes again; a declined, failed or unfinished install re-asks the question with every state refreshed.
  - **The closed list** gains `podman machine init`, run on the install's yes before a first `podman machine start`. The PostgreSQL container records its own runtime when it differs from the SDK container's (INV-195).
  - **Where the change departs from the issue:** the spec has `winget` installs guide-run on Windows as needing no admin rights; the Docker Desktop and Podman installers can ask for elevation, so both rows are handed off. The spec asks for a `DEFERRED INVARIANT` block; this changes INV-463, already in force, so it is a `PROPOSED AMENDMENT`, the shape `/review-invariants` takes for that.
  - **Tests.** `tests/test_container_runtime_probe_is_shared.py` pins the six-line question (three container lines, only the first recommended, the other three options after them), the states, the install table's seven rows and who runs each (no guide-run row may name `sudo`, `winget`, a `.pkg` or elevation), that no install command is restated outside the table, and the handling (install link, own runtime, re-ask refreshed). New negative controls: a single container option, a second recommended line, a guide-run `winget` row, a guide-run Linux row, a dropped row, an install command restated in Step 7, and the handling without the install link. The closed-list check now reads rule 1 only, since the table repeats the start commands.
  - ⚠️ **What the guard cannot establish:** that a live guide lists the states correctly, waits for a yes, or hands off what it must; nor that any install command works on a real host. None was run.
- **Verification:** `tools.bootcamp_build check`, both CI legs on Python 3.11 and 3.12 (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no new invariant. It changes INV-463, already in force, so it queues a `PROPOSED AMENDMENT` to INV-463 for `/review-invariants` (INV-365). Nothing was registered here.
- **PROPOSED AMENDMENT to INV-463 — applied 2026-12-10 by the maintainer.**
    - ⛔ **The guide never runs `sudo` or an installer that needs admin rights.** — in `source/skills/module-02-sdk-setup/SKILL.md`

  INV-463 says the guide "MUST NOT run `sudo` or install a container runtime", names `podman machine start` alone for Podman, has Step 7 ask again "without Option 1", and has the choice "never asked". #162 reverses #110's no-install decision for Step 7 only, so without the amendment the invariant contradicts the shipped text.

  **INV-463** — (Amended 2026-12-09, #162: in Step 7's PostgreSQL question the guide MUST list one numbered line per runtime that runs on the platform (Apple `container` on Apple silicon only), each with its state, and mark the rule-3 choice recommended rather than impose it; the SDK container's offer and Step 2 keep the original rule and never offer an absent runtime. A runtime that is not installed MAY be installed from the one table anchored `installing-a-container-runtime`: the guide MUST run only a row marked guide-run (needing no `sudo` or admin rights, today the macOS `brew` rows), only after the Bootcamper's yes, and MUST hand every other row to the Bootcamper and probe again when told it is done. `podman machine init` joins the closed list, run on the install's yes before a first `podman machine start`. A failed, declined or unfinished start or install MUST be reported in one line and the question asked again with every state refreshed, in place of "without Option 1". The guide still MUST NOT run `sudo` or an admin-rights installer. Enforced by `tests/test_container_runtime_probe_is_shared.py`.)
  *(The id above is real, since INV-463 exists, so no id is written as NNN deliberately here; for any new one, read it off `INVARIANTS.md`.)*

## invariant-review-2026-12-10

- **Commit:** uncommitted
- **Reviewed:** 2026-12-10 (**Not a spec**: a dated record of one `/review-invariants` session)
- **Registered:**
  - **INV-480**, from `quality-iteration-gates-read-earlier-rounds` (#163). Cited in Module 6 Phase D's "After a round that changed nothing." paragraph, in Module 7 step 3b (the cause check's outcome 1, the `#the-unchanged-test` heading, and its ⛔ line), in `quality_iteration_rounds.py`'s docstring, and back from `tests/test_quality_iteration_unchanged_rounds.py`.
  - **INV-481**, from `postgres-container-is-checked-from-the-host-before-engine-work` (#164). Cited in SDK setup's reachability-check paragraph and ⛔ line, `docker_lifecycle.py` (the `db-check` comment and `db_check()`), `module_start_apparatus.database_check_reminder()`, the `ground-rules.md` bullet, and back from `tests/test_database_reachability_check.py`.
- **Amendments applied** (dated notes beneath the original; nothing rewritten):
  - **INV-349** (#164): `db-check`'s read-only container commands.
  - **INV-054** (#161): what the adapter may hand over as the final message, and Copilot registering no stop hook. `tests/test_host_payloads.py` now cites INV-054 back.
  - **INV-463** (#162): Step 7 lists every runtime and may install a guide-run row after a yes.
- **Held:** none. The four blocks already held were not re-offered.
- **Remaining:** pending 0. `EXPECTED_PAIRS` re-derived by the extractor: 420 → 424.
- **Invariant answer:** a review record mints ids and adds citations; it establishes no invariant of its own.

## live-visualization-url-is-visible-text

- **Implemented:** 2026-12-11 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #172, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `source/skills/module-03b-truthset-visualization/visualization-api-reference.md` (the new `#live-url` passage in "Server lifetime"; `#teardown-url` links it), `source/skills/module-03b-truthset-visualization/phase1-visualization.md` (2.5 hand-over), `source/skills/module-07-query-visualize-discover/phase1-query-visualize.md` (step 3c hand-over), `tests/test_live_url_is_visible.py` (new), `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-11 by reading the diff: it says how the guide shows the plugin's own visualization server URL, and states nothing about Senzing, the SDK or the MCP server. Server 1.50.0 via `get_capabilities`.
- **Approach:** direct (Phase 5a), approved at Gate 1: one rule, pointers to it and a guard, the pattern #87 used on the same files.
- **Summary:** Bootcamper feedback from ChatGPT (Codex desktop), twice in one run: the guide gave the live visualization as a link labeled "Open the live app", with the address only as the link's destination, so the bootcamper could not copy it into an external browser and had to ask for it before answering the teardown question. The shipped text asked for the URL but never said how to show it.
  - **The rule.** `visualization-api-reference.md` → "Server lifetime" carries an anchored passage (`#live-url`) after step 2 of the sequence, the single statement of the rule (INV-300): whenever the guide gives a running server's address (hand-over, teardown disclosure and its "no" / "not yet" reply, a step pointing at the live app, the bootcamper asking), the complete URL goes in a code span, `http://localhost:<port>` or `http://localhost:<host_port>` on the container route (the choice `#teardown-url` states), with no trailing slash; a link is allowed only with the URL as its label, never a descriptive label; at the hand-over the guide says once that the address can be pasted into any browser. It cites INV-211 and INV-387.
  - **Pointers.** `#teardown-url` links the passage. Both modules' hand-over paragraphs link it, and each hand-over line now reads "… running at `http://localhost:<port>`. Open it in your browser, or paste that address into any browser you like …".
  - **Tests.** `tests/test_live_url_is_visible.py` (10 tests) reads `source/`, so it holds for every assistant. `contract_problems` checks the passage sits in "Server lifetime" after step 2 and carries each clause, and that `#teardown-url` links it; `handover_problems` checks each module's hand-over paragraph links the passage, the line shows the URL in a code span and the paste sentence, shows no labeled localhost link, and restates no contract-only clause. Negative controls: removing the anchor, dropping five clauses, moving the passage out of the section, unlinking it from `#teardown-url`, and, in each module, dropping the link, putting the URL behind a label, dropping the paste sentence and restating the rule are each reported.
  - ⚠️ **What the guard cannot establish:** that a live guide renders the URL as text, or how any assistant's chat displays a code span or a link. No real assistant was run.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant (INV-309). The issue scopes a new invariant out; the change applies INV-211, INV-387 and INV-300 at a new site, and the guard enforces those registered rules and states no new one. Nothing was registered here.

## rename-the-gemini-host-to-google-antigravity

- **Implemented:** 2026-12-11 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #177, spec revision 2)
- **Commit:** uncommitted
- **Files changed:** `hosts/gemini/` moved to `hosts/antigravity/` (`host.json`: `id`, `name`, `vars.product`, `vars.assistant`, `site.name`; the four fragments), `tools/bootcamp_build/neutrality.json`, the other hosts' `foreign_terms`, `source/hooks/fallbacks/` host lists, `README.md`, `docs/effort-mechanisms.md`, `docs/manual-testing.md` (new "Antigravity CLI" section), `CHANGELOG.md` (unreleased entry), `.claude/CLAUDE.md`, `.claude/skills/feedback-to-issues/` and `.claude/skills/propagate-to-public/SKILL.md`, eleven existing tests, `tests/test_retired_host_name_stays_retired.py` (new), `specs/IMPLEMENTED.md` (this entry)
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-11 by reading the diff: it renames a plugin host id and the name a person reads for one assistant, and states nothing about Senzing, the SDK or the MCP server.
- **Approach:** raced (Phase 5b), approved at Gate 1. Approach A, a mechanical and complete rename, won over B, which derives the test host lists from the registry but drops `gemini` from the `RETIRED` pattern in `tests/test_bootcamp_build_site.py`. Comment 3 on the issue has the table.
- **Summary:** The Gemini package is now built under the host id `antigravity` and called "Google Antigravity" wherever a person reads it. "Gemini" stays only for the model family (`model_capable`, a model id in a test) and for Gemini CLI as Antigravity's predecessor. The built output and the site have no `gemini` path, and `hub.senzing.com/bootcamp/gemini/` stops existing at the next promotion, with no redirect. `CHANGELOG.md`'s unreleased entry says so. `tests/test_retired_host_name_stays_retired.py` (3 tests) fails on a `gemini` host id or path and on any mention outside an allow-list of the model family, Gemini CLI history and the retired plugin-URL pattern.
  - Nothing under `specs/` changed except this entry. Historical "Gemini" text there is #181.
  - **Where the change departs from the issue:** none. The issue's revision 2 scopes `specs/` out, which is what ran.
  - ⚠️ **What the guard cannot establish:** that the Antigravity CLI behaves as the new manual-testing section says. No real assistant was run and `hosts/antigravity/checks.json` records none.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** ships no new invariant of its own, but touches one rule that has no id, so it queues a `DEFERRED INVARIANT` block for `/review-invariants` (INV-365). No registered invariant's rule wording names the old host, so no `PROPOSED AMENDMENT` is needed. Nothing was registered here.
- **DEFERRED INVARIANT (resolved INV-483, registered by the maintainer 2026-12-14).** A report from one assistant is not evidence a defect is limited to that assistant, so `feedback-to-issues` labels an issue `assistant:<id>` only when it affects that one assistant. This change only renames the label `assistant:gemini` to `assistant:antigravity` in the rule's list; the rule's wording is unchanged. The rule already shipping, quoted:
    - `assistant:antigravity`) only when it affects that one assistant. ⛔ **A report from one assistant is not evidence the defect is limited to it: most are not.** — in `.claude/skills/feedback-to-issues/SKILL.md` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ line in "Step 6" of `.claude/skills/feedback-to-issues/SKILL.md` (the label list ends `assistant:antigravity`).

  **Why it is not an existing invariant:** no registered invariant says a single-assistant report is not evidence of a single-assistant defect, or that the `assistant:<id>` label is reserved for a defect that affects that one assistant. The host-neutrality rules govern text in `source/`, not how this maintainer skill labels issues.

  The drafted wording:

  **INV-NNN** — When `feedback-to-issues` triages a report from one assistant, it MUST NOT take the report as evidence that the defect is limited to that assistant: it labels the issue `assistant:<id>` only when the defect affects that one assistant, and defaults to "every assistant" when the source is a shared file.
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id and read it off `INVARIANTS.md` rather than trusting a number written here.)*

## rewrite-gemini-in-historical-specs-text

On 2026-12-14 "Gemini" (the product and its host id) was renamed to "Antigravity" in earlier entries, paths included.

- **Implemented:** 2026-12-14 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #181, part of #176, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `specs/IMPLEMENTED.md` (38 lines in earlier entries, and this entry)
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-14 by reading the diff: it renames an assistant in the ledger's history and states nothing about Senzing, the SDK or the MCP server. Server `sz-mcp-coworker` 1.51.0 via `get_capabilities`.
- **Summary:** Earlier entries call the assistant "Antigravity" where they called the product or its host "Gemini": the prose (for example "the Copilot, Antigravity and Kiro packages"), the paths (`hosts/gemini/…` → `hosts/antigravity/…`, and `hosts/{copilot,kiro,chatgpt,antigravity}/host.json`), and the ledger copies of INV-452's and INV-453's drafted wording. Every rewritten path names a file that exists after #177. Edited lines carry no marker of their own; git history holds the exact edits.
  - **What still says "Gemini" under `specs/`, and why:**
    - `antigravity-ide-and-app-support` (#178), three lines: `~/.gemini/config/`, `~/.gemini/config/hooks.json` and `~/.gemini/config/plugins/` are Antigravity's own configuration folder, so renaming them would make the record false.
    - `rename-the-gemini-host-to-google-antigravity` (#177), the whole entry: it records the rename itself (`hosts/gemini/` moved to `hosts/antigravity/`, the label `assistant:gemini` renamed), so it is left as written, by the maintainer's decision at Gate 1.
    - `specs/INVARIANTS.md`, INV-452 and INV-453: the file is append-only, so the "Observed" notes keep "Gemini" and the amendments below append a dated note beneath each.
  - **Where the change departs from the issue:** the first acceptance criterion lists only model-family and Gemini CLI mentions as allowed to remain. The three categories above were added at Gate 1: the configuration folder is a real path, the #177 entry is the rename's own record, and `INVARIANTS.md` cannot lose text through `/review-invariants`.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant (INV-309). The change renames an assistant in historical text and ships no new durable guarantee or enforcing test. It queues one `PROPOSED AMENDMENT` each for INV-452 and INV-453, whose "Observed" notes name the old product. Nothing was registered here.
- **PROPOSED AMENDMENT to INV-452 — applied 2026-12-14 by the maintainer.**
    - ⛔ **Shared text names no hook event, and the Markdown of a built package names a hook event only when the event is in that assistant's own mapping.** — in `tests/test_hook_statements_hold_on_every_assistant.py`

  INV-452's "Observed" note names "the Copilot and Gemini mappings" and "the Kiro and Gemini mappings". Since #177 that assistant's mapping lives in `hosts/antigravity/host.json`, and a reader looking for a Gemini mapping finds none. The rule itself is unchanged.

  **INV-452** — (Amended 2026-12-14, #181: "Gemini" in the Observed note names the assistant now called Google Antigravity, whose mapping is in `hosts/antigravity/host.json`; the rule is unchanged.)
  *(The id above is real, since INV-452 exists, so no id is written as NNN deliberately here; for any new one, read it off `INVARIANTS.md`.)*
- **PROPOSED AMENDMENT to INV-453 — applied 2026-12-14 by the maintainer.**
    - ⛔ **A bundled script that reports the bootcamp's version reads `bootcamp_version` from the `bootcamp_host.json` beside it before any manifest.** — in `tests/test_scripts_report_the_built_version.py`

  INV-453's "Observed" note names "the Copilot, ChatGPT, Gemini and Kiro packages". Since #177 that package is built under the host id `antigravity`, and no Gemini package exists. The rule itself is unchanged.

  **INV-453** — (Amended 2026-12-14, #181: "Gemini" in the Observed note names the assistant now called Google Antigravity, whose package is built under the host id `antigravity`; the rule is unchanged.)
  *(The id above is real, since INV-453 exists, so no id is written as NNN deliberately here; for any new one, read it off `INVARIANTS.md`.)*

## invariant-review-2026-12-14

- **Commit:** uncommitted
- **Reviewed:** 2026-12-14 (**Not a spec**: a dated record of one `/review-invariants` session)
- **Registered:**
  - **INV-482**, from `antigravity-ide-and-app-from-one-package` (#178). Cited at the last sentence of `hosts/antigravity/fragments/hooks-setup.md`, and back from `tests/test_antigravity_serves_every_interface_from_one_package.py`. Not cited in the `id="antigravity-hooks"` paragraph of `hosts/antigravity/fragments/site-install.html`, which the block named: no install-page fragment cites an invariant, and that text is published on the site as written. The enforcer's page check still holds the rule there.
  - **INV-483**, from `rename-the-gemini-host-to-google-antigravity` (#177). Cited at the ⛔ line in Step 6 of `.claude/skills/feedback-to-issues/SKILL.md`. Filed under *The development record itself*, since it binds a maintainer skill. No test enforces it, and the invariant says so.
- **Amendments applied** (dated notes beneath the original; nothing rewritten):
  - **INV-452** (#181): "Gemini" in the Observed note names Google Antigravity.
  - **INV-453** (#181): "Gemini" in the Observed note names Google Antigravity.
- **Held:** none. The four blocks already held were not re-offered.
- **Remaining:** pending 0. `EXPECTED_PAIRS` re-derived by the extractor: 424 → 425.
- **Invariant answer:** a review record mints ids and adds citations; it establishes no invariant of its own.

## antigravity-app-section-matches-the-app

- **Implemented:** 2026-12-14 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #186, part of #185, spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `docs/manual-testing.md`, `hosts/antigravity/fragments/site-tips.html`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-14 by reading the diff: it names buttons and sidebar entries in the Antigravity App and states nothing about Senzing, the SDK or the MCP server. Server `sz-mcp-coworker` 1.51.0 via `get_capabilities`.
- **Summary:** The Antigravity App section of the manual-testing guide and the public install page named a **Customizations** > **Installed** view the App does not have; both now say **Plugins** > **Installed**, as the maintainer's 2026-12-14 run showed. The guide's workspace step now reads: click **New Conversation**, then choose `~/tmp/test-antigravity-app-${TEST_NUMBER}` under **Select Project**. The *Unverified* note now records that the App lists the plugin and runs its hooks (2026-12-14 runs, #185) and keeps unverified that the bootcamp has been run end to end in the App and what the App's uninstall action does. The install page still says the App's uninstall action is not verified.
  - **Not changed:** `hosts/antigravity/checks.json` (the 2026-12-14 runs did not complete the bootcamp, so nothing is recorded), the hook command fix (#185) and the CLI and IDE sections.
  - **Tests:** no test pins the old wording (`grep` of `tests/` for "Customizations", "Installed", "New Conversation" and "Select Project" finds no assertion on it), so none changed.
- **Verification:** `grep -rn "Customizations" docs/manual-testing.md hosts/antigravity` finds nothing; `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant (INV-309). The change corrects documentation wording to match the App and ships no new durable guarantee or enforcing test.

## antigravity-adapter-reads-the-single-tool-call

- **Implemented:** 2026-12-15 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #189, part of #185, its spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `hosts/_shared/hook_adapter.py`, `tests/test_hook_adapter.py`, `tests/test_host_payloads.py`, `tests/fixtures/host-payloads/antigravity-app-2.41.1.jsonl`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-15 by reading the diff: it changes how the hook adapter reads an assistant's payload and states nothing about Senzing, the SDK or the MCP server.
- **Summary:** The Antigravity App 2.41.1 sends one tool call as a single `toolCall` object (`name`, `args`, `id`), found by the #188 probe run. `raw_tool_calls()` knew only the `toolCalls` list and top-level name/argument pairs, so it found no tool in any App payload, and every App tool call passed the bootcamp's `PreToolUse` and `PostToolUse` hooks unchecked: on Antigravity the write gate was silently off. It now reads a single `toolCall` (or `tool_call`) object as a one-entry list; every other shape is unchanged.
  - **The fixture is reconstructed**, not the raw capture: the capture log was deleted after #188's findings were posted, so `antigravity-app-2.41.1.jsonl` holds the five payloads of one `read_file` turn as they were printed whole during the run, with identifiers and paths replaced. The probe recorded no `write_file` call, so the write tests put `write_file` arguments (`TargetFile`, `CodeContent`, already in the adapter's key lists) in the captured `toolCall` envelope.
  - **Tests:** `ToolCallShapes` gains the `toolCall` shape; the new `AntigravityApp` class in `tests/test_host_payloads.py` runs the built Antigravity adapter from its package folder, as the App does, and asserts a write outside the project is denied with the gate's message, a write inside it is allowed, and every captured payload is allowed. Three of them fail on the old adapter.
  - **Not changed:** the hook command in `hosts/antigravity/host.json` (#188 showed it launches correctly), `write-gate.py`'s rules, `hosts/antigravity/checks.json` (no real App run of the fix yet).
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** queues a `DEFERRED INVARIANT` block for `/review-invariants` (INV-309, INV-365). Nothing was registered here.
- **DEFERRED INVARIANT (resolved INV-484, registered by the maintainer 2026-12-16).** The adapter must recognize the tool call in every payload shape a real assistant has been seen to send, pinned by a captured fixture. The rule already shipping, quoted:
    - The App sends one tool call as a single ``toolCall`` object, not the ``toolCalls`` list the — in `tests/test_host_payloads.py` — **cite INV-NNN**

  **Every site a citation must reach:** the `AntigravityApp` class docstring in `tests/test_host_payloads.py`, and the module docstring of `tests/test_host_payloads.py`.

  **Why it is not an existing invariant:** INV-446 governs which tools a hook's matcher names and INV-454 the adapter's output under any stream encoding; neither says the adapter must find the tool call in a real assistant's payload. Its absence let the write gate go silently off on Antigravity with the whole suite green.

  The drafted wording:

  **INV-NNN** — For every assistant whose hooks go through the hook adapter, `raw_tool_calls()` in `hosts/_shared/hook_adapter.py` MUST find the tool call in each payload shape that assistant has been recorded sending, and each recorded shape MUST be pinned by a fixture under `tests/fixtures/host-payloads/` with a test that a gated write in it reaches the gate. A shape taken from documentation alone is not recorded. Observed (#188, #189, 2026-12-15): the Antigravity App 2.41.1 sends a single `toolCall` object, which the adapter did not read, so every App tool call passed the write gate unchecked. Enforced by `tests/test_host_payloads.py`; it **cannot** establish what shape a later version of an assistant sends.
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id and read it off `INVARIANTS.md` rather than trusting a number written here.)*

## graduation-offers-fpdf2-before-the-recap-render

- **Implemented:** 2026-12-16 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #193, its spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `source/skills/graduation/SKILL.md`, `tests/test_graduation_offers_fpdf2_before_render.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-16 by reading the diff: it changes when graduation offers the `fpdf2` install and how it reads the recap generator's `renderer:` field, and states nothing about Senzing, the SDK or the MCP server.
- **Summary:** A bootcamper reached graduation without `fpdf2`, was never asked to install it, and got the plain stdlib recap PDF (`embedded 0 of 16 images`). Step 1b said "offer to install it" as prose, with no 👉 question, no ⛔ rule and nothing after the render that noticed the fallback ran. Step 1b now:
  - **Checks both interpreters.** `fpdf2` counts as available when `python3` imports it, or when `data/temp/recap-venv/` exists and its Python does (POSIX and Windows paths). The render uses whichever imports it, and an earlier install is never offered again.
  - **Gates the first render.** When neither imports `fpdf2`, a ⛔ rule ends the turn on a pinned 👉 install question before the generator runs, asked once per graduation (INV-006). The question names the cover page, table of contents, color-coded sections and screenshots, and the project-local venv (INV-066).
  - **Reads the `renderer:` field after every render.** On `renderer: stdlib` the guide says the plainer renderer ran and what the PDF lacks, and adds that the screenshots are missing only when the recap references images. If the offer was never made, it is made once then. After a decline or a failed install it is a statement, never a second question. If `fpdf2` is available but the render still fell back, no offer is made: the guide reads stderr, re-renders when the wrong interpreter ran, and otherwise reports the cause in one line.
  - **Reads `embedded 0 of M` correctly.** Under `renderer: stdlib` it means the fallback ran, not that an image path is wrong.
  - Step 1c's "the interpreter Step 1b used" now names the venv's Python when Step 1b rendered with it, rather than only when Step 1b created it.
  - **Not changed:** `source/scripts/generate_recap_pdf.py` (its `renderer:` field and stderr lines are the signals), the stdlib fallback (INV-048), and the Piper voice offer that shares the venv.
- **Tests:** `tests/test_graduation_offers_fpdf2_before_render.py` reads `source/`, so it holds for every assistant. It pins the availability check, the gate and its place before the first generator command, the question's content, the post-render cases, the success-line reading, and graceful degradation. It also checks that every generator output Step 1b quotes is one the generator prints, and it has ten negative controls (INV-265). It cannot observe a live guide following the gate.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** queues a `DEFERRED INVARIANT` block for `/review-invariants` (INV-309, INV-365). Nothing was registered here.
- **DEFERRED INVARIANT (resolved INV-485, registered by the maintainer 2026-12-16).** Graduation must never produce the plain recap PDF without the bootcamper having been asked, and must say so when the plain renderer ran. The rules already shipping, quoted:
    - ⛔ **When neither imports `fpdf2`, ask before the first render.** — in `source/skills/graduation/SKILL.md` — **cite INV-NNN**
    - ⛔ **Read which renderer ran (required after every render).** … ⛔ On `renderer: stdlib`, never hand the PDF over in silence — in `source/skills/graduation/SKILL.md` — **cite INV-NNN**

  **Every site a citation must reach:** the two ⛔ lines above in `source/skills/graduation/SKILL.md` Step 1b, and the module docstring of `tests/test_graduation_offers_fpdf2_before_render.py`.

  **Why it is not an existing invariant:** INV-048 requires the recap PDF always to exist and look professional, and INV-066 governs how a package is installed and that a failed install degrades to the stdlib renderer. Neither says the bootcamper must be asked before the plain renderer is used, or told afterwards that it ran. INV-006 limits the offer to one asking but does not require it. Without the rule, Step 1b's offer was prose that a guide skipped, and the plain keepsake was handed over in silence.

  The drafted wording:

  **INV-NNN** — Graduation Step 1b MUST NOT render the recap PDF with the stdlib fallback unless the Bootcamper was asked first. When neither `python3` nor the existing `data/temp/recap-venv/` Python imports `fpdf2`, Step 1b MUST end the turn on one pinned 👉 install question before the first render, asked once per graduation (INV-006). After every render it MUST read the `renderer:` field of the generator's `PDF generated:` line. On `renderer: stdlib` it MUST tell the Bootcamper that the plainer renderer ran and what the PDF lacks, and that the screenshots are missing when the recap references images. It makes the install offer then only if the offer was never made, and makes no offer when `fpdf2` is importable but the designed render failed. A decline or a failed install still renders the stdlib PDF (INV-048, INV-066). Observed (#193, 2026-12-15): a guide skipped the prose offer and handed over a plain PDF with `embedded 0 of 16 images`. Enforced by `tests/test_graduation_offers_fpdf2_before_render.py`; it **cannot** observe whether a live guide asks the question or reads the line.
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id and read it off `INVARIANTS.md` rather than trusting a number written here.)*

## command-skills-name-their-invoke-phrase

- **Implemented:** 2026-12-16 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #191, its spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `tools/bootcamp_build/emit.py`, `tools/bootcamp_build/validate.py`, `tests/test_command_skills_name_their_invoke_phrase.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-16 by reading the diff: it changes the descriptions the build gives command-skills, and states nothing about Senzing, the SDK or the MCP server.
- **Summary:** In the Antigravity App, the documented `start the bootcamp` started nothing, while `/bootcamp-onboarding start the bootcamp` worked. A host whose package carries no commands gets each command as a skill, and picks a skill by matching what the bootcamper typed against descriptions; a command's description says what it does, not what the bootcamper types. The issue's **trigger-phrase** fix is applied:
  - `_commands_as_skills` now ends each command-skill's description with `Use when the user says <phrase>.`, where the phrase is the host's own `invoke_*` value for that command (`"Start the bootcamp"`, `"Bootcamp feedback"`, `"Make a note"`, `"Graduate"`, `"Back up the bootcamp"`). It applies to every host that ships commands as skills: Copilot, Kiro, ChatGPT and Antigravity.
  - The description is written back single-quoted, so a colon or quote in it stays one YAML value. A host without the `invoke_*` value, or a command without a one-line description, stops the build.
  - `validate.frontmatter` and the new code share one unquoting function, `unquote_yaml_scalar`.
  - **Not changed:** `source/` (it stays host-neutral), the Claude package (it ships real commands, and their descriptions are the source's), and the commands' bodies.
  - **Not done here:** the issue's reproduction in the Antigravity App and the real-run records in `hosts/antigravity/checks.json`. Neither the App nor its CLI is on the machine that did this work, so the maintainer runs them on the current build and this branch's build before merge.
- **Tests:** `tests/test_command_skills_name_their_invoke_phrase.py` builds every host. It checks that each command-skill description in a package without commands ends with that host's phrase, that the Claude package's command descriptions equal the source's, and that every phrase is plain rather than a slash command. It has four negative controls: a skill missing the phrase, a missing skill, a quote-and-colon round trip, and a command with no description. It cannot establish that an assistant picks the skill when the phrase is typed.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** queues a `DEFERRED INVARIANT` block for `/review-invariants` (INV-309, INV-365). Nothing was registered here.
- **DEFERRED INVARIANT (resolved INV-486, registered by the maintainer 2026-12-16).** A command that a host ships as a skill must name, in its description, the phrase that host tells the bootcamper to type. The rule already shipping, quoted:
    - ⛔ **Each command-skill's description ends with the host's own `invoke_*` phrase for that command.** — in `tests/test_command_skills_name_their_invoke_phrase.py` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ line above in the module docstring of `tests/test_command_skills_name_their_invoke_phrase.py`, and the docstring of `_with_trigger_phrase` in `tools/bootcamp_build/emit.py`.

  **Why it is not an existing invariant:** INV-483 governs how `feedback-to-issues` labels a report from one assistant, and the invariants on host profiles govern what the install pages tell the bootcamper to type. None of them requires the package to make that phrase reach the skill. Without the rule, the install page promised a phrase that the Antigravity App matched to no skill.

  The drafted wording:

  **INV-NNN** — On every host whose package carries no commands, each command shipped as a skill MUST end its description with `Use when the user says <phrase>.`, where `<phrase>` is that host's `invoke_*` value for the command, added by the build so `source/` stays host-neutral. A host that ships real commands keeps the source descriptions unchanged. Observed (#191, 2026-12-15): in the Antigravity App the documented `start the bootcamp` ran no skill, because the `start-bootcamp` skill's description named no phrase. Enforced by `tests/test_command_skills_name_their_invoke_phrase.py`; it **cannot** establish that an assistant picks the skill when the phrase is typed.
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id and read it off `INVARIANTS.md` rather than trusting a number written here.)*

## steps-dialect-hides-hook-context

- **Implemented:** 2026-12-16 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #192, its spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `hosts/_shared/hook_adapter.py`, `tests/test_hook_adapter.py`, `tests/test_hooks_under_a_legacy_code_page.py`, `hosts/antigravity/checks.json` (new), `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-16 by reading the diff: it changes the JSON shape the hook adapter writes for Antigravity, and states nothing about Senzing, the SDK or the MCP server.
- **Summary:** In the Antigravity App, the checkpoint hook's private note to the guide ("Do not mention this file to the bootcamper…") was shown to the bootcamper. The `steps` dialect wrote every hook's context as `{"injectSteps": [{"userMessage": …}]}`, which the App shows in the chat.
  - **Probe first** (Antigravity App 2.41.1, 2026-12-16, run by the maintainer in the installed plugin folder, results on #192): a `userMessage` step was shown and read; a `systemMessage` step without `metadata` was hidden and read, with no panic and no dropped output; the Stop hook's `continue` reason and the PreToolUse `deny` reason were both hidden and read.
  - **Change:** the `steps` branch of `write_result` now writes context as `{"injectSteps": [{"systemMessage": {"systemMessage": …}}]}`, without `metadata` (the forum-reported panic). The `continue` and `deny` outputs are unchanged, as the probe showed them hidden; a deny or a held stop still comes before context, and empty context is still `{}`.
  - **Not changed:** the other dialects (`canonical`, `flat`, `text`), other assistants, the hook scripts and their wording.
  - **Real run:** the maintainer ran this branch's build (commit 8450b7a) in the Antigravity App 2.41.1 on 2026-12-16. `checkpoint-tick.py` fired once Bootcamp preparation recorded the first module and created `docs/progress/recap_checkpoint.md`, and nothing from its note showed in the chat. Recorded in `hosts/antigravity/checks.json` (scope `first-turn`: the run stopped there).
- **Tests:** `tests/test_hook_adapter.py` pins the new `steps` context shape, and asserts for four context-giving events that the output has no `userMessage` and no `metadata`; a second test pins that a deny or a held stop wins over context. With the old line restored, five assertions fail. `tests/test_hooks_under_a_legacy_code_page.py` reads context from the new shape. Neither can establish what the App shows.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** queues a `DEFERRED INVARIANT` block for `/review-invariants` (INV-309, INV-365), as the maintainer chose at Gate 1. Nothing was registered here.
- **DEFERRED INVARIANT (resolved INV-487, registered by the maintainer 2026-12-16).** What a hook says to the assistant must never be shown to the bootcamper. The rule already shipping, quoted:
    - **# ⛔ Hook context goes in a systemMessage step, never a userMessage step** — in `hosts/_shared/hook_adapter.py` — **cite INV-NNN**
    - ⛔ **Context goes in a systemMessage step without metadata, never a userMessage step.** — in `tests/test_hook_adapter.py` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ comment in the `steps` branch of `write_result` in `hosts/_shared/hook_adapter.py`, and the docstring of `test_the_steps_dialect_never_shows_context_to_the_bootcamper` in `tests/test_hook_adapter.py`.

  **Why it is not an existing invariant:** INV-054's 2026-12-09 amendment (#161) covers one output on one assistant: a stop hook's block reason shown as a user turn on GitHub Copilot. INV-454 governs the adapter's bytes under any stream encoding. Neither says that hook context, on any assistant, must reach the model by a route the bootcamper does not see.

  The drafted wording:

  **INV-NNN** — In the hook adapter's `steps` dialect (`hosts/_shared/hook_adapter.py`, used by Google Antigravity), hook context MUST be written as a `systemMessage` step without `metadata`, never a `userMessage` step, so that text meant for the guide reaches the model and is not shown to the Bootcamper. A Stop `continue` reason and a `deny` reason keep their own shapes. Observed (#192, 2026-12-16): the Antigravity App 2.41.1 shows a `userMessage` step in the chat and hides a `systemMessage` step without `metadata`, a Stop `continue` reason and a `deny` reason; the model reads all four. Enforced by `tests/test_hook_adapter.py`; it **cannot** establish what a later App version shows, and it says nothing about the other dialects. Not INV-054's #161 note, which covers a stop hook's block reason on GitHub Copilot, and not INV-454, which governs the adapter's bytes under any stream encoding.

  **Amended at review 2026-12-16 by the maintainer:** narrowed from every adapter-routed assistant to the `steps` dialect, because only the Antigravity App has been probed, and the enforcer named.
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id and read it off `INVARIANTS.md` rather than trusting a number written here.)*

## invariant-review-2026-12-16

- **Commit:** uncommitted
- **Reviewed:** 2026-12-16 (**Not a spec**: a dated record of one `/review-invariants` session)
- **Registered:**
  - **INV-484**, from `antigravity-adapter-reads-the-single-tool-call` (#189). Cited at the `toolCall` line of `raw_tool_calls()` in `hosts/_shared/hook_adapter.py`, and back from the module and `AntigravityApp` docstrings of `tests/test_host_payloads.py`. Filed under *Platform, shell, encoding and file placement*, beside INV-446 and INV-454.
  - **INV-485**, from `graduation-offers-fpdf2-before-the-recap-render` (#193). Cited inside the bold of both ⛔ rules in `source/skills/graduation/SKILL.md` Step 1b, and back from the module docstring of `tests/test_graduation_offers_fpdf2_before_render.py`, whose anchors on those two rules were updated to the cited text. Filed under *Questions, gates and bootcamper-facing conversation*.
  - **INV-486**, from `command-skills-name-their-invoke-phrase` (#191). Cited at the ⛔ line of `tests/test_command_skills_name_their_invoke_phrase.py`, whose "awaiting the maintainer's verdict" sentence now says it is registered, and at the docstring of `_with_trigger_phrase` in `tools/bootcamp_build/emit.py`. Filed under *Platform, shell, encoding and file placement*.
  - **INV-487**, from `steps-dialect-hides-hook-context` (#192), **amended before registering**: the draft bound every adapter-routed assistant, and only the Antigravity App had been probed, so it was narrowed to the `steps` dialect and its enforcer named. Cited at the ⛔ comment in the `steps` branch of `write_result` in `hosts/_shared/hook_adapter.py`, and back from `test_the_steps_dialect_never_shows_context_to_the_bootcamper` in `tests/test_hook_adapter.py`. Filed under *Platform, shell, encoding and file placement*.
- **Amendments applied:** none.
- **Held:** none. The four blocks already held were not re-offered.
- **Remaining:** pending 0. `EXPECTED_PAIRS` re-derived by the extractor: 425 → 429.
- **Invariant answer:** a review record mints ids and adds citations; it establishes no invariant of its own.

## one-install-outline-and-one-effort-step

- **Implemented:** 2026-12-17 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #204, its spec revision 1)
- **Commit:** uncommitted
- **Files changed:** `site/_install.html`, `tests/test_model_docs_name_no_switch.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-17 by reading the diff: it renames a heading on the install pages, adds a maintainer comment describing how the assistant fragments lay out their steps, and changes the test of what an install page may say about an effort. It states nothing about Senzing, the SDK or the MCP server.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY).
- **Summary:** Groundwork for #197, #198, #200, #202 and #203, which rewrite each assistant's install steps to one look and four of which set a reasoning effort.
  - **Heading.** The `#install` section of `site/_install.html` is headed **Install and start the bootcamp** (was "Install the bootcamp and start it"). The `id="install"` anchor is unchanged, so the hero's "Get started" link and old links still land on it. No test pinned the old text.
  - **Outline.** An HTML comment beside the install include point states the six-step outline every install fragment's main (app) path follows, with its lead phrases, and the shared conventions (the `step__alt` version note, `substeps` lists, `cmd` blocks, UI labels in `strong`, pane and dialog names in `em`). It names no assistant and holds no build directive or token. Nothing enforces the outline; it is guidance for the five per-assistant issues.
  - **Effort.** `tests/test_model_docs_name_no_switch.py` now lets an install fragment name one effort level in a step that reads "Choose the effort <level>" (level in `strong`), with every such step on a page naming the same level. Any other mention is still reported: a lead phrase ("select the model and effort:"), a sentence, the `--effort` flag, `/effort` or a change at a module start. The class is renamed `AnInstallPageNamesAtMostOneEffortInAStep`. The docstring keeps #13's sentence "No install page mentions an effort." word for word, with #204's step as its one exception, so the resolved INV-429 block's quote stays true.
  - **Not changed:** any assistant's fragment (none names an effort today), the #4 mid-bootcamp-switch checks, the INV-428 model checks and the Claude CLI command check, which still rejects `--effort`.
- **Tests:** new `effort_problems()`, held to the five real pages. Positive control: the ChatGPT page with an added "Choose the effort Medium" step passes the effort, model and switch checks, and passes with the same level named twice in different case. Negative controls on the real ChatGPT page: a second, different level; the step plus "Switch mid-session with /effort high" (reported by both the switch check and `effort_problems`); "At the start of each module, choose the effort High" (both); the step with the model spelled out in place of `{{host.model_capable}}` (still reported by `model_problems`). The six #13 removed lines and the ChatGPT lead-phrase and Claude-flag controls are kept, and the last two are now also checked against `effort_problems`.
  - ⚠️ **What the guard cannot establish:** that a named level exists in the assistant, or a level named without the word "effort". It does not read `site/_install.html`, and it does not check the outline.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no new invariant. It changes INV-429, already in force, so it queues a `PROPOSED AMENDMENT` to INV-429 for `/review-invariants` (INV-309, INV-365). Nothing was registered here. Until the maintainer applies it, the test is looser than INV-429's registered text; no page names an effort today, so every shipped page still meets the registered text.
- **PROPOSED AMENDMENT to INV-429 — applied 2026-12-17 by the maintainer.**
    - ⛔ **An install page names at most one effort level, and only in a step that sets it before the bootcamp starts.** — in `tests/test_model_docs_name_no_switch.py`

  INV-429 says an install page MUST NOT mention a reasoning effort at all: "no step that sets one". #197, #198, #200, #202 and #203 ask four of the five pages to set an effort in their session step, so without the amendment each of those issues breaks a registered invariant, and the test as now shipped is looser than the rule it cites. The amendment keeps everything else INV-429 forbids, and says how a page that names an effort squares with INV-426's "MUST NOT ship anything that sets either".

  **INV-429** — (Amended 2026-12-17, #204: an assistant's install page MAY name one reasoning effort level, only in a step of its install path that the Bootcamper follows before the bootcamp starts, written "Choose the effort <level>" with the level in `<strong>`; every such step on a page MUST name the same level, and a page MAY name none, in which case the Bootcamper runs at their assistant's default. Every other mention stays forbidden: a lead phrase or sentence that names an effort, a command flag that sets one (the Claude CLI command keeps INV-428's exact form), and any change of effort during the bootcamp (#4). This squares with INV-426 as follows: INV-426's "MUST NOT ship anything that sets either" binds the bootcamp and the package each assistant installs, and both stay as they are: no file in any package sets the model or the effort, the guide never asks for or makes a change, and the "Working depth by stage" table still sets how carefully the guide works at each stage, at whatever effort is in force. The install page is not in any package: it is published at hub.senzing.com/bootcamp/, and it sets nothing itself. It tells the Bootcamper which level to pick once, in their own assistant, before the bootcamp starts, the same way it already names the model to start on, which is not a switch. Enforced by `tests/test_model_docs_name_no_switch.py` (`effort_problems`), which reads each fragment as the build renders it, removes the steps that set one level, and reports any remaining mention of the word "effort" and any second level. It **cannot** establish that a named level exists in the assistant, or recognize a level named without the word "effort", and it does not read `site/_install.html`.)
  *(The id above is real, since INV-429 exists, so no id is written as NNN deliberately here; for any new one, read it off `INVARIANTS.md`.)*

## chatgpt-install-steps-follow-the-outline

- **Implemented:** 2026-12-17 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #197, its spec revision 3)
- **Commit:** uncommitted
- **Files changed:** `hosts/chatgpt/fragments/site-install.html`, `hosts/chatgpt/host.json`, `hosts/chatgpt/fragments/site-tips.html`, `tests/test_model_docs_name_no_switch.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-17 by reading the diff: it rewrites the Codex desktop app's install steps on the ChatGPT page and names the model ChatGPT's welcome and tip recommend, and states nothing about Senzing, the SDK or the MCP server. Server `sz-mcp-coworker` 1.52.0 via `get_capabilities`.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY).
- **Summary:** The ChatGPT install section now follows #204's six-step outline: **Download and install Codex**, **Start Codex**, **Add the marketplace** (Plugins, **Add**, **+ Add a marketplace**, Source `https://github.com/Senzing/bootcamp`, **Add marketplace**), **Install the plugin** (search for **Senzing Bootcamp**, **+ Connect**, then trust the lifecycle hooks), **Start a session in an empty folder** (**New chat**, **Choose project**, **+ New project**, name, empty source folder, **Create project**, the model, the effort) and the `Start the bootcamp` chat step. The "may change with the version of Codex" note sits under the marketplace and plugin steps.
  - **Model.** `model_capable` in `hosts/chatgpt/host.json` is GPT-6.1 Terra (was GPT-5.6 Terra). The page names it only as `{{host.model_capable}}` (INV-428), so the page and the welcome follow; the model tip in `site-tips.html`, which spells the name out as the other hosts' tips do, says GPT-6.1 Terra.
  - **Effort.** The session step ends with `<li>Choose the effort <strong>Medium</strong>.</li>`, the one form INV-429 as amended by #204 allows. The app's own label for the control is not named.
  - **Kept:** the intro (the Codex desktop app, not the ChatGPT chat window), the lifecycle-hooks trust substep (now after **+ Connect**) and the `#codex-cli` note.
  - **Not changed:** `hosts/chatgpt/checks.json`. The new steps have not been run in the real Codex app; that run is the maintainer's, after merge.
- **Tests:** `tests/test_model_docs_name_no_switch.py`: the ChatGPT model pin moves to GPT-6.1 Terra (model, welcome, tip). The #204 positive control now reads the real ChatGPT page, which carries the effort step itself, and asserts the exact step is on it; the same-level-twice control adds a lowercase "medium" step. The ChatGPT lead-phrase negative control now edits **Start a session in an empty folder:** (the old "select the model:" lead is gone) and asserts the page gains exactly one mention and one problem. Every other negative control is unchanged, including the retired "GPT-5.6 Terra" pairing, which is a historical literal.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant (INV-309). The page applies INV-428 and INV-429 as amended 2026-12-17; no new durable guarantee or enforcing test ships.

## kiro-install-and-start-steps

- **Implemented:** 2026-12-17 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #198, its spec revision 3)
- **Commit:** uncommitted
- **Files changed:** `hosts/kiro/fragments/site-install.html`, `hosts/kiro/fragments/site-tips.html`, `hosts/kiro/host.json`, `tests/_model_effort.py`, `tests/test_model_docs_name_no_switch.py`, `tests/test_welcome_names_one_model_once.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-17 by reading the diff: it rewrites the Kiro IDE install steps, names Kiro's model picker setting and adjusts how the tests recognize a model name. It states nothing about Senzing, the SDK or the MCP server.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY).
- **Summary:** The Kiro page's install section walks the current Kiro IDE from download to `Start the bootcamp`, in #204's outline, with the issue's refinement adjustments.
  - **Steps.** Download and install Kiro; start Kiro; open a new Kiro project (**Open a Project**, then an empty folder), with the terminal route `mkdir` / `cd` / `kiro .` kept as the alternative and the note that it needs `kiro` on the `PATH`; install the Power through the **Kiro Settings** icon, the **Powers** panel, **Add Custom Power** and **Import power from a repository URL**, under the "may change with the version of Kiro" note; set **Select model**, **Select agent** (**Default**) and **Autopilot** in the agentic chat; enter `Start the bootcamp`, followed by the **Approve for me** note. The Power URL stays the subfolder URL with its warning that the repository root is not a Power.
  - **Model.** `model_capable` in `hosts/kiro/host.json` is **Auto** (was "Opus 5.5"). The page names it only as `{{host.model_capable}}` (INV-428); the Kiro welcome follows from the token and the model tip reads "Auto suits it well."
  - **Effort.** None: Kiro's steps set none, so the page names no effort (INV-429).
  - **Tests.** "Auto" is a prefix of "Autopilot", which the page must name, and of "Auto-Created" in the Module 2 skill, so the substring checks reported both as the model. New `mentions()` in `tests/_model_effort.py` counts a model name only as a name of its own (not inside a longer word or hyphenated term); `model_problems` and the two #4 "said once" checks use it. Every other check is unchanged.
- **Tests:** Kiro joins the pages that must name a model, the rendered-step check ("Select model to Auto .") and the literal-spelling negative controls (every token, one token). New `test_kiros_welcome_and_tip_name_auto` pins the value, the welcome and the tip. New `test_a_longer_word_that_starts_with_the_model_is_not_the_model`: a page with the token and "Autopilot" passes; controls: "Auto is best." is reported as a literal spelling, and the page with only "Autopilot" and no token is reported for the missing token and for not rendering the model.
  - ⚠️ **What the guard cannot establish:** that the Kiro IDE shows these labels, or that **Auto** is offered; the steps are unverified on a real Kiro until the maintainer's run is recorded in `hosts/kiro/checks.json` (the issue's after-merge item, not done here). A model name spelled inside a longer word or hyphenated term is no longer reported as a literal spelling.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant. INV-428 and INV-429 are kept as registered: the page takes its model from the token and names no effort. The test now reads INV-428's "spell that value as literal text" as the value standing as a name of its own; the registered text does not need to change for that.

## claude-desktop-install-steps-follow-the-common-outline

- **Implemented:** 2026-12-17 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #200, its spec revision 3)
- **Commit:** uncommitted
- **Files changed:** `hosts/claude/fragments/site-install.html`, `tests/test_model_docs_name_no_switch.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-17 by reading the diff: it rewrites the Claude Desktop install steps (the app's panes, buttons and download link) and a test's expected wording. It states nothing about Senzing, the SDK or the MCP server; the marketplace URL `https://github.com/Senzing/bootcamp` is unchanged.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY).
- **Summary:** The Claude page's **Claude Desktop** path follows #204's six-step outline, with the reported steps and the refinement's adjustments.
  - **Claude Desktop path.** 1 Download and install Claude Desktop from `https://claude.com/download` (was `claude.ai/download`). 2 Start Claude Desktop, with "If asked, install `git`" as a substep. 3 **Add the marketplace:** **</> Code**, **Plugins**, **Add** > **Add Marketplace** (Troubleshooting link `#claude-desktop-inoperative` kept), URL in the *Add marketplace* dialog box, **Sync**. 4 **Install the plugin:** search for **Senzing bootcamp**, open **Add to this computer**, and choose **Install for project (personal)** to restrict it to the project folder. 5 **Start a session in an empty folder:** **</> Code**, **New**, **Choose folder** > **Open a folder**, then the mode **auto**, the model `{{host.model_capable}}` and `<li>Choose the effort <strong>Medium</strong>.</li>`. 6 **Enter this in Claude's agentic chat:** `Start the bootcamp`, with the `/start-bootcamp` alternative kept. Steps 3, 4 and 5 carry the note "These steps may change with the version of Claude Desktop."
  - **Retired from the old path:** the *Yours* tab, **Manage plugins** via the **+** icon, choosing the folder before installing, and "Close the *Plugins* dialog", none of which the reported steps keep.
  - **Claude Code CLI path:** steps and commands unchanged (`claude --model claude-opus-5-5 --permission-mode auto`, INV-428). Only the lead phrases follow the outline: "Add the marketplace:", "Install the plugin:", "Enter this in Claude's agentic chat:". It clicks through no UI, so it takes no version note.
  - **Wording:** "Choose the Model" and "Choose the Mode" are lower-cased to match the effort step's one accepted form and the ChatGPT page.
- **Tests:** `tests/test_model_docs_name_no_switch.py` pins the rendered "Choose the model Opus 5.5 ." (was "Choose the Model"), in both checks and in the kept-wording control. The negative control that puts `--effort medium` back on the Claude CLI command now counts one mention more than the unchanged page has (the page's own effort step is one) and also asserts that the unchanged page has no effort problem; it still requires exactly one effort problem on the changed page. Every other control is unchanged. The real Claude page now exercises the allowed effort step, which until now only the ChatGPT positive control did.
  - ⚠️ **What the tests cannot establish:** that the steps match the current Claude Desktop app. No real run is recorded in `hosts/claude/checks.json`; the maintainer's run is the issue's after-merge item.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant. The page follows INV-429 as amended 2026-12-17 (one effort level, in a "Choose the effort" step) and INV-428 (the model from `{{host.model_capable}}`, the CLI command unchanged); both are already in force and already enforced by `tests/test_model_docs_name_no_switch.py`. The six-step outline stays guidance in `site/_install.html`, as #204 left it.

## landing-page-links-the-senzing-mcp-server

- **Implemented:** 2026-12-17 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #199)
- **Commit:** uncommitted
- **Files changed:** `site/index.html`, `tests/test_landing_page_links_the_mcp_server.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-17 by reading the diff: it adds a hyperlink to the server's address on the landing page and states nothing about Senzing, the SDK or what the server returns. Server `sz-mcp-coworker` 1.52.0 via `get_capabilities`.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY).
- **Summary:** On the landing page, the words **Senzing MCP server** in the "Network access to the Senzing MCP server." requirement are now a link to `https://mcp.senzing.com/`, inside the item's `<strong>`; the sentence is otherwise unchanged. The assistant pages keep their own link to `https://mcp.senzing.com/mcp`, and `dist/` is generated.
- **Tests:** new `tests/test_landing_page_links_the_mcp_server.py` builds the site and asserts the landing page carries the exact linked requirement and that the sentence after it is unchanged. Controls: the unlinked page and a page whose link points to `https://mcp.senzing.com/mcp` are each reported. ⚠️ It cannot establish that the address is reachable.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant (INV-309). A plain external link on one page is not a durable guarantee, and the test only keeps the issue's acceptance criterion from regressing.

## install-pages-share-one-before-you-start-list

- **Implemented:** 2026-12-17 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #201)
- **Commit:** uncommitted
- **Files changed:** `site/_install.html`, `hosts/copilot/fragments/site-before.html`, `tests/test_bootcamp_build_site.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-17 by reading the diff: it moves two install-page items ("Permission to install a plugin/Power", "Review before trusting") into the shared template and trims Copilot's fragment. It states nothing about Senzing, the SDK or what the server returns. Server version not read: `get_capabilities` was unreachable (the connector was not connected for this account), which does not matter for an answer of n/a.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY).
- **Summary:** Every assistant's "Before you start" list now reads Plan, Python 3, assistant-specific tools (fragment), then Permission to install a `{{host.package_noun}}`, Network access, a new empty folder, Review before trusting, Recommended (template).
  - **Added to `site/_install.html`:** "Permission to install a {{host.package_noun}}. Organization or enterprise policies can restrict installing one." (renders "Power" on Kiro) and "Review before trusting. The {{host.package_noun}} can run local Python commands through its hooks. Inspect its skills, scripts and hooks first if your policy asks you to." Neither mentions a marketplace, and the second does not say hooks always run, so both hold for Kiro (optional hooks) and the Antigravity IDE (no hooks).
  - **Removed from Copilot's fragment:** its "Permission to use plugins" item, its "Review before trusting" item, and the "a `python` or `py` alias alone is not enough" clause. Every non-Kiro fragment's Python item is now the same sentence; Kiro keeps "its graduation recap and its optional hooks" (`KIRO_PYTHON_ITEM`).
  - **Left different on purpose (out of scope):** git and terminal requirements, and each plan item.
- **Tests:** two new tests in `tests/test_bootcamp_build_site.py`. One checks, on all five built pages, the permission item (with "Power" on Kiro), the review item, the order of the shared items, and that no fragment repeats a template item. The other checks each fragment's Python sentence. With the source change stashed, six subtests fail. No existing assertion was changed or removed; none pinned Copilot's old wording.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** ships one new rule with an enforcing test, so it queues a `DEFERRED INVARIANT` block for `/review-invariants` (INV-309, INV-365). INV-433 already governs the Python requirement in `site-before.html` and is unchanged: dropping Copilot's alias clause is allowed by its "MAY say how". No `PROPOSED AMENDMENT` is needed. Nothing was registered here.
- **DEFERRED INVARIANT (resolved INV-488, registered by the maintainer 2026-12-18).** The "Before you start" items every assistant shares are written once, in the template, in one order. The rule already shipping, quoted:
    - ⛔ **The "Before you start" items every assistant shares are written once, in site/_install.html, and appear on every install page in one order; no fragment's site-before.html repeats one.** — in `tests/test_bootcamp_build_site.py` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ comment in `test_every_install_page_lists_the_shared_before_you_start_items_in_one_order` in `tests/test_bootcamp_build_site.py`, and the comment at the top of the "Before you start" list in `site/_install.html`.

  **Why it is not an existing invariant:** INV-433 requires the Python requirement in each fragment and nothing else about the list; INV-443 requires the interface names on the page. Neither says which items are shared, where they are written, or their order.

  The drafted wording:

  **INV-NNN** — Every assistant's built install page MUST list, in its "Before you start" section, the items shared by all assistants in this order: the assistant's own items from `hosts/<assistant>/fragments/site-before.html` (plan, Python 3, and any assistant-specific tools), then permission to install the package, network access to the Senzing MCP server, a new empty folder, "Review before trusting" and the recommended business problem and records. The shared items MUST be written once, in `site/_install.html`, with the package named by `{{host.package_noun}}`, and no fragment MAY repeat one. The wording MUST NOT say there is a marketplace or that hooks always run. Enforced by `tests/test_bootcamp_build_site.py`; it reads the words and order of the built pages and **cannot** establish that an assistant's policies, hooks or marketplace behave as the page says.
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id and read it off `INVARIANTS.md` rather than trusting a number written here.)*

## antigravity-app-installs-with-agy-from-the-repository-url

- **Implemented:** 2026-12-18 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #203)
- **Commit:** uncommitted
- **Files changed:** `hosts/antigravity/fragments/site-install.html`, `hosts/antigravity/fragments/site-before.html`, `hosts/antigravity/fragments/site-tips.html`, `hosts/antigravity/host.json`, `tests/test_antigravity_serves_every_interface_from_one_package.py`, `tests/test_retired_host_name_stays_retired.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-18 by reading the diff: it changes Google Antigravity install steps, the Antigravity model name and the page's update tip. It states nothing about Senzing, the SDK or what the server returns.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY). Clarifications (2026-12-18, maintainer): update the App's tip and the "Before you start" items the new App path makes wrong; open the PR before the real App run, which must be recorded before merge.
- **Summary:** The Antigravity App path follows the #204 outline with the reported steps: install the App, install the CLI, add the marketplace with `agy plugin install https://github.com/Senzing/bootcamp` in a terminal, start the App, check **Plugins** > **Installed**, start a session in an empty folder (New Conversation, New Project, + Add Folder; model `{{host.model_capable}}`, effort **Medium**, **Local Permissions** **Auto**), then `Start the bootcamp`.
  - **Model:** `model_capable` is now "Orchestrator Gemini 4 Neon"; the model tip names it literally, as INV-428 holds tips to the same value.
  - **Intro, "Before you start" and tips:** the intro no longer says the App has no install command; the `git` item is tagged for the CLI and IDE only; the terminal item says what each of the IDE and the App uses it for; the update tip gives the App the same `agy plugin install` command, marked unverified as an update, and the IDE alone keeps the folder replacement and folder-delete uninstall.
  - **Kept:** the hooks paragraph (INV-482) and the CLI and IDE paths' steps.
  - **Differs from the issue:** the issue scoped `site-tips.html` to its model tip and did not name `site-before.html`; the maintainer chose to fix their App text too, because the new App path made it wrong.
- **Tests:** `tests/test_antigravity_serves_every_interface_from_one_package.py` now requires the App path to hold `agy plugin install https://github.com/Senzing/bootcamp` instead of the global plugins folder; its folder-route negative control moved to the IDE path, and a new negative control plants a local install path in the App block. `tests/test_retired_host_name_stays_retired.py` allows "Gemini" followed by a digit, the new model name. `tests/test_model_docs_name_no_switch.py` already covers the model and effort steps and is unchanged.
- **Real-assistant run:** not yet. The public `Senzing/bootcamp` has no `plugins/` folder today, so `agy plugin install` from its URL cannot succeed until a release is promoted; the PR must not merge until the maintainer's App run is recorded in `hosts/antigravity/checks.json` (#203's acceptance criterion).
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant. INV-428 (model from `{{host.model_capable}}`, tips held to the same value), INV-429 as amended 2026-12-17 (one effort step) and INV-482 (the page says where hooks run) are in force and unchanged; INV-482 names no install route, so moving the App's route from the global folder to `agy plugin install` amends none. Nothing was registered here.

## main-app-paths-download-then-start-and-sign-in

- **Implemented:** 2026-12-18 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #214)
- **Commit:** uncommitted
- **Files changed:** `hosts/claude/fragments/site-install.html`, `hosts/kiro/fragments/site-install.html`, `hosts/chatgpt/fragments/site-install.html`, `hosts/copilot/fragments/site-install.html`, `hosts/antigravity/fragments/site-install.html`, `site/_install.html`, `tests/test_bootcamp_build_site.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-18 by reading the diff: it rewords each assistant app's download and start steps and links each assistant's plans page. It states nothing about Senzing, the SDK or what the server returns.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY). The spec was settled in `/refine-github-issue` revision 1, so no clarifications were asked.
- **Summary:** Each install page's main app path now opens with "Download and install <app> from <link>." and starts the app with "Start <app> and sign in with your <account> account.", the account linked to the assistant's plans or pricing page.
  - **Claude Desktop:** start step gains the sign-in and the [Claude](https://claude.com/pricing) link; the "If asked, install `git`." substep stays.
  - **Kiro, Codex:** start steps gain the sign-in and the [Kiro](https://kiro.dev/pricing) and [ChatGPT](https://chatgpt.com/codex/pricing) links; their download links lose the trailing slash, to the URLs the issue gives.
  - **GitHub Copilot:** the start step's account becomes a [GitHub Copilot](https://github.com/features/copilot/plans) link.
  - **Antigravity App:** download link loses the trailing slash; the start step, still step 4 after the CLI install and `agy plugin install` (#203), gains the sign-in and the [Google Antigravity](https://antigravity.google/pricing) link.
  - **Outline:** the comment in `site/_install.html` states the two formats.
  - **Unchanged:** the CLI and IDE paths.
- **Tests:** `tests/test_bootcamp_build_site.py` gains a test that reads each built page's main app path, top-level steps only, and checks step 1 is the download step and the start step (step 2, step 4 on Antigravity) opens with the start wording; and two negative controls, a reverted Kiro start step and a replaced Codex download step. With the fragment changes reverted, the test fails for all five assistants.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** ships one new rule with an enforcing test, so it queues a `DEFERRED INVARIANT` block for `/review-invariants` (INV-309, INV-365). No invariant in force covers these two steps: the six-step outline is guidance in `site/_install.html`, as #204 left it. Nothing was registered here.
- **DEFERRED INVARIANT (resolved INV-489, registered by the maintainer 2026-12-18).** Every install page's main app path opens with the same download step and start step. The rule already shipping, quoted:
    - ⛔ **Every install page's main app path opens with "Download and install <app> from <link>." and starts the app with "Start <app> and sign in with your <account> account.", the account linked to the assistant's plans page.** — in `tests/test_bootcamp_build_site.py` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ comment in `test_every_main_app_path_downloads_then_starts_and_signs_in` in `tests/test_bootcamp_build_site.py`, and step 2 of the outline comment in `site/_install.html`.

  **Why it is not an existing invariant:** INV-428 and INV-429 govern the model and effort steps; INV-443 requires the interface names on the page; INV-482 where hooks run. None says how the download and start steps read.

  The drafted wording:

  **INV-NNN** — Every assistant's built install page MUST open its main app path with "Download and install <app> from <link>.", the link the app's download page, and MUST start the app with "Start <app> and sign in with your <account> account.", the account linked to the assistant's plans or pricing page. The start step is step 2 unless the app path installs something else before the app starts (today the Antigravity App, step 4). Enforced by `tests/test_bootcamp_build_site.py`; it reads the built pages' steps and **cannot** establish that an app asks for a sign-in, or that a link still points where it says.
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id and read it off `INVARIANTS.md` rather than trusting a number written here.)*

## claude-desktop-install-steps-match-the-current-app

- **Implemented:** 2026-12-18 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #211)
- **Commit:** uncommitted
- **Files changed:** `hosts/claude/fragments/site-install.html`, `hosts/claude/checks.json`, `site/_install.html`, `tests/test_claude_desktop_install_steps.py`, `tests/test_bootcamp_build_site.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-18 by reading the diff: it rewords three Claude Desktop install steps and records one run on the assistant. It states nothing about Senzing, the SDK or what the server returns.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1. The spec was settled in `/refine-github-issue` revision 1. The one open question there, the details of the end-to-end run, was answered by the maintainer at Gate 1: "Claude for Mac version 19.28495.1, Dec 15 2026".
- **Summary:** The Claude install page's Claude Desktop path matches the current app, and no install page shows a verification note.
  - **Step 4.a** opens "In the *Plugins* pane, search for **Senzing bootcamp**".
  - **Step 5.c** reads "Near the bottom of Claude's agentic chat, in the right-most drop-down, choose **Open a Folder** and select or create an empty folder.", the issue's text word for word.
  - **Step 5.d** ("Choose the mode **auto** for a smooth ride.") is deleted: Claude Desktop no longer offers it. The model and effort substeps move up to 5.d and 5.e.
  - **Verification note removed.** The maintainer chose at Gate 2's pre-check to drop the `<!-- site:verification-note -->` marker from `site/_install.html`, so no assistant's page shows the Preview or "Checked end to end" note. `verification_note` in `site.py` stays, unused by the template, and is still covered by `tests/test_bootcamp_build_checks.py`.
  - **`hosts/claude/checks.json`** gains a `pass` record for 0.7.0 with scope `full`, client `Claude Desktop 19.28495.1`, date 2026-12-15, as the maintainer reported it. The record still feeds the promotion gate (`tools.bootcamp_build`), which requires an `install` or `full` check per assistant.
  - **Unchanged:** the Claude Code CLI path, which keeps `--permission-mode auto` (INV-428).
- **Tests:** `tests/test_claude_desktop_install_steps.py` builds the site and reads the Claude page's Claude Desktop path: the *Plugins* pane wording, the new step 5.c, and no `auto` mode step; and checks the CLI path still has `--permission-mode auto`. With the fragment change reverted, three of its four tests fail. `tests/test_bootcamp_build_site.py` gains `test_no_install_page_shows_a_verification_note`, which reads every built install page.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant. The new test pins what one Claude Desktop version shows, which the page itself flags as liable to change ("These steps may change with the version of Claude Desktop."); it is a regression check for #211, not a durable rule of the bootcamp. INV-428 and INV-429 (model and effort steps) still hold and are untouched.

## kiro-install-page-names-both-ways-to-open-a-project

- **Implemented:** 2026-12-18 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #213)
- **Commit:** uncommitted
- **Files changed:** `hosts/kiro/fragments/site-install.html`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-18 by reading the diff: it rewords two lines of the Kiro install page about how to open a folder in Kiro. It states nothing about Senzing, the SDK or what the server returns.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1. The spec was settled in `/refine-github-issue` revision 1, which left no open questions.
- **Summary:** The Kiro install page gives both ways to open a new project.
  - **Step 3.a** reads "Click **Open a project** or **File** > **Open Folder...**", replacing "Click **Open a Project**." The issue's trailing `***` was a typo and is not on the page.
  - **The fallback note under step 3** reads "without it, use **Open a project** or **File** > **Open Folder...**."
  - **Unchanged:** every other step of the Kiro page, the other assistants' pages, and the earlier Kiro entry in this file, which records the wording of its own time.
- **Tests:** none added; the issue ruled out a test that pins this wording. The built `dist/site/kiro/index.html` was read after a build and shows both lines; the fragment has no "Open a Project" left.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant. The wording follows what the current Kiro app shows and is liable to change with it; it is not a durable rule of the bootcamp.

## every-install-page-has-its-tips-in-one-order

- **Implemented:** 2026-12-18 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #220)
- **Commit:** uncommitted
- **Files changed:** `hosts/claude/fragments/site-tips.html`, `hosts/kiro/fragments/site-tips.html`, `hosts/chatgpt/fragments/site-tips.html`, `hosts/copilot/fragments/site-tips.html`, `hosts/antigravity/fragments/site-tips.html`, `site/install.css`, `tests/test_install_pages_cover_what_the_package_names.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-18 by reading the diff: it regroups each install page's update and uninstall tip under two subheadings and adds a test of the tips' order. It states nothing about Senzing, the SDK or what the server returns.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY). The spec was settled in `/refine-github-issue` revision 1, which left no open questions.
- **Summary:** Every install page's Tips section uses one order and one layout for its update and uninstall tip.
  - **Order:** Bootcamp requests (`commands`), Model (`model`), Optional hooks (`hooks`), Approval prompts (`approval-prompts`), Update or uninstall (`update-uninstall`), then troubleshooting tips. The five fragments were already in this order, so no tip moved; Claude's `claude-desktop-inoperative` stays last, under its own id, which its install steps link to.
  - **Update or uninstall:** every page's tip now has an `<h4>Update</h4>` part, then an `<h4>Uninstall</h4>` part, styled by a new `.tip > h4` rule in `site/install.css`. Claude and GitHub Copilot put their uninstall and marketplace-removal commands in the *Uninstall* part; Antigravity's App, CLI and IDE update steps form the *Update* part and its uninstall paragraph the *Uninstall* part.
  - **Kiro and Codex:** the one sentence "no verified steps to update or uninstall" becomes one sentence for each part, each naming the same panel to look in.
  - **GitHub Copilot:** the sentence that sends the GitHub Copilot app's reader to **Customize** > **Installed** now opens both parts, since it served both before.
  - **No new steps:** every command and step on the pages was there before; text moved and was regrouped only (INV-444).
  - **Unchanged:** "What happens next" and "What you finish with", already identical on every page.
- **Tests:** `tests/test_install_pages_cover_what_the_package_names.py` gains `EveryPageHasItsTipsInTheSharedOrder`. It reads each built page's `#tips` section and each fragment, and checks the tips follow the shared order with troubleshooting tips last, that the update and uninstall tip's `<h4>` parts are exactly *Update* then *Uninstall*, and that Claude's troubleshooting tip keeps its id, comes last and is linked. Negative controls run on fixtures and on every real fragment: tips reversed, a troubleshooting tip put first, a part removed or the two parts swapped. With the Kiro fragment's Optional hooks and Approval prompts tips swapped, the order test fails.
- **Verification:** `tools.bootcamp_build check`, both CI legs on Python 3.12 and 3.11 (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** ships one new rule with an enforcing test, so it queues a `DEFERRED INVARIANT` block for `/review-invariants` (INV-309, INV-365). INV-444 requires the update and uninstall tip and its two words, but no invariant in force fixes the tips' order or the tip's layout. Nothing was registered here.
- **DEFERRED INVARIANT (resolved INV-490, registered by the maintainer 2026-12-18).** Every install page's tips come in one shared order, and its update and uninstall tip has an *Update* part, then an *Uninstall* part. The rule already shipping, quoted:
    - ⛔ **(INV-490) Every install page's tips come in one shared order, and its update and uninstall tip has an *Update* part, then an *Uninstall* part.** — in `tests/test_install_pages_cover_what_the_package_names.py` — **cite INV-NNN**

  **Every site a citation must reach:** the ⛔ bullet in the module docstring of `tests/test_install_pages_cover_what_the_package_names.py` (and the "(#220)" mention in its opening paragraph), and the `TIP_ORDER` comment in the same file.

  **Why it is not an existing invariant:** INV-444 requires one `update-uninstall` tip that speaks of both words; INV-465 governs the Kiro approval prompts tip. Neither says in what order the tips come or how the update and uninstall tip is laid out.

  The drafted wording:

  **INV-NNN** — Every assistant's built install page MUST give the tips in its `#tips` section in one shared order: `commands` (Bootcamp requests, from `site/_install.html`), `model`, `hooks`, `approval-prompts`, `update-uninstall`, then any troubleshooting tip, whose id is none of those. A page leaves out a tip it has nothing to say for, except `update-uninstall` (INV-444). The `update-uninstall` tip MUST hold exactly two `<h4>` parts, `Update` then `Uninstall`, so its markup is the same on every page. Enforced by `tests/test_install_pages_cover_what_the_package_names.py`; it reads tip ids and part headings and **cannot** establish that a tip's content belongs where it sits.
  *(written as NNN deliberately: a literal id here would cite an invariant that does not exist and turn `citations.py verify` red. If the maintainer registers it, mint at the next free id and read it off `INVARIANTS.md` rather than trusting a number written here.)*

## invariant-review-2026-12-18

- **Commit:** uncommitted
- **Reviewed:** 2026-12-18 (**Not a spec**: a dated record of one `/review-invariants` session)
- **Registered:**
  - **INV-488**, from `install-pages-share-one-before-you-start-list` (#201). Cited at the ⛔ comment in `test_every_install_page_lists_the_shared_before_you_start_items_in_one_order` and back from the module docstring of `tests/test_bootcamp_build_site.py`, and at the ⛔ comment opening the "Before you start" list in `site/_install.html`.
  - **INV-489**, from `main-app-paths-download-then-start-and-sign-in` (#214). Cited at the ⛔ comment of the main-app-path test and back from the module docstring of `tests/test_bootcamp_build_site.py`, and at steps 1 and 2 of the install outline comment in `site/_install.html`.
  - **INV-490**, from `every-install-page-has-its-tips-in-one-order` (#220), registered as written, both halves (tip order and the *Update*/*Uninstall* layout) in one invariant. Cited at the ⛔ bullet and the module docstring of `tests/test_install_pages_cover_what_the_package_names.py`, and at the `TIP_ORDER` comment.
- **Amendments applied:** none.
- **Held:** none. The four blocks already held were not re-offered.
- **Remaining:** pending 0. `EXPECTED_PAIRS` re-derived by the extractor: 429 → 432.
- **Invariant answer:** a review record mints ids and adds citations; it establishes no invariant of its own.

## chatgpt-install-step-opens-the-plugins-tab

- **Implemented:** 2026-12-18 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #224)
- **Commit:** uncommitted
- **Files changed:** `hosts/chatgpt/fragments/site-install.html`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-18 by reading the diff: it adds two click-through substeps to the ChatGPT install page's "Install the plugin" step. It states nothing about Senzing, the SDK or what the server returns.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY). The spec was settled in `/refine-github-issue` revision 1, which left no open questions.
- **Summary:** Step 4 of the ChatGPT install page, "Install the plugin", now starts with "In the left-hand navigation bar, click **Plugins**." and "Click the **Plugins** tab.", before the existing search-and-connect and trust-the-hooks substeps, which are unchanged. The step's *Note* line, the other steps and the section heading are unchanged. The wording of the two substeps is the maintainer's report of the Codex app's UI, not a run recorded in `hosts/chatgpt/`.
- **Tests:** none added, as the maintainer decided in revision 1: no test fixes step 4's wording, and the built `dist/site/chatgpt/index.html` shows the four substeps in order.
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed.
- **Invariant answer:** establishes no invariant. It changes one page's click-through wording, which carries its own "These steps may change with the version of Codex" note, and adds no enforcing test.

## antigravity-page-offers-the-app-then-the-cli

- **Implemented:** 2026-12-18 (**Not a spec**: a dated record of one issue-driven run, GitHub issue #226)
- **Commit:** uncommitted
- **Files changed:** `hosts/antigravity/fragments/site-install.html`, `hosts/antigravity/fragments/site-before.html`, `hosts/antigravity/fragments/site-tips.html`, `hosts/antigravity/fragments/interface-naming.md`, `hosts/antigravity/fragments/hooks-setup.md`, `hosts/antigravity/host.json`, `docs/manual-testing.md`, `tests/test_antigravity_serves_every_interface_from_one_package.py`, `tests/test_install_pages_cover_what_the_package_names.py`, `tests/test_manual_testing_guide_uses_the_local_build.py`, `tests/test_retired_host_name_stays_retired.py`, `specs/IMPLEMENTED.md`
- **MCP re-check:** n/a (no Senzing fact), re-confirmed 2026-12-18 by reading the diff: it changes which Google Antigravity interfaces the bootcamp targets and how its install page reads. It states nothing about Senzing, the SDK or what the server returns.
- **Approach:** direct (Phase 5a), approved by the plan's Gate 1 (verdict READY) with the complexity test's multi-module trigger noted and waived by the maintainer: the spec, settled in `/refine-github-issue` revision 1, fixes every line of text.
- **Summary:** The bootcamp no longer targets the Antigravity IDE, which #178 had added; the maintainer decided this in revision 1.
  - **Install page:** two paths, Antigravity App first, then Antigravity CLI. The App path is unchanged. The CLI path now installs the CLI, signs in, runs `agy plugin install https://github.com/Senzing/bootcamp` (no `git clone`), makes and enters `senzing-bootcamp`, starts `agy --model {{host.model_cli_id}}` and enters "Start the bootcamp". The intro and its links name the two paths; the hooks sentence says the bundled hooks run in the CLI and the App.
  - **Model ID:** `hosts/antigravity/host.json` gains `model_cli_id`, `gemini-pro-orchestrator`, which the CLI start command renders; the fragment never spells it.
  - **Other fragments:** "Before you start" drops the IDE and the `git` item (nothing is cloned now), and the terminal item applies to both paths. The update tip is the install command for both paths; the uninstall tip loses the IDE folder. `interface-naming.md` loses the IDE row (a product decision, which INV-443 allows), and `hooks-setup.md` its IDE clause. `host.json`'s site note, lead and description and its hooks note name the App and the CLI.
  - **`docs/manual-testing.md`:** the Antigravity IDE route and its table row are gone; the App section names the global plugins folder itself.
- **Tests:** `tests/test_antigravity_serves_every_interface_from_one_package.py` now holds two paths, App then CLI, both installing from the repository URL; no mention of the IDE; the CLI start command taken from `model_cli_id` (the token in the fragment, the ID on the built page, never literal in the fragment); and the hooks sentence. Negative controls: the paths swapped, an IDE heading planted, the CLI path renamed, a CLI install from a clone, an App install without the URL, the hooks sentence cut to the CLI. The naming-table and manual-testing guides' expected lists lose the IDE. `tests/test_retired_host_name_stays_retired.py` now also allows `"model_cli_id": "gemini-…"` in `host.json`: a model ID, which that guard already means to allow (its `gemini-\d` pattern did not cover a non-numeric ID).
- **Verification:** `tools.bootcamp_build check`, both CI legs (empty `HOME` outside `/tmp`, fpdf2 present and absent) and `citations.py verify`, run after this entry was written; their verdict lines are in the PR. `lint-workflows` was not run locally: it is a remote reusable workflow, and no workflow file changed. No run on a real assistant: the CLI's install command needs a release in `Senzing/bootcamp` (#135).
- **Invariant answer:** establishes no new invariant; it queues two amendments to invariants already in force, below (INV-309, INV-365). INV-443 needs none: its table changed for a product reason, and the page follows the table.
- **PROPOSED AMENDMENT to INV-428 — applied 2026-12-18 by the maintainer.**
    - ⛔ **(INV-428) The model ID in the Claude CLI start command is the one derived from Claude's `model_capable`.** — in `tests/test_model_docs_name_no_switch.py`

  INV-428 allows one literal model ID on an install page, Claude's CLI command. The Antigravity CLI path now starts `agy --model gemini-pro-orchestrator`, an ID that cannot be derived from "Orchestrator Gemini 4 Neon". It is rendered from a second `host.json` value rather than typed, but INV-428 as written names only `{{host.model_capable}}` as a model's source, so a reader would take the Antigravity command for a breach.

  **INV-428** — *(Dated correction, 2026-12-18, #226.)* An assistant's CLI start command MAY name its model by an ID that is not derivable from `model_capable`. That ID MUST then come from `{{host.model_cli_id}}` in the same `host.json` and MUST NOT be spelled as literal text in the fragment. Today only the Antigravity CLI does this (`agy --model {{host.model_cli_id}}`). Enforced by `tests/test_antigravity_serves_every_interface_from_one_package.py`, which **cannot** establish that the ID names a model the CLI offers.
  *(The id above is real, since INV-428 exists, so no id is written as NNN deliberately here; for any new one, read it off `INVARIANTS.md`.)*
- **PROPOSED AMENDMENT to INV-482 — applied 2026-12-18 by the maintainer.**
    - ⛔ **never write a hook file into the bootcamper's project (INV-482).** — in `hosts/antigravity/fragments/hooks-setup.md`

  INV-482 gives "(today the Antigravity IDE)" as the interface that runs no hooks. #226 drops the IDE, so no interface of any assistant now lacks the package's hooks: the parenthetical is stale, and the enforcer's IDE checks are gone. The rule still binds any future interface without hooks, and the page must still say where the hooks run.

  **INV-482** — *(Dated correction, 2026-12-18, #226.)* "(today the Antigravity IDE)" no longer holds: #226 removed the Antigravity IDE, and no interface of any assistant now runs without the package's hooks. The rule stands for any such interface added later. `tests/test_antigravity_serves_every_interface_from_one_package.py` still holds the install page's statement of where the hooks run (the Antigravity CLI and App) and the onboarding text's ban on a hook file in the project.
  *(The id above is real, since INV-482 exists, so no id is written as NNN deliberately here; for any new one, read it off `INVARIANTS.md`.)*

## invariant-review-2026-12-18-2

- **Commit:** uncommitted
- **Reviewed:** 2026-12-18 (**Not a spec**: a dated record of the second `/review-invariants` session that day)
- **Registered:** none.
- **Amendments applied:**
  - **INV-428**, from `antigravity-page-offers-the-app-then-the-cli` (#226), as worded: a CLI start command may name its model by `{{host.model_cli_id}}`. Back-cited from the module docstring of `tests/test_antigravity_serves_every_interface_from_one_package.py`.
  - **INV-482**, from the same entry (#226), as worded: "(today the Antigravity IDE)" no longer holds; the rule stands for any such interface added later.
- **Held:** none. The four blocks already held were not re-offered.
- **Remaining:** pending 0.
- **Invariant answer:** a review record applies dated corrections and adds citations; it establishes no invariant of its own.
