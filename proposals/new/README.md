# Proposals - New

This directory contains generated proposals that are pending review.

## Structure

Each proposal is organized in its own subdirectory:

```text
proposals/new/
├── proposal-{issue-number}/
│   ├── proposal.md          # Main proposal document
│   ├── research.md          # Supporting research
│   └── metadata.json        # Metadata and configuration
└── ...
```

## Workflow

1. **Generation**: When a GitHub issue is labeled with "proposal", the proposals agent automatically:
   - Analyzes the opportunity
   - Conducts research
   - Generates proposal materials
   - Creates a branch named `proposal/{issue-number}-{title}`
   - Places files in `proposals/new/proposal-{issue-number}/`
   - Opens a pull request for review

2. **Review**: Team members review the generated proposal via the pull request:
   - Verify accuracy and completeness
   - Provide feedback via PR comments
   - Request regeneration if needed

3. **Finalization**: Once approved:
   - Merge the pull request
   - Proposals move from pending to approved state
   - Branch can be deleted

## Reference

- **ADR-0001**: Automate Proposal Agent Execution via GitHub Issue Labels
- **ADR-0002**: Automate Branch Creation and Pull Request for Generated Proposals
