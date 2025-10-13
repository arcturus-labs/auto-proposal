# Owen Zanzal and John Berryman

**Date:** September 29, 2025  
**Participants:** Owen Zanzal, John Berryman

## Overview

Owen proposed using FastAgent for modular workflows to reduce costs and improve efficiency, compared to using expensive models like Claude Code. John requested workflows set up for manual triggering to better understand the process before automating, with options for comparing Claude Code and FastAgent methods. Owen planned to transfer GitHub repo ownership to John and begin wiring components for FastAgent over the next **2 weeks**, with a follow-up meeting set for **October 13, 2025**. The short-term goal is for John to run workflows independently and integrate them into his proposal process. The long-term goal is for Owen to refine methods for broader application.

## Vision and Product Plan

Owen's plan includes agents designed for individuals and businesses to improve productivity by simplifying workflows. John wants to learn about FastAgent to enhance proposal creation and streamline processes. Owen aims to build a scalable side project with standardized workflows, allowing clients to easily use the service. Potential clients include tech professionals like John, as well as less technical users such as small business owners and executives. Owen considers the project a learning opportunity to build references for future clients, such as Click2Mail. John suggested that Owen narrow his target audience, as addressing both tech-savvy and less technical users might lack focus.

## Circleback Integration and Proposal Workflow Setup

Owen explained his current Circleback setup:
- Meetings trigger automation via Zapier, which generates GitHub issues with transcriptions
- Circleback summarizes meeting notes, though longer summaries face text size limits

Owen proposed using FastAgent as an alternative to Claude Code for these reasons:
- FastAgent offers modular design, splitting workflows into smaller tasks for better control
- Specialized agents perform tasks like searching, processing files, and optimizing outputs, reducing costs
- Expensive models like Claude Code's Sonnet 4 are costly (**$23** per session), which FastAgent avoids by using simpler models

Owen explained the existing pipeline for automated tasks:
- Circleback → Zapier → GitHub issues containing transcripts
- GitHub Actions process those issues, run Claude Code, and generate a pull request (PR) with a meeting summary

John prefers a manual starting point: pasting transcripts into GitHub issues instead of full automation. John requested setups that let him manually trigger workflows to understand every step.

## GitHub Workflow and Repo Ownership

Owen will transfer ownership of the GitHub repo to John while retaining access to collaborate. A new GitHub Action will integrate the pipeline for FastAgent, enabling John to test workflows. Two workflow options were presented:
- Using Claude Code, with John obtaining a subscription
- Using FastAgent, which Owen highlighted as better for complex tasks with modular designs

## Proposal Workflow Components and Goals

John outlined **4 key steps** in his workflow:
- **Search phase:** Analyze meeting transcripts and gather external information
- **Brainstorm phase:** Create a list of proposal ideas based on prior successes and meeting details
- **Draft phase:** Write a proposal draft based on brainstorming and research
- **Publish phase:** Submit a completed draft as a pull request (PR) in the repo

Owen suggested modular agents to handle each of these **4 steps**:
- Agents could run tasks in parallel, like searching for data or organizing brainstorming outputs
- Iterative revisions would improve outputs before moving to the next phase

## Next Steps

Owen and John will focus on getting the workflow running manually on John's system by pasting transcripts into GitHub issues. Owen will set up workflows that follow John's preference for manual input before automation. Owen will configure options in the repo for Claude Code and FastAgent workflows, allowing comparisons between the methods. Labels or tags will be added to selectively trigger specific workflows directly from GitHub issues. In future sessions, basic Circleback integration may be reintroduced, depending on John's comfort level.

## Timeline and Meeting Plans

John and Owen will meet periodically, with John dedicating **30 minutes** per session to implement workflows. Owen will check progress to ensure the workflow matches John's goals. The short-term goal: Enable John to operate workflows independently and tailor them to his proposal framework. The long-term goal: Help Owen refine reusable workflows for application in his broader business.

## FastAgent Development and Use Cases

John expressed interest in learning FastAgent and FastAPI, which are new tools for him. Owen explained:
- GPT-5 grades reports, while Nano handles tool calls with strict context rules for each agent
- Agents operate in a fan-out system, with tasks running parallel before combining results
- Final reports are human-readable markdown formatted from JSON data

Owen outlined FastAgent's strengths:
- Balances abstraction and flexibility without hiding crucial details
- Provides transparency by detailing tool usage and workflows

Owen suggested stress-testing FastAgent with large instruction files and MCP servers.

## Setup and Future Plans

Owen will begin setting up the FastAgent pipeline with an initial task loop. Agents will be identified and combined to finalize the reporting workflow. Owen will wire system components over the next **2 weeks**. A follow-up meeting is scheduled for **October 13, 2025**, to test the FastAgent setup.

## Key Decisions

- Transfer GitHub repo ownership from Owen to John while maintaining Owen's collaborative access
- Start with manual workflow triggering (copy-paste transcripts) rather than full Circleback automation
- Use FastAgent over Claude Code for primary implementation due to cost control and modularity benefits
- Create both Claude Code and FastAgent workflow options for comparison
- Use GitHub issue labels/tags for selective workflow triggering
- Establish 30-minute session format with periodic check-ins
- Set 2-week timeline for Owen to wire up system components
- Schedule follow-up meeting for October 13, 2025 to test FastAgent setup
- Implement 4-phase proposal workflow: Search → Brainstorm → Draft → Publish

## Action Items

### Owen Zanzal
- Transfer GitHub repo ownership to John while retaining collaborative access
- Set up GitHub workflow for FastAgent integration with issue processing
- Create workflow options for both Claude Code and FastAgent methods
- Configure labels/tags for selective workflow triggering from GitHub issues
- Wire FastAgent system components over the next 2 weeks
- Schedule follow-up meeting for October 13, 2025
- Set up initial task loop for FastAgent pipeline
- Identify and combine agents for reporting workflow

### John Berryman
- Obtain Claude Code subscription for comparison testing
- Test manual workflow by copy-pasting transcripts into GitHub issues
- Learn FastAgent and FastAPI frameworks

### Both
- Test and validate modular agent workflow for proposal generation