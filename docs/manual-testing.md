# Manual testing on a real assistant

How to test **this repository's local build** of the bootcamp by hand, in each AI assistant,
starting from a clean environment every time. Use it to try a change before a release, and to
record a real run in `hosts/<assistant>/checks.json`.

The guide covers nine surfaces. A surface is one way of running an assistant: its desktop app,
its IDE or its CLI.

| Assistant | Surface | Section |
| --- | --- | --- |
| Claude | Claude Code CLI | [Claude Code CLI](#claude-code-cli) |
| Claude | Claude Desktop (Code pane) | [Claude Desktop](#claude-desktop) |
| Kiro | Kiro IDE | [Kiro IDE](#kiro-ide) |
| GitHub Copilot | Copilot CLI | [Copilot CLI](#copilot-cli) |
| GitHub Copilot | GitHub Copilot desktop app | [GitHub Copilot desktop app](#github-copilot-desktop-app) |
| ChatGPT | ChatGPT/Codex desktop app | [ChatGPT/Codex desktop app](#chatgptcodex-desktop-app) |
| Google Antigravity | Antigravity CLI | [Antigravity CLI](#antigravity-cli) |
| Google Antigravity | Antigravity IDE | [Antigravity IDE](#antigravity-ide) |
| Google Antigravity | Antigravity App | [Antigravity App](#antigravity-app) |

Not covered: the Codex CLI and Copilot in VS Code.

## Three rules for every run

1. **Test this repository, not the public one.** Every step points at your local clone of
   `docktermj/senzing-bootcamp-development`, called `$DEV` below. Never install from
   `Senzing/bootcamp` or any other GitHub URL. That is the published release, not your change.
2. **Install the local build.** The package always comes from `$DEV/dist/`, written by
   `python3 -m tools.bootcamp_build build`. The assistant reads `dist/`, never `source/`, so
   build again after every edit. `dist/` also holds each assistant's catalog, so the folder
   `$DEV/dist` works as a local marketplace:

   | Assistant | Catalog in `$DEV/dist` | Package |
   | --- | --- | --- |
   | Claude | `.claude-plugin/marketplace.json` (marketplace `senzing-bootcamp`) | `dist/plugins/claude/senzing-bootcamp` |
   | GitHub Copilot | `.github/plugin/marketplace.json` (marketplace `senzing-bootcamp`) | `dist/plugins/copilot/senzing-bootcamp` |
   | ChatGPT/Codex | `.agents/plugins/marketplace.json` (marketplace `senzing`) | `dist/plugins/chatgpt/senzing-bootcamp` |
   | Google Antigravity | none: a plugin is installed from its folder | `dist/plugins/antigravity/senzing-bootcamp` |
   | Kiro | none: a Power is installed from its folder | `dist/plugins/kiro/senzing-bootcamp` |

3. **Start clean.** Each run uses a new, empty, numbered folder, and only one copy of the
   bootcamp is active: before adding the build, remove or disable the published plugin, Power
   or marketplace and any earlier local install. A run that finds another copy tests the wrong
   package.

Steps marked *Unverified* have not yet been confirmed on a real client. Follow them, and record
what happened in the run's `checks.json` notes, including the client version.

## Shared setup

Run this once per test session, and the build again after every change:

```console
export DEV=~/github.com/docktermj/senzing-bootcamp-development
cd "$DEV"
git status
git log -1 --oneline
python3 -m tools.bootcamp_build build
```

Note the commit `git log` prints: it is the code under test.

Then pick a test number. Use a new number for every run, and never reuse a folder:

```console
export TEST_NUMBER=01
```

The `mkdir -p` commands below do not fail on an existing folder, so a reused number silently
starts in a folder that is not empty.

## Claude Code CLI

1. Make sure the published plugin is not active:

    ```console
    claude plugin list
    ```

    If `senzing-bootcamp@senzing-bootcamp` is listed, disable or uninstall it:

    ```console
    claude plugin uninstall senzing-bootcamp@senzing-bootcamp
    ```

1. Start Claude Code in a new folder, on the built package:

    ```console
    mkdir -p ~/tmp/test-claude-plugin-${TEST_NUMBER}
    cd       ~/tmp/test-claude-plugin-${TEST_NUMBER}
    claude \
      --effort medium \
      --model claude-sonnet-5 \
      --permission-mode auto \
      --plugin-dir "$DEV/dist/plugins/claude/senzing-bootcamp"
    ```

1. Go to [Each run](#each-run).

`--plugin-dir` reads the folder directly, so a new build reaches the next session with no
reinstall.

## Claude Desktop

Follow the Claude Desktop path on the
[Claude install page](https://hub.senzing.com/senzing-bootcamp-claude-plugin) for reference,
with these changes:

1. Create the working folder:

    ```console
    mkdir -p ~/tmp/test-claude-desktop-${TEST_NUMBER}
    ```

1. In Claude Desktop, choose **Code**, click **New**, and select
   `~/tmp/test-claude-desktop-${TEST_NUMBER}` as the working folder.
1. In the bottom Agentic chat, click **+**, then **Plugins > Manage plugins**, and select the **Yours** tab. Remove any
   `senzing-bootcamp` marketplace and plugin already there.
1. Add the local plugin:

    ```console
    cd ~/tmp/test-claude-desktop-${TEST_NUMBER}
    claude plugin marketplace add "$DEV/dist"
    claude plugin install senzing-bootcamp@senzing-bootcamp
    ```

1. Go to [Each run](#each-run).

## Kiro IDE

1. Start Kiro in a new folder:

    ```console
    mkdir -p ~/tmp/test-kiro-power-${TEST_NUMBER}
    cd       ~/tmp/test-kiro-power-${TEST_NUMBER}
    kiro --remote-debugging-port=9000 .
    ```

1. In the left-hand icon bar, click **Kiro Settings**. Under **Powers**, remove any
   `senzing-bootcamp` Power.

1. Click **Add Custom Power** and import from the local folder
   `$DEV/dist/plugins/kiro/senzing-bootcamp`. Do not choose **Import power from a repository URL**.
1. In lower Agentic chat, select **Auto**, **Default**, and **Approve for me**.
1. **CTRL-Shift-P**, then enter **Developer: Reload Window** to activate changes
1. Go to [Each run](#each-run).

Kiro installs a copy of the Power, so after each rebuild remove the Power and add it again.

After the run, read Kiro's session record: the newest entry under `~/.kiro/sessions/`. The tool
calls and hook invocations in it are the evidence for the `checks.json` notes.

For reference, the published steps are on the
[Kiro install page](https://hub.senzing.com/senzing-bootcamp-kiro-power).

## Copilot CLI

1. Start the Copilot CLI in a new folder, on the built package only:

    ```console
    mkdir -p ~/tmp/test-copilot-plugin-${TEST_NUMBER}
    cd       ~/tmp/test-copilot-plugin-${TEST_NUMBER}
    export COPILOT_HOME=$(mktemp -d)
    copilot plugin marketplace add /Users/bootcamptesting/github.com/docktermj/senzing-bootcamp-development/dist
    copilot plugin install senzing-bootcamp@senzing-bootcamp
    copilot plugin list
    copilot
    ```

1. Go to [Each run](#each-run).

## GitHub Copilot desktop app

Follow the app path on the
[GitHub Copilot install page](https://hub.senzing.com/bootcamp/copilot/) for reference, with
these changes:

1. Create the working folder:

    ```console
    mkdir -p ~/tmp/test-copilot-app-${TEST_NUMBER}
    ```

1. Select **Customize**, then **+ Add > Manage marketplaces...**. Remove the `Senzing/bootcamp`
   marketplace if it is there.
1. For **Source**, enter the full path of `$DEV/dist`. Click **Add** and close the dialog.
1. In **Customize**, select **Browse** and **All types**, search for `bootcamp`, select
   `senzing-bootcamp` and click **Install**.
1. Select **Sessions**, click **New (+) > Add local folder or repository**, and select
   `~/tmp/test-copilot-app-${TEST_NUMBER}`. In **Mode**, choose **Interactive**.
1. Go to [Each run](#each-run).

*Unverified:* whether the app accepts a local path as a marketplace source (the CLI's
`copilot plugin marketplace add` does), and how it picks up a rebuild. If the app refuses the
path, add it from a terminal and check whether the app lists it:

```console
copilot plugin marketplace add "$DEV/dist"
```

## ChatGPT/Codex desktop app

The `chatgpt` command starts the ChatGPT/Codex desktop app. It is not a CLI.

1. Start the app from a new folder:

    ```console
    mkdir -p ~/tmp/test-chatgpt-plugin-${TEST_NUMBER}
    cd       ~/tmp/test-chatgpt-plugin-${TEST_NUMBER}
    chatgpt
    ```

1. Create a project: next to **Projects**, click **+**. Name it, choose
   `~/tmp/test-chatgpt-plugin-${TEST_NUMBER}` as its source folder, and click
   **Create project**.
1. Click **Plugins**. Remove any earlier `senzing` marketplace and Senzing Bootcamp plugin.
1. Click **Add**, then **Add a marketplace**. For **Source**, enter the full path of
   `$DEV/dist`, and click **Add marketplace**.
1. Choose the **Senzing** marketplace, click **Senzing Bootcamp**, then **Install plugin**.
   Review and trust the plugin's lifecycle hooks when asked.
1. With the project selected, go to [Each run](#each-run).

*Unverified:* whether the app accepts a local path as a marketplace source, how it picks up a
rebuild, and the bootcamp itself: it has never been run in Codex. If the app refuses the path,
record that in the run's notes; there is no tested fallback yet.

For reference, the published steps are on the
[ChatGPT install page](https://hub.senzing.com/senzing-bootcamp-chatgpt-plugin).

## Antigravity CLI

The Antigravity CLI is the `agy` command.

1. Make sure the published plugin is not installed, and remove any earlier local install:

    ```console
    agy plugin list
    ```

1. Start the Antigravity CLI in a new folder, on the built package only:

    ```console
    mkdir -p ~/tmp/test-antigravity-plugin-${TEST_NUMBER}
    cd       ~/tmp/test-antigravity-plugin-${TEST_NUMBER}
    agy plugin install "$DEV/dist/plugins/antigravity/senzing-bootcamp"
    agy plugin list
    agy
    ```

1. Go to [Each run](#each-run).

*Unverified:* the bootcamp has never been run in the Antigravity CLI from this guide; record
anything the CLI refuses in the run's notes.

For reference, the published steps are on the
[Antigravity install page](https://hub.senzing.com/bootcamp/antigravity/).

## Antigravity IDE

The Antigravity IDE has no install command. It loads plugins from the global plugins folder,
`~/.gemini/config/plugins/`, the folder `agy plugin install` writes to, so one copy there serves
the CLI, the IDE and the App alike. It runs none of a plugin's hooks: the bootcamp's safeguards
come from `host-rules.md` as instructions, and the run checks that.

1. Remove any earlier copy, published or local, and put the build in its place:

    ```console
    ls ~/.gemini/config/plugins/
    rm -rf ~/.gemini/config/plugins/senzing-bootcamp
    mkdir -p ~/.gemini/config/plugins
    cp -R "$DEV/dist/plugins/antigravity/senzing-bootcamp" ~/.gemini/config/plugins/
    ```

1. Create the working folder:

    ```console
    mkdir -p ~/tmp/test-antigravity-ide-${TEST_NUMBER}
    ```

1. In the Antigravity IDE, open `~/tmp/test-antigravity-ide-${TEST_NUMBER}` and start a new
   conversation with the agent.
1. Go to [Each run](#each-run).

The IDE reads a copy, so after each rebuild repeat the first step and start a new conversation.

*Unverified:* the bootcamp has never been run in the Antigravity IDE from this guide. Record in
the run's notes whether the IDE listed the plugin, and whether the bootcamp resumed and kept its
files in the project with no hook running.

## Antigravity App

The Antigravity App loads plugins from the same global plugins folder as the IDE. The bootcamp is
not in the Antigravity Marketplace, so install it from the folder. The App runs the plugin's
bundled hooks.

1. In the App, remove any `senzing-bootcamp` plugin listed under **Plugins** >
   **Installed**. Then put the build in the global plugins folder:

    ```console
    rm -rf ~/.gemini/config/plugins/senzing-bootcamp
    mkdir -p ~/.gemini/config/plugins
    cp -R "$DEV/dist/plugins/antigravity/senzing-bootcamp" ~/.gemini/config/plugins/
    ```

1. Create the working folder:

    ```console
    mkdir -p ~/tmp/test-antigravity-app-${TEST_NUMBER}
    ```

1. In the App, click **New Conversation**, then choose `~/tmp/test-antigravity-app-${TEST_NUMBER}`
   under **Select Project**.
1. Go to [Each run](#each-run).

*Verified in part:* the 2026-12-14 runs (#185) showed that the App lists the plugin as **Senzing
Bootcamp**, enabled, under **Plugins** > **Installed**, and that it runs the plugin's hooks: the
PreToolUse hook denied every call. *Unverified:* those runs did not complete the bootcamp, so it
has never been run end to end in the Antigravity App from this guide, and the App's uninstall
action has not been checked.

## Each run

1. In the agentic chat, enter:

    ```text
    Start the bootcamp
    ```

1. Confirm that the WELCOME banner shows the version of your build, the `version` in the built
   package's `plugin.json`. A different version means another copy of the bootcamp is active:
   stop and go back to the surface's clean-up step.
1. Walk the scope under test, such as the first turn or a module.
1. Record the run in `hosts/<assistant>/checks.json`: `release`, `client` with its version,
   `date`, `scope`, `result` and `notes`. Record only what actually ran, and say in the notes
   what was not checked.
1. Optional: remove the test folder and the local marketplace or Power.
