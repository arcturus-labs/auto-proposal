# Decision: Use FastAgent for Proposal Generation Workflows

## Context
The agentics project requires an agent framework to automate proposal generation from meeting transcripts. The workflow involves multiple phases (Search → Brainstorm → Draft → Publish) with different types of tasks including external research, file processing, content generation, and structured output creation.

Two primary approaches were considered:
1. **Claude Code with Sonnet 4**: Powerful all-in-one solution but expensive (~$23 per session) and monolithic
2. **FastAgent**: Modular agent framework allowing specialized agents for different tasks with cost control

Key requirements for the framework:
- Support for multi-phase workflows with different task types
- Ability to run agents in parallel for efficiency
- Cost-effective for repeated use in proposal generation
- Modular design allowing specialized agents for specific tasks
- Transparency in tool usage and workflow execution
- Integration with GitHub Actions for automation

FastAgent (https://fast-agent.ai/) is an open-source Python library designed for creating sophisticated AI agents and workflows with support for multi-modal inputs, MCP server integration, and advanced agent patterns based on research principles.

## Alternatives Considered
- **Claude Code (Sonnet 4)**: Powerful but expensive ($23/session), monolithic design less suitable for modular task decomposition, though useful for comparison testing
- **LangChain**: Popular but criticized for excessive abstraction that hides important workflow details
- **Custom agent implementation**: Would require significant development time and reinventing solved problems
- **AutoGPT/BabyAGI**: Less mature frameworks with limited production readiness
- **Single large model approach**: Simpler but expensive and less controllable for complex multi-phase workflows

## Decision
Adopt FastAgent as the primary framework for implementing proposal generation workflows in the agentics project. FastAgent will be used to build modular agents that handle different phases of the proposal workflow, with specialized agents for searching, brainstorming, drafting, and publishing.

Key aspects of this decision:
- Use FastAgent's modular architecture to split workflows into specialized agents
- Leverage smaller, cost-effective models (like GPT-3.5 and Nano) for specific tasks
- Reserve expensive models (GPT-4/5) only for final grading and quality assessment
- Implement fan-out patterns where agents run tasks in parallel before combining results
- Generate human-readable markdown reports from structured JSON outputs
- Integrate FastAgent with GitHub Actions for automated workflow execution
- Maintain Claude Code option for comparison testing and learning

Technical implementation approach:
- GPT-5 handles report grading and final quality checks
- Nano handles tool calls with strict context rules for efficiency
- Agents operate in fan-out system with parallel task execution
- Final outputs formatted as markdown from JSON data structures
- MCP server integration for extended capabilities

## Consequences
**Positive:**
- **Cost efficiency**: Modular design with smaller models reduces costs significantly vs. $23/session for Sonnet 4
- **Modularity**: Specialized agents provide better control and easier debugging of individual workflow phases
- **Transparency**: Clear visibility into tool usage and workflow execution without excessive abstraction
- **Flexibility**: Easy to modify individual agents without affecting entire workflow
- **Parallelization**: Fan-out patterns enable efficient parallel execution of independent tasks
- **Scalability**: Can optimize individual agents and swap models based on task requirements
- **Learning opportunity**: Owen and John gain experience with modern agent framework design
- **Open source**: No vendor lock-in and ability to customize as needed

**Negative:**
- **Learning curve**: Both Owen and John need to learn FastAgent and FastAPI frameworks
- **Development time**: Modular approach requires more upfront design and wiring of components
- **Complexity**: Managing multiple specialized agents more complex than single model approach
- **Less proven**: FastAgent is newer and less battle-tested than alternatives like LangChain
- **Integration effort**: Requires 2 weeks of development to wire up system components
- **Potential over-engineering**: Modular design may be overkill for simpler proposals

## Date
2025-09-29