# Plugins and MCP servers

Nothing here was installed for you. Checked on 26 December 2026 on each tool's own page or repository.

Plugins you turned on in your Claude account [arrive in Claude Code on the Mac by themselves](https://code.claude.com/docs/en/discover-plugins) when you are signed in with the same account. Check with `claude plugin list`.

## Add this one
| Tool | Why | Reaches | Cost |
| :-- | :-- | :-- | :-- |
| **Xcode, by Apple** ([Claude's official plugin list](https://github.com/anthropics/claude-plugins-official)) | Build, test, show previews, tap through the Simulator including the Watch's Crown and buttons, search Apple's documentation | Your open Xcode project, on your Mac. It can also delete files, so this project asks you first for that | Free, comes with Xcode 27. Takes some context in every session |

In Terminal, not inside Claude: `claude plugin install xcode@claude-plugins-official`. It shows a command and asks you to accept it. Then in Xcode: Settings, Intelligence, "Allow External Agents to Use Xcode Tools", While Xcode is Open.

If you skip the plugin, the same tools still come through `.mcp.json` in this repo, [Apple's own connection](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode). Claude asks before it uses it. You only miss Apple's skills.

## Good extras, one at a time
| Tool | Why | Reaches | Cost |
| :-- | :-- | :-- | :-- |
| **swift-lsp**, by Anthropic (`swift-lsp@claude-plugins-official`) | Finds definitions and errors in Swift faster | Your code, on your Mac | Free |
| **SwiftUI Pro**, by Paul Hudson ([repository](https://github.com/twostraws/SwiftUI-Agent-Skill)) | Catches outdated SwiftUI that AI tends to write. Made for iOS 26 and Swift 6.4 | Nothing, it is text | Free, MIT |

For the second, inside Claude: `/plugin marketplace add twostraws/SwiftUI-Agent-Skill`, then `/plugin install swiftui-pro@swiftui-agent-skill`. The same author has skills for Swift Testing and concurrency; add them only if those cause trouble.

## Common plugins, if you use them
| Plugin | Use it here for | Not for |
| :-- | :-- | :-- |
| pr-review-toolkit | code review of each feature (stage 6) | |
| claude-security | a deep scan before friends get a build | every change: `security-reviewer` does that |
| superpowers | debugging, and trying ideas before a spec | its own planning and build flow while `/new-feature` runs: two leads get in each other's way |
| design | accessibility review, critique and wording of screens (stages 2 and 6) | |
| engineering | `architecture` and `testing-strategy` when stuck | incidents, standups |
| github | pull requests and issues | |
| feature-dev | nothing here: `/new-feature` covers it | running both |
| frontend-design | nothing here: it is made for web pages | |

**Mobbin** (screens from real apps): its Claude connection needs a paid plan, from [10 USD a month billed yearly](https://mobbin.com/pricing). Skip it. Free alternative: screenshots of running apps you like, dropped into the chat.

## Skip
| Tool | Why |
| :-- | :-- |
| MobileBuildMCP (was XcodeBuildMCP), by Sentry | Good, but Apple's plugin now covers it, Watch included. It also sends error reports to Sentry unless you turn that off. Second choice if Apple's plugin gives trouble |
| ios-simulator-mcp | The same, and older versions had a security hole, since fixed |
| Axiom | Almost 300 skills and 44 agents: strong, but it would drown this small team |
| Maestro | Its pages do not mention the Watch. Apple's own UI tests cover both devices |
| Figma, Strava, Sentry connectors | No design files, no Strava need, and no crash data should leave the phones |
| Expo plugin | This app is not Expo |
