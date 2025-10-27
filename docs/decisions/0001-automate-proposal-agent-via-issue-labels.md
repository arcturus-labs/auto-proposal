# Automate Proposal Agent Execution via GitHub Issue Labels

## Context and Problem Statement

The proposals agent currently requires manual triggering via `workflow_dispatch`, creating friction in the proposal generation workflow. Team members must manually navigate to GitHub Actions, select the workflow, and trigger it. This manual step delays the proposal generation process and reduces the likelihood of timely opportunity capture.

We need an automated mechanism to trigger the proposals agent when a consulting opportunity is identified, while maintaining control over when proposals are generated. The trigger mechanism should integrate naturally with existing team workflows and provide clear visibility into which opportunities are being processed.

## Decision Drivers

- **Reduce friction**: Minimize manual steps between opportunity identification and proposal generation
- **Leverage existing tools**: Use GitHub Issues as the natural interface for opportunity tracking (IssueOps pattern)
- **Maintain control**: Ensure proposals are only generated when explicitly requested, not automatically for all issues
- **Provide context**: Pass relevant issue information (title, description, metadata) to the agent
- **Enable visibility**: Make it easy to track which opportunities are being processed
- **Support iteration**: Allow team members to provide feedback and trigger re-generation
- **Align with workflow**: Integrate with how the team already tracks tasks and opportunities

## Considered Options

1. **Continue with manual workflow_dispatch triggers**
2. **Trigger on issue labeled "proposal" (IssueOps pattern)**
3. **Trigger on issue comments with specific command**
4. **Use external webhook/service (Zapier, n8n, etc.)**
5. **Trigger on issue creation in specific project board**

## Decision Outcome

Chosen option: "Trigger on issue labeled 'proposal'", because it provides the best balance of automation and control while leveraging GitHub's native capabilities.

### Consequences

- Good, because it eliminates manual workflow triggering steps
- Good, because GitHub Issues provide a natural interface for capturing opportunity details
- Good, because labels provide clear visual indication of processing status
- Good, because issue title and body can contain structured opportunity information
- Good, because it enables the IssueOps pattern, treating issues as workflow triggers
- Good, because no external services or dependencies are required
- Good, because the issue becomes a permanent record of the opportunity and generated proposal
- Neutral, because team members need to remember to apply the "proposal" label
- Bad, because issue content needs to be structured appropriately for the agent to process

### Confirmation

The implementation will be validated through:

- **Functional testing**: Create test issue with "proposal" label and verify workflow triggers
- **Data flow validation**: Confirm issue title, body, and metadata are correctly passed to agent
- **Agent execution**: Verify proposals agent receives and processes issue data correctly
- **Output verification**: Ensure generated proposals are captured and accessible
- **Error handling**: Test behavior when issue lacks required information
- **Monitoring**: Track workflow execution metrics and success rates

## Pros and Cons of the Options

### Continue with manual workflow_dispatch triggers

Keep the current implementation where team members manually trigger the workflow from GitHub Actions UI.

- Good, because it requires no implementation work
- Good, because it provides explicit control over every execution
- Neutral, because the workflow is already implemented and tested
- Bad, because it creates friction and delays in the proposal process
- Bad, because it requires navigating to GitHub Actions UI
- Bad, because it lacks connection between opportunities and workflow executions
- Bad, because there's no structured way to capture opportunity details

### Trigger on issue labeled "proposal" (IssueOps pattern)

Configure GitHub Actions to automatically trigger when an issue receives the "proposal" label.

- Good, because it automates the trigger mechanism
- Good, because issues provide structured input (title, body, labels, metadata)
- Good, because it enables the IssueOps pattern for workflow automation
- Good, because labels provide clear visual status indication
- Good, because issues create permanent records of opportunities
- Good, because it uses native GitHub features with no external dependencies
- Good, because multiple labels can be used for different agent workflows
- Good, because issue discussions enable collaboration and iteration
- Neutral, because requires creating/modifying issues for each opportunity
- Bad, because team members must remember to apply the correct label
- Bad, because requires defining structure for issue content

### Trigger on issue comments with specific command

Use issue comments like `/generate-proposal` to trigger the workflow.

- Good, because it provides explicit trigger control
- Good, because commands can include parameters
- Good, because it works well for iterative refinement
- Neutral, because it requires comment parsing logic
- Bad, because it's less discoverable than labels
- Bad, because it requires more complex workflow logic
- Bad, because comments don't provide the same visual status indication
- Bad, because it could be triggered accidentally by external contributors

### Use external webhook/service (Zapier, n8n, etc.)

Use an external automation service to trigger the workflow based on various events.

- Good, because it can integrate with multiple sources (Circleback, email, etc.)
- Good, because it provides more complex conditional logic
- Good, because it can aggregate data from multiple sources
- Neutral, because it provides additional transformation capabilities
- Bad, because it introduces external service dependencies
- Bad, because it adds cost and maintenance overhead
- Bad, because it increases complexity and potential failure points
- Bad, because it requires managing additional credentials and access
- Bad, because it's harder to debug and monitor

### Trigger on issue creation in specific project board

Automatically trigger when issues are added to a specific GitHub Projects board or column.

- Good, because project boards provide workflow visualization
- Good, because it can leverage board automation
- Neutral, because it integrates with project management workflows
- Bad, because it requires using GitHub Projects (additional tool)
- Bad, because it's less explicit than label-based triggering
- Bad, because project board events are less well-documented for Actions
- Bad, because it may not be as obvious which issues will trigger workflows

## More Information

### Related Workflows

This decision builds upon the existing reusable agent workflow (`_agent.yml`) which:
- Sets up Python environment with `uv`
- Installs Task runner
- Executes agent with `task run` command
- Requires `OPENROUTER_API_KEY` secret

### Implementation Timeline

- Initial implementation: Modify `proposal.yml` workflow to trigger on issue labeled event
- Testing phase: Validate with test issues and real opportunities
- Documentation: Update README with instructions for using the new trigger mechanism
- Review: Assess effectiveness after 2-4 weeks of usage

---

## AI-Specific Extensions

### AI Guidance Level

**Chosen level: Strict**

The implementation should follow the decision exactly as specified:
- Trigger only on `issues` event with `labeled` activity type
- Filter for the specific "proposal" label
- Pass issue data to the agent using the established pattern
- Maintain the existing reusable workflow structure

### AI Tool Preferences

- **Executing agent**: FastAgent (proposals agent) configured in `agents/proposals/`
- **Model**: OpenRouter API (Anthropic Claude Sonnet 4.5) as configured in `fastagent.config.yaml`
- **Input mechanism**: Issue content will be converted to a format the agent expects (likely modifying PROMPT.txt or passing as environment variable)

### Test Expectations

- Creating an issue and applying the "proposal" label should trigger the workflow within 30 seconds
- The workflow should receive issue data: `title`, `body`, `number`, `labels`, `user.login`
- The proposals agent should execute with issue context included in its input
- Workflow execution should be visible in GitHub Actions with clear indication of which issue triggered it
- Failed executions should be reported with actionable error messages
- The workflow should handle edge cases: empty issue body, very long descriptions, special characters

### Dependencies

- **Related workflows**:
  - `.github/workflows/_agent.yml` (reusable agent workflow)
  - `.github/workflows/proposal.yml` (proposals workflow, will be modified)
- **System components**:
  - `agents/proposals/agent.py` (FastAgent implementation)
  - `agents/proposals/PROMPT.txt` (agent instructions)
  - `agents/proposals/fastagent.config.yaml` (agent configuration)
  - `agents/proposals/Taskfile.yml` (task definitions)
- **External dependencies**:
  - OpenRouter API (for Claude Sonnet 4.5 access)
  - GitHub Actions (native platform)
  - FastAgent framework (MCP Agent)

### Timeline

- **Implementation deadline**: Within 1 week of ADR approval
- **First review**: 2 weeks after deployment
- **Revision triggers**:
  - Error rate exceeds 20% of triggered workflows
  - Team feedback indicates friction or confusion
  - New requirements emerge for proposal generation workflow
  - External integration needs arise (Circleback, Zapier, etc.)

### Risk Assessment

#### Technical Risks

- **Issue content structure**: Issue body may not contain sufficient structured information for the agent
  - *Mitigation*: Provide issue templates with required fields; agent should handle missing data gracefully

- **API rate limits**: GitHub Actions or OpenRouter API may have rate limits
  - *Mitigation*: Monitor usage; implement workflow concurrency limits if needed

- **Large issue content**: Very long issue descriptions may exceed agent context limits
  - *Mitigation*: Document content length guidelines; implement truncation with warning if needed

- **Workflow execution failures**: Agent may fail due to missing secrets, environment issues, or API errors
  - *Mitigation*: Comprehensive error handling and logging; notifications for failed workflows

#### Business Risks

- **False triggers**: Issues labeled accidentally could waste resources
  - *Mitigation*: Label permissions management; workflow that can be cancelled easily

- **Incomplete opportunities**: Team may create issues before gathering sufficient information
  - *Mitigation*: Issue template with required fields; agent prompts for missing information

- **Cost**: Each workflow execution consumes OpenRouter API credits
  - *Mitigation*: Monitor API usage; implement budget alerts; consider workflow approval step

### Human Review

- **Review required**: After implementation, before production use
- **Reviewers**:
  - Technical implementation: Repository maintainers
  - Workflow design: Team members who will use the feature
- **Approval criteria**:
  - Workflow triggers correctly on label application
  - Issue data is correctly passed to agent
  - Agent successfully processes test opportunities
  - Error handling is appropriate and informative
  - Documentation is clear and complete

### Feedback Log

*To be filled out after implementation:*

- **Implementation date**: TBD
- **Actual outcomes**: TBD
- **Challenges encountered**: TBD
- **Lessons learned**: TBD
- **Suggested improvements**: TBD

---

## Implementation Notes

### GitHub Actions Event Data

When an issue is labeled, the workflow receives:

```yaml
github.event.issue.title       # Issue title
github.event.issue.body        # Issue description
github.event.issue.number      # Issue number
github.event.issue.labels      # Array of label objects
github.event.issue.user.login  # User who created the issue
github.event.label.name        # The label that triggered the event
```

### Workflow Configuration

The workflow should be configured as:

```yaml
on:
  issues:
    types: [labeled]
  workflow_dispatch:  # Keep manual trigger option

jobs:
  proposals-agent:
    if: github.event.label.name == 'proposal'
    uses: ./.github/workflows/_agent.yml
    with:
      agent-name: proposals
      # Pass issue data to agent
    secrets:
      OPENROUTER_API_KEY: ${{ secrets.OPENROUTER_API_KEY }}
```

### Data Passing Strategy

The issue data needs to be passed to the proposals agent. Options:
1. Create a temporary PROMPT file with issue content
2. Pass as environment variables
3. Use workflow inputs to pass to the reusable workflow

The chosen approach should align with how the agent currently expects to receive input (currently via `PROMPT.txt` when using `task run`).

### Issue Template

Consider creating an issue template for proposal opportunities:

```markdown
---
name: Proposal Opportunity
about: Request proposal generation for a consulting opportunity
labels: proposal
---

## Company Information
- **Company Name**:
- **Industry**:
- **Contact**:

## Opportunity Details
- **Source**: [Circleback transcript / Meeting / Email / Other]
- **Key Stakeholders**:
- **Technical Challenges**:

## Context
[Paste relevant conversation transcript, meeting notes, or opportunity description]

## Special Instructions
[Any specific guidance for the proposals agent]
```

This template would guide users to provide structured information that the agent can process effectively.
