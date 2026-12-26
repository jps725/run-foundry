# Run Foundry

A run-walk training app for iPhone and Apple Watch: Couch to 5K to 10K to a half marathon, with cues you can hear over your music. The name is tentative.

This repo holds the plan and a complete Claude Code setup. There is no app code yet.

## First steps on the Mac
1. **macOS and Xcode.** Update to macOS Tahoe 26.6 or later. Install Xcode 27.2 or later from the App Store, open it once, and get the iOS and watchOS platforms when it offers them. Leave plenty of free disk space.
2. **Apple account.** Xcode, Settings, Accounts: sign in. A free account is fine for now.
3. **Get the repo** (add `-b claude-setup` while the setup is still on that branch):
   ```
   git clone https://github.com/jps725/run-foundry.git
   ```
4. **Claude Code.** In the folder, run `claude` and trust the folder. Type `/context` to see that the seven agents and the project guide are loaded, and `/hooks` for the four automatic checks.
5. **Apple's Xcode plugin.** One command, in `docs/PLUGINS.md`.
6. **Start.** Type `/start-project`. It checks the Mac, asks for the open decisions and creates the project with you.
7. **Then** `/new-feature cue-lab`. Go for a walk with it before anything else is built.

## Read
- [App plan and your decisions](docs/PLAN.md)
- [Training plan, week by week](docs/training-plan.md)
- [How the agents work together](docs/WORKFLOW.md)
- [Plugins to add and skip](docs/PLUGINS.md)
- [Changing the name](docs/adr/0004-name.md)

General training information, not medical advice.
