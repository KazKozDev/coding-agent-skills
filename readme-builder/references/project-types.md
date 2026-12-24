# Choose a README structure

Start with the main use case. If the project serves several audiences, link to secondary paths below it. For an unfamiliar project, ask three questions.

1. What will the reader do first? Install, run, deploy, copy, read, or assemble something?
2. What will they see when it works?
3. What must they know up front to avoid wasting time, money, or data?

Use the answers for the opening, example, and prerequisites.

## Code people integrate

| Project | Show | First success | Include |
|---|---|---|---|
| Library | Short example and output | Install, import, call once | Runtime versions and significant dependencies or size |
| UI kit | Screenshot or live demo | Render one component | Styles, framework version, accessibility |
| Plugin | Before and after in the host | Install and try one action | Compatible versions and how to disable |
| GitHub Action | Complete workflow | One step using `uses:` | Permissions, inputs, outputs, pinned version |

## Applications people run

| Project | Show | First success | Include |
|---|---|---|---|
| CLI | Command and observed output | Install and run once | Files changed, dry run, link to `--help` |
| Website | Existing screenshot or demo | Start locally and open the URL | Required environment variables, database, sample data |
| Mobile app | One to three screens | Store link or developer build | Minimum OS, signing, simulator or device |
| Desktop app | Main window | Download a release | Platforms and unsigned binary warnings |
| Browser extension | Extension on a real page | Store or manual install | Reason for each permission |
| Bot | Sample conversation | Open bot or start with token | Messages read or stored |
| Game | Gameplay clip or still | Play online or download | Controls, engine version, art and audio rights |

When both end users and developers visit, give the user link before build instructions.

## Services people deploy

| Project | Show | First success | Include |
|---|---|---|---|
| API | Request and response | Run locally and try a curl request | Authentication, migrations, schema |
| Self-hosted service | Screenshot or worked example | Start, visit URL, sign in | Resources, storage, backup, updates |
| Infrastructure | Resources created | Preview a minimal plan | Cost, permissions, cleanup |

Label development defaults and explain where to replace any default credentials before deployment.

## Data and research

| Project | Show | First success | Include |
|---|---|---|---|
| Model | Input, output, metric and dataset | Run one prediction | Memory, hardware, download size, failures, weight license |
| Dataset | Rows and field definitions | Load a sample | Size, origin, personal data, license, biases |
| Paper | Main result, figure, or table | Command to reproduce it | Runtime, hardware, seeds, paper link and citation |

Identify licenses separately for code, weights, and data.

## Material people copy or read

| Project | Show | First success | Include |
|---|---|---|---|
| Template | Generated tree or screenshot | Copy and run | What to rename and which choices are built in |
| Dotfiles | Environment screenshot | Try one component | Overwrites and backup instructions |
| Course | Learning outcome | First exercise | Prerequisites, lesson order, solutions |
| Reference or curated list | Sections | Find a specific item | Selection criteria and how to contribute |

For portfolio work, state the context, your contribution, the result, and what you learned. Avoid implying adoption without evidence.

## Hardware and firmware

Open with a photo of the assembled device. Give the board revision, parts, wiring, flashing procedure, and a visible sign of success. Put relevant voltage, heat, or battery warnings before the affected step.

## Other contexts

- **Profile** — role, two to four projects with outcomes, and contact details.
- **Monorepo** — shared purpose, package table with links, and common development setup. Keep package details in their own READMEs.
- **Internal project** — owner, support channel, setup, deployment, and logs. Keep credentials out.
- **Archived project** — state status first and link to a replacement if one exists.
