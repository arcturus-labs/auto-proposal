# Contract Proposal Workflow Description

## Overview

This workflow automatically detects potential contract opportunities from Circleback conversation transcripts and generates customized consulting proposals for John Berryman's services.

## Workflow Purpose

The system analyzes conversation transcripts to identify business opportunities, conducts automated company research, and creates professional proposals with human oversight before delivery.

## Trigger Conditions

**Trigger Type**: System-initiated  
**Source**: Circleback  
**Condition**: Transcript analysis detects potential contract opportunities based on:
- Business language patterns
- Project discussions
- Consulting needs indicators

## Input Sources

1. **Circleback Transcripts**
   - Conversation transcript data
   - Participant information
   - Meeting metadata

2. **Company Research Tools**
   - Public company information
   - Industry analysis
   - Recent news and business context

3. **John's Existing Proposals**
   - Template structures
   - Service offerings
   - Pricing models
   - Past proposal formats

4. **John Berryman Profile**
   - Skills and expertise areas
   - Case studies
   - Service capabilities from collaborator profile

## Workflow Steps

### Phase 1: Opportunity Detection
1. **Analyze Circleback transcript** for contract opportunity indicators
2. **Extract key information**: company name, industry, and key stakeholders from transcript
3. **Trigger researcher agent** to gather company intelligence and market context

### Phase 2: Analysis & Assessment
4. **Analyze company needs** based on transcript content and research findings
5. **Generate initial assessment** and opportunity summary
6. **Send email summary** to John with company analysis and opportunity assessment

### Phase 3: Proposal Development
7. **Request John's input** on proposal outline and preferred approach
8. **Wait for John's feedback** on outline and service focus areas
9. **Generate comprehensive proposal** based on John's outline preferences
10. **Structure proposal** using existing proposal templates and formats

### Phase 4: Delivery Preparation
11. **Create Google Doc** with fully-developed proposal content
12. **Send Google Doc link** to John for review and client delivery

## Trust Level & Human Oversight

**Trust Level**: Review Required  
This workflow includes mandatory human review checkpoints to ensure quality and appropriateness before client delivery.

## Agent Role

**Primary Role**: Contract Opportunity Detector and Proposal Generator

## Validation Criteria

The workflow ensures:
- ✅ Transcript accurately analyzed for business opportunity signals
- ✅ Company research is comprehensive and relevant to opportunity
- ✅ Email summary clearly articulates opportunity and next steps
- ✅ John's outline feedback is incorporated into final proposal
- ✅ Proposal follows established format and professional standards
- ✅ Google Doc is properly formatted and accessible
- ✅ All stakeholder information is accurately captured and referenced

## Feedback Mechanism

The workflow incorporates iterative refinement through:
- Email responses from John for outline approval
- Iterative proposal refinement based on John's input
- Human review checkpoints throughout the process

## Output Format

**Final Deliverable**: Professional proposal document with:
- Executive summary
- Company analysis
- Service offering
- Implementation approach
- Formal business tone with specific recommendations