# Project Structure

This document outlines the directory structure and organization of the RALOP project.

## Directory Overview

```
ralop/
├── README.md                 # Project overview and documentation
├── LICENSE                   # MIT License
├── PROJECT_STRUCTURE.md      # This file - project organization
├── docs/                     # Additional documentation
├── research/                 # Research materials and literature reviews
├── src/                      # Source code
│   ├── conversation/         # Conversation engine and moderation
│   ├── matching/             # Profile matching algorithms
│   ├── knowledge/            # Knowledge base and conversation templates
│   └── analytics/            # Analytics and feedback systems
└── tests/                    # Test suites
```

## Component Details

### src/conversation/
The core conversation engine that mediates dialogue between participants.

**Key responsibilities:**
- LLM-powered dialogue moderation
- State machine for conversation phases
- Real-time sentiment analysis
- Intervention triggers and de-escalation strategies

**Planned modules:**
- `moderator.py` - Main LLM moderator
- `phases.py` - Conversation phase management
- `sentiment.py` - Sentiment analysis
- `interventions.py` - Escalation detection and response

### src/matching/
Profile and matching system for connecting dialogue participants.

**Key responsibilities:**
- Value-based profiling (not political identity)
- Compatibility matching algorithms
- Optional anonymity features

**Planned modules:**
- `profile.py` - User profile creation and management
- `matcher.py` - Compatibility matching algorithm
- `anonymity.py` - Privacy and anonymity features

### src/knowledge/
Knowledge base containing de-polarization research and conversation templates.

**Key responsibilities:**
- Curated de-polarization research database
- Best practices for mediated dialogue
- Conversation templates by topic
- Escalation/de-escalation strategy library

**Planned modules:**
- `database.py` - Research database interface
- `templates.py` - Conversation template management
- `strategies.py` - Intervention strategies

### src/analytics/
Analytics and feedback systems for measuring impact.

**Key responsibilities:**
- Polarization metrics (pre/post conversation)
- Sentiment trajectory tracking
- Qualitative feedback collection
- Continuous improvement loop

**Planned modules:**
- `metrics.py` - Polarization measurement
- `tracking.py` - Sentiment and engagement tracking
- `feedback.py` - User feedback collection

### docs/
Additional project documentation.

**Planned contents:**
- API documentation
- Architecture diagrams
- Development guides
- Deployment guides

### research/
Research materials supporting evidence-based approach.

**Planned contents:**
- Literature reviews
- Research paper summaries
- Data from studies
- References and citations

### tests/
Test suites for all components.

**Planned structure:**
- Unit tests for each module
- Integration tests
- End-to-end conversation flow tests
- Performance benchmarks

## Development Workflow

1. **Feature Branch**: Create branches from `main` (e.g., `feature/conversation-moderator`)
2. **Testing**: Ensure all tests pass before committing
3. **Documentation**: Update relevant docs with changes
4. **Pull Request**: Create PR with clear description of changes
5. **Review**: Address review feedback
6. **Merge**: Merge to `main` after approval

## Technology Stack

To be determined based on research phase, likely to include:

- **Backend**: Python/TypeScript (tbd)
- **LLM Integration**: OpenAI API / Anthropic API / open-source models
- **Database**: PostgreSQL + Vector database for semantic search
- **Frontend**: React/Next.js (tbd)
- **Infrastructure**: Cloud-native deployment (AWS/GCP/Azure)

## Contributing

See README.md for contribution guidelines.
