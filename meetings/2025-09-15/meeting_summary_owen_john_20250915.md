# 30 Min Meeting between Owen Zanzal and John Berryman

**Date:** 2025-09-15T17:00:33.844Z  
**Participants:** Owen Zanzal, John Berryman

## Summary

Owen demonstrated his pairing consultancy concept using John's proposal automation workflow as a test case—they'll build GitHub Actions automation that analyzes CircleBack transcripts and generates consulting proposals. Technical approach starts with powerful agents like Claude Opus, then decomposes into cheaper, purpose-built workflows using JSON schemas to define output artifacts.

They agreed on 30-minute sessions every 2-3 weeks with Owen doing development work between sessions. John shared his GitHub handle and will receive repo access to collaborate on the workflow implementation.

### Pairing Consultancy Concept

Owen's business model involves pairing with developers at client organizations to build AI automation workflows using their existing tools and platforms. Owen works with Click2Mail using a similar approach—2 sessions per week for the next month pairing with their developer who has database access.

The pairing process itself is the product/service, with the end goal of giving clients both a working automation and the framework to build more workflows independently. John serves as a test client to help Owen validate and refine this consultancy approach.

### Proposal Automation Workflow

System will automatically detect consulting opportunities from CircleBack conversation transcripts and generate customized proposals. Trigger flow: CircleBack transcript → Zapier → GitHub issue creation → GitHub Actions execution.

Owen created a detailed workflow document covering John's requirements including company research, proposal generation, and human oversight before delivery. John suggested using GitHub pull requests and comments for feedback instead of external tools like Google Docs.

### Technical Implementation Approach

Platform choice: GitHub Actions as the execution engine since John prefers tools that integrate with source control. Agent framework options: Claude Code (easy implementation) or [Fast Agent](https://medium.com/devops-ai/fast-agent-the-mcp-native-framework-for-smarter-ai-workflows-5d7224278a7d) (MCP-first framework following Anthropic's agent best practices).

Architecture strategy: Start with one powerful agent using expensive models like Opus, then decompose into specific tasks using cheaper models with constrained context windows. Using [Artifact First approache to agentic workflows](https://medium.com/devops-ai/the-artifact-first-approach-to-ai-workflows-9fcd49e15b0b), JSON schemas define output artifacts and serve as structured prompts—Owen showed examples of meeting summary schemas that reduce hallucination and ensure consistent formatting using.

### Business Model Clarification

Owen confirmed there's no proprietary platform—he meets clients where they're comfortable using their existing tools (GitHub, n8n, etc.). Revenue model is consultancy-based, charging by the hour and potentially maintenance.

Owen plans to publish successful workflow patterns publicly while keeping client-specific implementations private. John clarified his current proposal process is semi-manual/semi-AI, so this automation would be valuable but not critical.

## Decisions

- Agreed to proceed with building the proposal automation workflow as a test case for Owen's pairing consultancy concept
- Decided on 30-minute sessions every 2-3 weeks as the meeting cadence, with Owen doing development work between sessions
- Chose GitHub Actions as the execution platform since John prefers tools that integrate with source control
- Selected CircleBack transcript → Zapier → GitHub issue → GitHub Actions as the trigger flow architecture
- Decided to use GitHub pull requests and comments for feedback instead of external tools like Google Docs
- Agreed that John will serve as a test client to help Owen validate and refine the consultancy approach
- Determined that Owen's business model is consultancy-based without a proprietary platform, meeting clients where they're comfortable
- Decided to start with powerful agents like Claude Opus and then decompose into cheaper, purpose-built workflows
- Agreed to use JSON schemas to define output artifacts and serve as structured prompts for consistent formatting

## Actions

- **John Berryman:** Share GitHub handle and receive repo access for collaboration
- **Owen Zanzal:** Invite John to the workflow repository and grant access
- **Owen Zanzal:** Schedule next 30-minute session in 2-3 weeks
- **Owen Zanzal:** Continue development work on the proposal automation workflow between sessions
- **Owen Zanzal:** Create JSON schema for proposal format based on John's example proposal
- **Owen Zanzal:** Set up CircleBack → Zapier → GitHub Actions integration workflow
- **Owen Zanzal:** Research and prepare agent framework options (Claude Code vs Fast Agent) for next session
- **John Berryman:** Consider alternative workflows that might be more valuable if proposal automation isn't critical
- **Owen Zanzal:** Review and potentially simplify the verbose JSON schema generated for proposals