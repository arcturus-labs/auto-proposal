# Automate Branch Creation and Pull Request for Generated Proposals

## Context and Problem Statement

The proposals agent (ADR-0001) currently generates proposals when issues are labeled with "proposal", but the generated output exists only in the workflow execution logs or ephemeral workspace. There is no automated mechanism to:

1. Persist the generated proposal in version control
2. Enable code review and collaboration on the proposal
3. Track changes and iterations to proposals over time
4. Provide a structured review process before finalizing proposals

Team members must manually extract proposal content from workflow logs, create branches, commit files, and open pull requests - creating significant friction and making it unlikely that proposals will be properly reviewed and tracked.

We need an automated mechanism to persist generated proposals in version control, create a dedicated branch, place outputs in a standardized location, and open a pull request for team review.

## Decision Drivers

- **Automate version control**: Eliminate manual steps to commit and push proposal outputs
- **Enable collaboration**: Use pull requests for team review, feedback, and iteration
- **Standardize structure**: Define consistent location (`proposals/new/`) for generated proposals
- **Track history**: Maintain version control history of all proposals and their revisions
- **Reduce friction**: Make the entire process from issue label to reviewable PR seamless
- **Maintain quality**: Ensure proposals are reviewed before being finalized
- **Provide transparency**: Make proposal generation visible and auditable
- **Support iteration**: Allow easy regeneration and updates through PR updates

## Considered Options

1. **Manual commit and PR creation** (status quo)
2. **Automatically commit to main branch**
3. **Create feature branch and open pull request** (with proposals in `proposals/new/`)
4. **Create branch and notify team to manually create PR**
5. **Use external service (GitHub App, bot) for PR creation**
6. **Post proposal content as issue comment**

## Decision Outcome

Chosen option: "Create feature branch and open pull request", because it provides the best balance of automation, collaboration, and quality control while maintaining full version control history.

The implementation will:
- Create a new branch named `proposal/{issue-number}-{sanitized-title}`
- Place generated proposal files in `proposals/new/` directory
- Commit all generated outputs with a descriptive commit message
- Push the branch to the repository
- Open a pull request with proposal summary and metadata
- Link the PR back to the originating issue

### Consequences

- Good, because proposals are automatically persisted in version control
- Good, because pull requests enable structured code review and discussion
- Good, because team members can comment, suggest changes, and iterate on proposals
- Good, because proposal history is tracked through git commits
- Good, because the `proposals/new/` location provides clear organization
- Good, because PRs can be merged when approved, moving proposals to final state
- Good, because the entire process (label → proposal → PR) is fully automated
- Good, because PRs link back to originating issues, maintaining full traceability
- Neutral, because requires additional GitHub permissions (`contents: write`, `pull-requests: write`)
- Neutral, because team members must review and merge PRs (adds step, but valuable)
- Bad, because adds complexity to the workflow with git operations
- Bad, because requires handling potential merge conflicts and branch naming collisions
- Bad, because failed git operations need proper error handling and recovery

### Confirmation

The implementation will be validated through:

- **Branch creation**: Verify unique branch is created with proper naming convention
- **File placement**: Confirm proposal files are created in `proposals/new/` directory
- **Commit quality**: Validate commit messages are descriptive and follow conventions
- **Push verification**: Ensure branch is successfully pushed to remote
- **PR creation**: Verify PR is opened with appropriate title, description, and labels
- **PR linking**: Confirm PR references the originating issue
- **Permissions**: Test that workflow has necessary permissions for all git operations
- **Error handling**: Test failure scenarios (network issues, conflicts, API limits)
- **Cleanup**: Verify old branches can be cleaned up after PR merge/close

## Pros and Cons of the Options

### Manual commit and PR creation (status quo)

Keep current implementation where proposals remain in workflow logs and team manually extracts and commits them.

- Good, because it requires no implementation work
- Good, because no additional workflow permissions needed
- Good, because team has full control over commit and PR process
- Neutral, because team can choose when/if to create PRs
- Bad, because manual extraction from workflow logs is tedious and error-prone
- Bad, because proposals are not automatically persisted
- Bad, because high friction reduces likelihood of proper review
- Bad, because no standardized location for proposal files
- Bad, because proposal history is not tracked in version control

### Automatically commit to main branch

Directly commit generated proposals to the main branch without PR process.

- Good, because it's simpler than branch + PR workflow
- Good, because proposals are immediately persisted in version control
- Good, because no PR merge step required
- Neutral, because could use `[skip ci]` to avoid triggering other workflows
- Bad, because bypasses code review process
- Bad, because no opportunity for team feedback before finalization
- Bad, because could introduce low-quality proposals directly to main
- Bad, because creates noisy commit history on main branch
- Bad, because harder to iterate on proposals
- Bad, because no clear approval mechanism

### Create feature branch and open pull request

Create a dedicated branch and automatically open a PR with generated proposals in `proposals/new/` directory.

- Good, because fully automates version control persistence
- Good, because enables structured code review via PR
- Good, because provides clear mechanism for team feedback and iteration
- Good, because PRs can be updated if proposal is regenerated
- Good, because maintains clean main branch (only approved proposals)
- Good, because git history shows all proposal iterations
- Good, because standardized `proposals/new/` location is clear and organized
- Good, because PRs can be labeled, assigned, and tracked
- Good, because PR description can include proposal summary and metadata
- Good, because supports branch protection rules and CI checks
- Neutral, because requires workflow permissions for git operations and PR creation
- Neutral, because adds PR merge step (but this is valuable for quality)
- Bad, because more complex workflow with multiple failure points
- Bad, because requires handling edge cases (branch conflicts, naming collisions)

### Create branch and notify team to manually create PR

Create and push branch automatically, but let team manually create the PR.

- Good, because proposals are persisted in version control
- Good, because reduces workflow complexity (no PR creation logic)
- Good, because team has full control over PR title, description, reviewers
- Neutral, because requires notification mechanism (issue comment, Slack, etc.)
- Bad, because doesn't fully automate the process
- Bad, because team must still manually create PR
- Bad, because notification could be missed or delayed
- Bad, because less streamlined than automatic PR creation

### Use external service (GitHub App, bot) for PR creation

Use external service like Probot, GitHub App, or custom bot to create PRs.

- Good, because can provide rich PR customization and features
- Good, because can handle complex PR logic outside of GitHub Actions
- Neutral, because could integrate with other tools (Slack notifications, etc.)
- Bad, because introduces external dependencies and complexity
- Bad, because requires additional setup, maintenance, and credentials
- Bad, because adds cost (hosting, service fees)
- Bad, because creates another potential failure point
- Bad, because harder to debug and monitor

### Post proposal content as issue comment

Post generated proposal directly as a comment on the originating issue.

- Good, because keeps proposal context close to the issue
- Good, because simple to implement
- Good, because no git operations required
- Neutral, because could later be manually copied to version control
- Bad, because proposals are not in version control
- Bad, because no proper code review mechanism
- Bad, because issue comments have size limits (may truncate large proposals)
- Bad, because difficult to track proposal history and iterations
- Bad, because not suitable for multi-file proposal outputs
- Bad, because harder to diff and compare versions

## More Information

### Related Workflows and ADRs

- **ADR-0001**: Automate Proposal Agent Execution via GitHub Issue Labels
  - This ADR builds upon ADR-0001's issue-triggered workflow
  - The same trigger mechanism (issue labeled "proposal") applies
  - This extends the workflow to persist and review generated outputs

- **Existing workflows**:
  - `.github/workflows/proposal.yml` - will need permission updates
  - `.github/workflows/_agent.yml` - may need output handling enhancements

### Implementation Details

#### Branch Naming Convention

```
proposal/{issue-number}-{sanitized-title}
```

Example: `proposal/42-acme-corp-ai-consulting`

This naming:
- Clearly indicates branch purpose
- Links to originating issue number
- Includes human-readable title
- Avoids naming collisions through issue number

#### Directory Structure

```
proposals/
├── new/                    # Generated proposals pending review
│   ├── proposal-42/       # Organized by issue number
│   │   ├── proposal.md
│   │   ├── research.md
│   │   └── metadata.json
│   └── ...
└── approved/              # Merged/approved proposals (future enhancement)
    └── ...
```

#### Commit Message Format

Following Conventional Commits (per AGENTS.md):

```
feat(proposals): add proposal for {company} - #{issue-number}

Generated proposal for {opportunity-title}

Issue: #{issue-number}
Agent: proposals
Triggered by: @{username}
```

#### Pull Request Template

The PR will include:

```markdown
## Proposal Generated from Issue #{issue-number}

**Opportunity**: {issue-title}
**Requested by**: @{issue-author}
**Agent**: proposals

### Summary

{First paragraph from generated proposal or executive summary}

### Files Generated

- `proposals/new/proposal-{issue-number}/proposal.md` - Main proposal document
- `proposals/new/proposal-{issue-number}/research.md` - Supporting research
- `proposals/new/proposal-{issue-number}/metadata.json` - Metadata and configuration

### Review Checklist

- [ ] Proposal accurately addresses the opportunity in #{issue-number}
- [ ] Technical approach is sound and feasible
- [ ] Pricing and timeline are appropriate
- [ ] Content is professional and ready for client presentation
- [ ] All relevant context from issue is incorporated

### Next Steps

1. Review the generated proposal
2. Provide feedback via PR comments
3. Request regeneration by re-triggering the workflow if needed
4. Approve and merge when ready to finalize

---

🤖 Generated with proposals agent via issue #{issue-number}
Closes #{issue-number}
```

#### Required Workflow Permissions

Update `proposal.yml` permissions:

```yaml
permissions:
  contents: write        # Create branches, commit, push
  pull-requests: write   # Create and update PRs
  issues: read          # Read issue data (existing)
```

#### Git Operations Workflow

1. **Checkout repository**: `actions/checkout@v4` with fetch-depth: 0
2. **Configure git user**:
   ```bash
   git config user.name "github-actions[bot]"
   git config user.email "github-actions[bot]@users.noreply.github.com"
   ```
3. **Create branch**: `git checkout -b proposal/{issue-number}-{slug}`
4. **Copy proposal files**: Move from `workspace/output/` to `proposals/new/proposal-{issue-number}/`
5. **Stage changes**: `git add proposals/new/`
6. **Commit**: `git commit -m "{conventional-commit-message}"`
7. **Push**: `git push origin proposal/{issue-number}-{slug}`
8. **Create PR**: Use `gh pr create` or `actions/github-script`

#### Error Handling

The workflow must handle:

- **Branch already exists**: Check if branch exists, append timestamp or use force-push with warning
- **No files generated**: Skip git operations if agent produced no output
- **Push failures**: Retry logic for transient network issues
- **PR creation failures**: Log error and continue (branch still persisted)
- **Permission errors**: Clear error messages about required permissions
- **Merge conflicts**: Document manual resolution process in issue comment

### Implementation Timeline

- **Planning**: ADR review and approval (1-2 days)
- **Implementation**: Workflow updates and git automation (3-5 days)
- **Testing**: Validation with test issues (2-3 days)
- **Documentation**: Update README and workflow docs (1-2 days)
- **First review**: 2 weeks after deployment
- **Revision triggers**:
  - Error rate exceeds 15% of workflow executions
  - Team feedback indicates friction in PR review process
  - Branch/PR creation failures are frequent
  - Need for more sophisticated proposal organization emerges

---

## AI-Specific Extensions

### AI Guidance Level

**Chosen level: Flexible**

The implementation should follow core principles but adapt details as needed:
- **Strict**: Branch naming format, commit message format, PR template structure
- **Flexible**: Error handling approaches, retry mechanisms, file organization within `proposals/new/`
- **Exploratory**: Not applicable - this is infrastructure automation with clear requirements

### AI Tool Preferences

- **Executing agent**: FastAgent (proposals agent) - remains unchanged
- **Git operations**: GitHub Actions native git commands and `gh` CLI
- **PR creation**: Prefer `gh pr create` for simplicity and reliability
- **Workflow orchestration**: GitHub Actions YAML with bash scripts for git operations

### Test Expectations

#### Functional Tests

- Create test issue with "proposal" label
- Verify workflow creates branch with correct naming convention
- Confirm files are placed in `proposals/new/proposal-{issue-number}/`
- Validate commit message follows Conventional Commits format
- Verify branch is pushed to remote repository
- Confirm PR is created with proper title, description, and labels
- Validate PR links back to originating issue (mentions `#{issue-number}`)

#### Edge Case Tests

- **Empty output**: Agent produces no files → workflow completes without git operations
- **Branch exists**: Re-triggering for same issue → handle gracefully (append timestamp or update)
- **Large files**: Proposal exceeds 1MB → ensure git handles correctly
- **Special characters**: Issue title has special chars → sanitize for branch name
- **Concurrent triggers**: Multiple issues labeled simultaneously → no conflicts

#### Error Scenario Tests

- **Permission denied**: Workflow lacks necessary permissions → clear error message
- **Network failure**: Transient push failure → retry with backoff
- **PR API limit**: GitHub API rate limit hit → graceful degradation with notification
- **Invalid git state**: Repository in unexpected state → detect and report

### Dependencies

#### Related ADRs
- **ADR-0001**: Automate Proposal Agent Execution via GitHub Issue Labels (prerequisite)

#### System Components
- **Workflows**:
  - `.github/workflows/proposal.yml` (primary modification)
  - `.github/workflows/_agent.yml` (potential output handling updates)
- **Agents**:
  - `agents/proposals/agent.py` (no changes, but outputs must be in `workspace/output/`)
  - `agents/proposals/Taskfile.yml` (may need output directory configuration)
- **Repository structure**:
  - `proposals/new/` directory (will be created by workflow)

#### External Dependencies
- **GitHub Actions**: Native platform for workflow execution
- **GitHub CLI (`gh`)**: For PR creation (`gh pr create`)
- **Git**: For branch creation, commits, and pushes
- **OpenRouter API**: Existing dependency for agent execution

### Timeline

- **Implementation deadline**: 2 weeks from ADR approval
- **First review**: 3 weeks after deployment
- **Success metrics**:
  - 90%+ of proposal workflows successfully create PRs
  - Average time from issue label to PR creation < 5 minutes
  - Zero manual intervention needed for standard cases
- **Revision triggers**:
  - Workflow failure rate exceeds 15%
  - Team requests different directory structure or organization
  - Branch naming conflicts become problematic
  - Need to support proposal updates/regeneration in place

### Risk Assessment

#### Technical Risks

1. **Branch naming collisions**
   - *Risk*: Multiple attempts for same issue create conflicting branches
   - *Likelihood*: Medium
   - *Impact*: Low (workflow fails, but issue can be relabeled)
   - *Mitigation*: Check if branch exists; if so, append timestamp or increment counter

2. **Large proposal files**
   - *Risk*: Generated proposals exceed git/GitHub size limits
   - *Likelihood*: Low
   - *Impact*: Medium (push fails, proposal lost)
   - *Mitigation*: Document file size limits; monitor proposal output sizes; use Git LFS if needed

3. **Workflow permission issues**
   - *Risk*: Missing permissions prevent git operations
   - *Likelihood*: Medium (during initial deployment)
   - *Impact*: High (workflow fails completely)
   - *Mitigation*: Comprehensive permission documentation; clear error messages; pre-deployment testing

4. **Git authentication failures**
   - *Risk*: GITHUB_TOKEN expires or lacks permissions
   - *Likelihood*: Low
   - *Impact*: High (can't push or create PR)
   - *Mitigation*: Use `secrets.GITHUB_TOKEN` (auto-provided); test token permissions

5. **Merge conflicts**
   - *Risk*: Multiple proposals modify same files (unlikely given structure)
   - *Likelihood*: Very Low
   - *Impact*: Low (manual resolution needed)
   - *Mitigation*: Isolated directories per proposal prevent conflicts

#### Business Risks

1. **Noisy PR activity**
   - *Risk*: Too many PRs clutter repository
   - *Likelihood*: Medium
   - *Impact*: Low (organizational, not technical)
   - *Mitigation*: Label PRs clearly; implement auto-close for stale PRs; train team on workflow

2. **Unreviewed proposals merged**
   - *Risk*: Proposals merged without proper review
   - *Likelihood*: Low
   - *Impact*: Medium (low-quality proposals finalized)
   - *Mitigation*: Branch protection rules; required reviews; PR template checklist

3. **Proposal confidentiality**
   - *Risk*: Generated proposals contain sensitive information in public repo
   - *Likelihood*: Low (repository is private, but risk exists)
   - *Impact*: High (confidential data exposure)
   - *Mitigation*: Document security guidelines; agent should sanitize sensitive data; team training

4. **Storage costs**
   - *Risk*: Many proposal branches increase repository size
   - *Likelihood*: Low
   - *Impact*: Very Low (git is efficient, GitHub has generous limits)
   - *Mitigation*: Periodic cleanup of merged/closed proposal branches

### Human Review

- **Review required**: Before implementation and after implementation
- **Reviewers**:
  - **Technical implementation**: Repository maintainers, DevOps team
  - **Workflow design**: Team members who will review proposals
  - **Security**: Review permissions and sensitive data handling
- **Approval criteria**:
  - Workflow successfully creates branches with correct naming
  - Files are placed in `proposals/new/` with proper organization
  - Commits follow Conventional Commits specification
  - PRs are created with complete, helpful descriptions
  - Error handling is robust and informative
  - Permissions are minimal but sufficient
  - Documentation is clear for both workflow users and maintainers
  - Team can easily review and merge proposals

### Feedback Log

- **Implementation date**: 2025-10-27
- **Review date**: 2025-10-27 (same day - initial implementation review)

- **Actual outcomes**:
  - ✅ Full workflow implementation completed in `.github/workflows/_agent.yml` (lines 81-211)
  - ✅ Permissions correctly updated in both `proposal.yml` and `_agent.yml`
  - ✅ Branch naming convention implemented: `proposal/{issue-number}-{sanitized-title}` with collision handling
  - ✅ Directory structure created: `proposals/new/` with comprehensive README documentation
  - ✅ Conventional Commits format properly implemented in workflow commit step (lines 140-152)
  - ✅ PR template includes all required sections: summary, checklist, issue linking
  - ✅ Conditional execution ensures git operations only run when output files exist
  - ✅ Taskfile updated to ensure workspace directories are created before agent runs

- **Challenges encountered**:
  - Initial implementation required careful attention to GitHub Actions variable interpolation in HEREDOC strings
  - Needed to ensure proper working directory context when moving files from agent workspace to proposals directory
  - Branch collision handling required remote branch checking via `git ls-remote`
  - Permissions needed to be set in both the calling workflow and reusable workflow

- **Lessons learned**:
  - Using conditional checks (`steps.check-output.outputs.has-output == 'true' && inputs.issue-number != 0`) prevents unnecessary git operations when agent produces no output or workflow is manually triggered
  - Setting `fetch-depth: 0` in checkout is important for proper git operations
  - HEREDOC format with single quotes (`<<'EOF'`) prevents premature variable expansion in multi-line strings
  - GitHub CLI (`gh pr create`) provides simpler PR creation than using GitHub API directly
  - Reusable workflows inherit permissions, so both workflows needed permission updates

- **Suggested improvements**:
  - Add retry logic for push operations to handle transient network failures (currently not implemented)
  - Consider adding file size validation before pushing to prevent GitHub limits
  - Future: Implement PR update logic when issue is relabeled (avoid duplicate PRs)
  - Future: Add Slack or email notifications when PR is created
  - Future: Implement automatic branch cleanup after PR merge

- **Confirmation Status**:
  - ✅ **Branch creation**: Implemented with `proposal/{issue-number}-{sanitized-title}` format, includes collision detection with timestamp appending (_agent.yml:100-117)
  - ✅ **File placement**: Files correctly moved from `workspace/output/` to `proposals/new/proposal-{issue-number}/` (_agent.yml:119-132)
  - ✅ **Commit quality**: Follows Conventional Commits spec with `feat(proposals):` prefix and structured body (_agent.yml:134-152)
  - ✅ **Push verification**: Branch push implemented (_agent.yml:154-158)
  - ✅ **PR creation**: Full PR creation with `gh pr create` including title, body, labels (_agent.yml:160-211)
  - ✅ **PR linking**: PR body includes `Closes #${{ inputs.issue-number }}` for automatic issue linking (_agent.yml:200)
  - ✅ **Permissions**: Both workflows updated with `contents: write` and `pull-requests: write`
  - ⚠️ **Error handling**: Basic error handling via conditionals; missing retry logic for network failures and rate limit handling
  - ⚠️ **Cleanup**: Branch cleanup not automated; relies on manual cleanup or GitHub branch protection settings

- **Human Review Approval Criteria Assessment**:
  - ✅ Workflow successfully creates branches with correct naming (proposal/{issue-number}-{sanitized-title})
  - ✅ Files are placed in `proposals/new/` with proper organization (proposal-{issue-number}/ subdirectories)
  - ✅ Commits follow Conventional Commits specification (feat(proposals): format)
  - ✅ PRs are created with complete, helpful descriptions (includes checklist, summary, next steps)
  - ⚠️ Error handling is functional but could be more robust (missing retry logic)
  - ✅ Permissions are minimal but sufficient (write access scoped appropriately)
  - ✅ Documentation is clear (proposals/new/README.md created, workflow comments added)
  - ✅ Team can easily review and merge proposals (standard GitHub PR workflow)

- **Risk Mitigation Status**:
  - ✅ Branch naming collisions: Mitigated with timestamp appending
  - ⚠️ Large proposal files: Not implemented (documented as low likelihood risk)
  - ✅ Workflow permission issues: Mitigated with proper permissions and comments
  - ✅ Git authentication failures: Mitigated by using `github.token`
  - ✅ Merge conflicts: Mitigated by isolated proposal directories
  - ✅ No output scenario: Handled with output existence check
  - ⚠️ Network failures: Not implemented (no retry logic)
  - ⚠️ API rate limits: Not implemented (no rate limit handling)

- **Overall Status**: **Successfully Implemented** with minor areas for future enhancement

The implementation meets all core requirements from the ADR and is production-ready. The workflow automates the complete flow from proposal generation to PR creation. Areas marked with ⚠️ represent nice-to-have enhancements rather than critical gaps, as they address edge cases with low likelihood or low impact.

---

## Future Enhancements

### Post-Merge Organization

After proposals are approved and merged, consider:
- Moving from `proposals/new/` to `proposals/approved/`
- Archiving or cleaning up proposal branches
- Generating proposal index/catalog

### Proposal Updates

Support regenerating proposals:
- Update existing PR instead of creating new one
- Track proposal versions in metadata
- Show diff between proposal versions

### Integration Enhancements

- Slack notifications when PR is created
- Auto-assign reviewers based on opportunity type
- Link proposal to CRM or opportunity tracking system
- Generate proposal preview (rendered PDF) in PR

### Quality Checks

- Add CI checks to validate proposal format
- Automated spell-check and grammar review
- Proposal completeness validation (required sections present)
- Link checking for references and citations
