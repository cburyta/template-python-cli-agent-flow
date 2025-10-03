
# Plan before you prompt

A structured approach to AI development

---

## Overview

1. Plan First Approach
2. Environment Configuration and Project Structure
3. Cursor Rules Configuration
4. Context Management Strategy
5. Q&A

---

## Plan before you prompt
- Consider how you work via task based flows
- Think how AI tools can fit in
- Understand ways to control the agent

---

### Consider a common task based flow
- define the task (read a ticket or slack request)
- plan the approach (even if you just think about it)
- iterate
- validate

_I'll be sharing some of my flow after tickets are defined, around the iteration stages._

---

## Plan first approach
- Important to clarify scope
- How to avoid more time writing prompts
- Attention shift - from coding - to clarifying

---

### Detailed prompts
Most start here...
- Full context in the prompt
- Sometimes, building a library of "prompts" to re-used

---

#### Works well for
- small ad-hoc requests
- questioning the code (rubber duck debugging)

"Ask mode" is a great way to get a feel for how these agents operate

---

```markdown
What is the source of column A and B in table N, verify the upstream tables by reviewing the SQL migrations.

I'm seeing X data resulting from Y command... but I expect to see no X data. What might be the cause?
```

---

#### Limit of Ad-Hoc prompts
- lots of typing
- prompt engineering distracts from code engineering
- usually hard to manage resulting code
- context overload (us humans, not the agent)

---

#### Example prompt
Consider the results if this was the only context in a Prompt

```markdown
Review the application code. Look to the process-data task specifically.

We need to add a new flag to allow a user to tag the data. This will be called via the CLI commands. It will not always be used.

Feature requirements
- The tag should be seen in the output shown at the end of the command run
- Users should be able to pass the tag in with a new `--tag` option

Unit tests
- Ensure there is a unit test created when adding new features
- Ensure there is a unit test created when fixing a bug to prevent regressions
- Ensure there is a data set created
- Use Pytest fixtures for sample data in the file

Concise tests
- Create the smallest minimal tests possible
- Strive to ensure tests are easy to read and maintain
- Prefer simplicity over complex reuse patterns in tests
- When possibile reuse fixtures for tests
- If fixtures are reused, move the fixture into the global `conftest.py`

```

---

### Prompt goals
- small minimal prompts
- automate high level flows

---

#### Example prompt
A bit smaller...
```markdown

Create a plan to implement the following feature

Update the process-data task command.

Add an option to allow a user to tag the data. This will be called via the CLI commands. It will not always be used.

Feature requirements
- log the use of the option in the command output
- Users should be able to pass the tag in with a new `--tag` option

```

---

#### Even less typing

Plan first
```markdown
/create-plan Add an option to the process-data command, allowing a user to supply an optional tag. The tag should be included in the commands output.
```

We create a plan to review before coding
```markdown
/implement-plan @add-tag-option.md
```

---

## Environment Configuration and Project Structure

---

### A note: Context
Have you heard anyone say something like this about AI?
_"It worked well for a while, but not great over time"?_

**Context**
- the memory
- when context is full, the agent becomes bad

**Modes**
- Ask - rubber duck debugging
- Agent - code edits

---

### Control context
Be aware of what info is going into the Agents memory.

Cursor specific constructs
- `@` reference files (whole codebase, specific directories)
- `@` reference rules (guidelines, etc.)
- `/` initiate commands (similar to rules in many ways)

Others have similar
Jetbrains agent Junie has `.junie/guidelines.md`, and I've had success with this process in that IDE telling it there how to track progress.

Industry is may even trend towards `AGENTS.md` files.

---

## Well suited starting points

My hope for you is to jumpstart...
- minor bug fix's
- small features
- updating documentation
- updating unit tests
- starting unit tests

---

## Cursor Rules Configuration

---

```bash
# reset
git checkout 0-main-snapshot
git checkout 1-bugfix-type-check
git checkout 2-bugfix-pre-commit
git checkout 3-feat-avg
```

---

## Demo
Some examples to walk through the following...

**Logistical**
- Setup general guidelines
- Add a new command to help draft new requests

**Bugfix**
- The pre-commit flow is broken

**Tasks**
- Support the ability to calculate averages from a CSV and output to the screen

---

### Cursor folder
Note how Cursor rules work
<https://cursor.com/docs/context/rules>
- Project rules
- User Rules
- Team Rules
- AGENTS.md

---

#### Folder structure
`tree .cursor`
```
.cursor
├── commands
│   ├── create-plan.md
│   ├── implement-plan.md
│   └── review-solution.md
└── rules
    ├── general-rule.mdc
    ├── python-api/
    ├── python-cli/
    └── task-flow.mdc
```

---

#### General `guidelines` rule
`touch .cursor/rules/general-guidelines.mdc`
```
Review the current codebase, update the @general-guidelines.mdc to include any info that is helpful to understand and guide project development.
```

---

#### Helpful `create-plan.md` command
Create a command file that - when used - will result in a plan document in `.tasks/planning`

This is a prompt that will help create the plan command.
```markdown
Create a new cursor command, named planning.

This command should document the process to create a detailed plan to prepare for implementation.

It should cover asking questions to gain clairty for the plan, adding checks to test the app, and ensuring best practices, clean and concise code standards are followed.

Ensure the plans will be created with code examples of expected chagnes, and files listed that are expected to be created or updated.
```

---

#### Command for `new-requests`
Create command that - when used - results in a file to note the basic info to start planning. (Maybe a better name is `new-ticket` or `new-issue` since it will have a similar structure to a Jira ticket or GIthub issue.)

For this, we could create the command just by creating the file directly.
`touch .cursor/commands/new-request.md`
```markdown
# New request command

Setup a template to define a new request.

- Do not start planning, and do not start implementation
- Create a new file (named based on the request) in `.tasks/requests`
- Use the following as a template for the new file
- Add a reasonable description (based on the request) as an initial starting point
- The filename should be prefixed with `bugfix-` or `feature-`, ask if it is not clear

--- Template below ---

# Overview

__Add description here__

## Plan
-

## Success metrics
-

```

---

### Task files
Track context in plan files from planning through complete.

This is the core bit to the flow. The commands to plan and implement just need a small block to tell the agent to keep these file updated and in the right folder.

Example... (and personally I have this in my user scoped `~/.gitignore` to be ignored.)
```
.tasks
├── completed
│   ├── feature-average-command-plan.md
│   ├── feature-process-average-command-plan.md
│   └── type-check-fix-plan.md
├── in-progress
│   └── process-average-plan.md
├── planning
│   └── bugfix-pre-commit-plan.md
└── requests
    ├── bugfix-pre-commit.md
    ├── bugfix-type-check.md
    ├── feature-average-command.md
    ├── feature-env-info-check.md
    ├── feature-goodbye-prompt.md
```

---

### How to use this process
1. setup the create plan and implement plan commands, ensuring those 2 commands define how you want the agent to approach coding
2. prompt the agent, and reference the `/create-plan`, telling it at least
	1. the problem or desired feature
	2. the known assumptions
	3. the goals, clear ways to define if the bug is fixed, or feature is implemented
3. READ and review the plan, tweak as needed
	1. it may be worth building out these plans with team members input
	2. i sometimes find it helpful to planning multiple features/fixes
	3. don't be afraid to break large plans out to multiple plans
4. when ready to start
	1. checkout a feature branch
	2. run the `/implement-plan referencing the @.task/planning/plan-file-to-implement.md`

From here, the agent will dig in, and if your implementation and plan document is complete... the agent will cover a large portion of changes. This should include tests and a summary of the updates at the end.

---

## Examples

---

### Bug fix request
A couple samples

#### Fix `make type-check` errors
`git checkout 0-main-snapshot`
```
/create-plan Need to be able to run the `make type-check` command, and have no errors.
```

---

#### Fix the `pre-commit` command
`git checkout 1-bugfix-type-check`
```
/new-request Need to fix the pre-commit
```
Review the resulting file created in `.tasks/requests`
```
/create-plan @bugfix-pre-commit.md
```

---

### Feature planning and implementation
Sample of creating a new feature to calculate averages in a CSV file and output to the screen.

`git checkout 2-bugfix-pre-commit`
```
/new-request Need to build the process average command
```

Make sure to tune the file created in `.tasks/requests`, then have the agent create a detailed plan.
- ensure we use `rich.table` to output the results
- ensure the sample data has enough rows to calculate averages from
```
/create-plan @feature-average-command.md
```

Once we're happy with the detailed plan, proceed with the implement-plan command.
```
/implement-plan @feature-average-command-plan.md
```

---

### Take-aways
This flow should get you to a place where
1. You're able to leverage the agent consistant
2. Faster time to become productive with an agent
3. Understand how contexts impact agent output
4. Consistant results you can repeat

---
