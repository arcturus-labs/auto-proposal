# Decision: Create Both Claude Code and FastAgent Workflow Options

## Context
The agentics project is adopting FastAgent as the primary framework for proposal generation workflows due to its modularity and cost efficiency. However, both Owen and John recognize value in having multiple workflow options available for comparison and learning purposes.

John is new to FastAgent and FastAPI, while Claude Code represents a more familiar, integrated approach. Creating both workflow options allows:
- Side-by-side comparison of outputs and approaches
- Learning opportunity to understand trade-offs between monolithic and modular designs
- Fallback option if one approach encounters issues
- Experimentation with different methods for different proposal types
- Validation that FastAgent delivers comparable or better results than Claude Code

The dual-workflow approach requires careful design to ensure both options can be triggered independently from GitHub issues and produce comparable outputs for evaluation.

## Alternatives Considered
- **FastAgent only**: Faster to implement but limits learning and comparison opportunities
- **Claude Code only**: Simpler but expensive and misses opportunity to explore modular approaches
- **Sequential implementation**: Build one first, then the other - delays comparison benefits
- **Hybrid approach**: Single workflow mixing both tools - creates unnecessary complexity
- **Multiple specialized workflows**: More than two options would dilute focus and increase maintenance

## Decision
Create two parallel workflow options in the agentics repository: one using Claude Code (Sonnet 4) and one using FastAgent. Both workflows will implement the same 4-phase proposal generation process (Search → Brainstorm → Draft → Publish) and be selectively triggered via GitHub issue labels or mentions.

Key aspects of this decision:
- Implement complete proposal workflow using Claude Code with Sonnet 4 model
- Implement equivalent workflow using FastAgent with modular agent architecture
- Design both workflows to accept the same input format (meeting transcript in GitHub issue)
- Generate comparable outputs (proposal drafts as pull requests)
- Enable selective triggering via labels (e.g., `workflow:claudeCode`, `workflow:fastAgent`) or mentions
- Document cost, execution time, and output quality for both approaches
- Use Claude Code workflow as baseline for validating FastAgent implementation
- John obtains Claude Code subscription to enable testing of both options

Workflow comparison criteria:
- Output quality and completeness
- Execution time
- Cost per workflow run
- Ease of debugging and iteration
- Flexibility for customization
- Transparency of intermediate steps

## Consequences
**Positive:**
- **Learning value**: Direct comparison teaches trade-offs between monolithic and modular approaches
- **Validation**: Claude Code provides baseline to validate FastAgent outputs
- **Flexibility**: Can choose appropriate workflow based on proposal complexity or budget
- **Risk mitigation**: Backup option if one workflow encounters issues
- **Experimentation**: Can test different approaches for different proposal types
- **Informed decisions**: Real data on cost and quality differences guides future direction
- **Documentation**: Comparison results help explain trade-offs to future users/clients

**Negative:**
- **Maintenance burden**: Two workflows require updates and testing when requirements change
- **Development time**: Building both workflows takes longer than single implementation
- **Subscription cost**: Requires John to pay for Claude Code subscription (~$20-30/month)
- **Potential confusion**: Users need to understand which workflow to trigger
- **Duplicated effort**: Some components may need reimplementation across both workflows
- **Divergence risk**: Workflows may drift if not kept synchronized with feature changes

## Date
2025-09-29