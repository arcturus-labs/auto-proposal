# Decision: Manual Workflow Triggering via GitHub Issues

## Context
The agentics project aims to automate proposal generation from meeting transcripts. While full automation through Circleback → Zapier → GitHub Actions is technically possible, John Berryman needs to understand each step of the workflow before committing to full automation.

Starting with manual triggering allows John to:
- Understand the workflow process by actively participating in each step
- Verify transcript quality before processing
- Control when workflows run rather than automatic execution
- Test and compare different workflow approaches (Claude Code vs. FastAgent)
- Build confidence in the system before automating

The manual approach requires a simple, reliable method for John to trigger workflows on demand without requiring technical setup or command-line tools.

## Alternatives Considered
- **Full Circleback automation from start**: Would bypass John's learning process and reduce understanding of workflow mechanics
- **Command-line triggering**: Requires technical setup and doesn't integrate with existing GitHub workflow
- **Web interface or API calls**: Adds unnecessary complexity and infrastructure
- **Email-based triggering**: Less integrated with GitHub and harder to track
- **Manual file commits**: More complex than issue-based triggering and harder to organize

## Decision
Implement manual workflow triggering by having John copy-paste meeting transcripts into GitHub issues. Workflows will be triggered either by applying specific labels to the issue or by mentioning a workflow name within the issue body.

Key aspects of this decision:
- John creates a new GitHub issue and pastes the meeting transcript into the issue body
- Workflow selection is done via either:
  - Applying a label to the issue (e.g., `workflow:fastAgent`, `workflow:claudeCode`)
  - Mentioning a workflow name in the issue (specific syntax to be determined)
- GitHub Actions monitors for these triggers and executes the appropriate workflow
- Results are returned as pull requests linked to the originating issue
- This approach serves as the starting point before potential future automation

## Consequences
**Positive:**
- **Learning opportunity**: John actively participates in and understands each workflow execution
- **Quality control**: John can review transcripts before processing and catch any issues
- **Flexibility**: Easy to test different workflows and approaches
- **Low technical barrier**: Uses familiar GitHub interface without command-line tools
- **Organized tracking**: Issues provide clear record of workflow executions and results
- **Simple integration**: GitHub Actions naturally integrate with issue events

**Negative:**
- **Manual effort**: Requires John to copy-paste transcripts for each meeting
- **Not real-time**: Delay between meeting completion and workflow execution
- **Potential inconsistency**: Manual process may lead to formatting variations
- **Extra step**: Adds manual step compared to full automation
- **Trigger mechanism pending**: Specific label names or mention syntax still to be finalized

## Date
2025-09-29