# Agentics - AI Workflow Automation Project

> **Automated Contract Proposal Generation from Conversation Transcripts**

## Overview

Agentics is an intelligent workflow automation system designed to detect business opportunities from conversation transcripts and automatically generate customized consulting proposals. The system leverages AI agents to analyze conversations, conduct research, and create professional proposals with human oversight.

## Project Purpose

This project automates the contract proposal process for consultants by:
- 🔍 **Detecting** potential opportunities in conversation transcripts
- 🔬 **Researching** companies and market context automatically
- 📝 **Generating** professional, customized proposals
- 👥 **Incorporating** human review and approval workflows

## Current Implementation Status

🚧 **In Development** - This project is currently being developed in collaboration with John Berryman (AI Consultant) to create automated workflows for his consulting business.

### Recent Activity
- **September 15, 2025**: Initial requirements gathering and workflow design
- **Current Focus**: Contract proposal workflow for John Berryman's AI consulting services

## Key Features

### 🤖 Automated Opportunity Detection
- Analyzes Circleback conversation transcripts
- Identifies business language patterns and consulting opportunities
- Extracts key stakeholder and company information

### 🔍 Intelligent Research
- Conducts automated company research
- Gathers market context and industry analysis
- Collects relevant business intelligence

### 📄 Proposal Generation
- Creates customized consulting proposals
- Uses existing templates and formats
- Incorporates service offerings and pricing models
- Generates professional Google Docs for delivery

### ✅ Human Oversight
- Mandatory review checkpoints
- Email summaries for human approval
- Iterative refinement based on feedback
- Quality assurance before client delivery

## Usage: Triggering Proposal Generation

The proposals agent can be triggered automatically using GitHub Issues (IssueOps pattern):

### Creating a Proposal Request

1. **Navigate to Issues** → Click "New Issue"
2. **Select Template** → Choose "Proposal Opportunity"
3. **Fill in Details**:
   - Company name and industry
   - Key stakeholders and contacts
   - Technical challenges identified
   - Opportunity context (transcripts, meeting notes, etc.)
   - Timeline and special instructions
4. **Submit Issue** → The proposals agent will automatically start processing

### What Happens Next

When you create an issue with the "proposal" label:
- ✅ GitHub Actions workflow triggers automatically
- ✅ Issue data is passed to the proposals agent
- ✅ Agent analyzes the opportunity and generates proposal
- ✅ Progress is visible in GitHub Actions tab
- ✅ Results are captured for review

### Manual Triggering

You can also trigger the workflow manually:
1. Go to **Actions** tab
2. Select **Proposals workflow**
3. Click **Run workflow**
4. This is useful for re-running or testing without creating an issue

## Workflow Architecture

### Primary Workflow: Contract Proposal Generation

**Trigger**: Circleback transcript analysis detects business opportunities

**Process Flow**:
1. **Opportunity Detection** → Analyze transcript for contract indicators
2. **Research Phase** → Automated company and market research
3. **Assessment** → Generate opportunity summary and email to consultant
4. **Proposal Development** → Create customized proposal based on feedback
5. **Delivery Preparation** → Format as Google Doc for review and client delivery

**Trust Level**: Review Required (Human oversight at key checkpoints)

## Technology Stack

- **CI/CD**: GitHub Actions (automated workflows)
- **Documentation**: Markdown-based project documentation
- **Integration**: Circleback transcript analysis
- **Output**: Google Docs integration for proposal delivery
- **AI Assistance**: GitHub Copilot with project-specific guidelines

## Development Guidelines

This project follows specific conventions and standards outlined in:
- **`AGENTS.md`**: Code style guidelines, git commit conventions, and project standards
- **`.github/copilot-instructions.md`**: GitHub Copilot configuration for consistent AI assistance
- **`CLAUDE.md`**: Claude-specific instructions and references

### Git Commit Convention
The project uses [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) format:
```
<type>[scope]: <description>
```
**Types**: `feat`, `fix`, `docs`, `refactor`, `ci`, `chore`  
**Scopes**: `workflow`, `agents`, `research`, `proposals`, `api`

## Project Structure

```
agentics/
├── .github/
│   ├── copilot-instructions.md # GitHub Copilot configuration
│   └── workflows/
│       └── hello-world.yml     # Sample GitHub Actions workflow
├── meetings/
│   └── 2025-09-15/
│       ├── AGENDA.md           # Meeting agenda and planning
│       ├── john-berryman-contract-proposal-workflow-description.md
│       └── john-berryman-services-profile.md
├── AGENTS.md                   # AI agent guidelines and conventions
├── CLAUDE.md                   # Claude-specific instructions
└── README.md                   # This file
```

## Use Case Example

**John Berryman's AI Consulting Services**
- **Expertise**: LLM application development, prompt engineering, search optimization
- **Service Areas**: AI strategy, model fine-tuning, search solutions, technical consulting
- **Publications**: "Prompt Engineering for LLMs" (O'Reilly), "Relevant Search" (Manning)
- **Location**: Nashville, TN

## Getting Started

### Prerequisites
- GitHub Actions access for workflow automation
- Circleback integration for transcript analysis
- Google Docs API for proposal generation
- Email integration for communication workflows

### Installation & Setup
```bash
# Clone the repository
git clone https://github.com/o3-cloud/agentics.git
cd agentics

# Review the development guidelines
cat AGENTS.md

# Review the workflow documentation
cat meetings/2025-09-15/john-berryman-contract-proposal-workflow-description.md
```

### Development Setup
Before contributing, please review:
1. **`AGENTS.md`** - Project standards and conventions
2. **`.github/copilot-instructions.md`** - AI assistance configuration
3. Meeting documentation in `meetings/2025-09-15/` for current requirements

## Roadmap

### Phase 1: Foundation (Current)
- [x] Requirements gathering with John Berryman
- [x] Workflow design and documentation
- [ ] Initial workflow scaffold
- [ ] Integration setup

### Phase 2: Core Implementation
- [ ] Circleback transcript analysis integration
- [ ] Company research automation
- [ ] Proposal generation engine
- [ ] Email notification system

### Phase 3: Enhancement
- [ ] Advanced opportunity detection algorithms
- [ ] Template customization system
- [ ] Performance analytics and reporting
- [ ] Multi-consultant support

## Contributing

This project is currently in active development. For questions or collaboration opportunities, please refer to the meeting documentation in the `meetings/` directory.

## License

This project is currently private and under development. License terms will be determined as the project evolves.

## Contact

For inquiries about this project or AI workflow automation consulting:

**John Berryman** - AI Consultant  
- Email: john@arcturus-labs.com
- Website: https://arcturus-labs.com/
- LinkedIn: https://www.linkedin.com/in/john-berryman-864b1713/

---

*Built with ❤️ for intelligent automation and better business processes*


---

# TODO
- proposal.yml directory finding is complex