# OD Agentic Platform

## 📐 Solution Architecture

**For a comprehensive solution architecture with detailed diagrams, see [SOLUTION_ARCHITECTURE.md](./SOLUTION_ARCHITECTURE.md)**

The architecture document includes:
- 6-layer system architecture with visual diagrams
- Agent workflows and data flows
- Component interaction diagrams
- Deployment architecture (current & future)
- Security architecture and content moderation
- Technology stack and cost optimization

---

## Executive Summary

### Overview

The **OD Agentic Platform** is an enterprise-grade AI-powered platform designed to transform how organizations conduct organizational development (OD) assessments and strategic research. Built on cutting-edge AI agent technology, it combines the power of GPT-4 with specialized autonomous agents that work collaboratively to deliver comprehensive, actionable insights.

### Key Business Value

**For Business Leaders:**

1. **Accelerated Decision-Making**: Reduce organizational assessment time from weeks to hours with AI-powered analysis that synthesizes internal documents, external research, and stakeholder insights.

2. **Data-Driven Insights**: Move beyond gut-feel decisions with comprehensive, evidence-based assessments that combine multiple data sources and apply proven organizational development frameworks.

3. **Cost Efficiency**: Eliminate expensive consulting engagements for routine assessments. The platform provides consultant-grade analysis at a fraction of the cost, scaling from $0.002 to $0.03 per 1,000 tokens depending on the model used.

4. **Risk Mitigation**: Built-in content moderation and quality control ensure all insights meet organizational standards and policy requirements, reducing reputational and compliance risks.

5. **Scalability**: Handle multiple concurrent assessments across different business units, enabling enterprise-wide organizational development initiatives without linear cost increases.

### Core Capabilities

#### 1. **Current State Assessment**
Conduct comprehensive organizational assessments covering:
- Organizational structure analysis with detailed reporting lines and role clarity
- Process assessment and documentation with efficiency metrics
- Technology stack evaluation with capability gap identification
- Resource and capability mapping with skills inventory
- Performance metrics evaluation with industry benchmarking
- Stakeholder analysis with influence mapping
- Gap analysis with prioritized, actionable recommendations

**Use Cases:**
- Pre-merger integration assessments
- Digital transformation readiness evaluations
- Organizational restructuring planning
- Process improvement initiatives
- Technology modernization roadmaps

#### 2. **Deep Research & Intelligence Gathering**
Execute comprehensive research initiatives including:
- Competitive intelligence gathering and market analysis
- Industry trend analysis and future-state modeling
- Stakeholder mapping and relationship analysis
- Multi-source information synthesis
- Strategic insights generation with actionable recommendations

**Use Cases:**
- Market entry strategy development
- Competitive positioning analysis
- Strategic planning initiatives
- Due diligence research
- Innovation opportunity identification

#### 3. **Intelligent Orchestration**
Coordinate multiple AI agents to handle complex, multi-faceted initiatives:
- Automated task delegation based on complexity analysis
- Parallel and sequential workflow management
- Quality checkpoints and validation gates
- Result aggregation and synthesis
- Continuous progress monitoring

**Use Cases:**
- Large-scale transformation programs
- Cross-functional initiative coordination
- Multi-stakeholder assessment projects
- Complex research initiatives

### Business Outcomes

- **Time Savings**: 80-90% reduction in assessment and research time
- **Quality Improvement**: Consistent, high-quality outputs with built-in validation
- **Cost Optimization**: Pay-per-use model eliminates fixed consulting costs
- **Scalability**: From single team assessment to enterprise-wide initiatives
- **Transparency**: Full audit trail and monitoring of all agent activities
- **Compliance**: Content moderation ensures policy adherence

---

## Technical Architecture

### System Overview

The OD Agentic Platform is built on a modern microservices architecture using FastAPI, with specialized AI agents powered by OpenAI's GPT-4 and GPT-4o-mini models. The platform follows clean architecture principles with clear separation of concerns across API, service, agent, and tool layers.

```
┌─────────────────────────────────────────────────────────────┐
│                      Web Interface                          │
│  (HTML/CSS/JS - Configuration, Monitoring, Assessments)     │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                   FastAPI Layer                             │
│  (/api/v1/endpoints - REST APIs with Pydantic validation)  │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                 Service Layer                               │
│  (Business logic, workflow orchestration)                   │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                  Agent Layer                                │
│  ┌──────────────┬─────────────────┬──────────────────┐    │
│  │ Base Agent   │ Current State   │ Deep Research    │    │
│  │ (Abstract)   │ Agent          │ Agent            │    │
│  └──────────────┴─────────────────┴──────────────────┘    │
│  ┌──────────────────────────────────────────────────┐     │
│  │         Orchestrator Agent                        │     │
│  └──────────────────────────────────────────────────┘     │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                   Tools Layer                               │
│  ┌─────────┬─────────┬──────────┬────────────┬──────────┐ │
│  │ RAG     │ Web     │ Document │ LLM        │ Cache    │ │
│  │ Tool    │ Search  │ Tool     │ Tool       │ Tool     │ │
│  ├─────────┼─────────┼──────────┼────────────┼──────────┤ │
│  │ Memory  │ Monitor │ Validate │ Vector     │ Moderate │ │
│  │ Tool    │ Tool    │ Tool     │ Store      │ (New)    │ │
│  └─────────┴─────────┴──────────┴────────────┴──────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### Technology Stack

**Backend:**
- **Framework**: FastAPI 0.104+ (async-first, high-performance)
- **Runtime**: Python 3.9+ with asyncio
- **AI/LLM**: OpenAI GPT-4-turbo, GPT-4o-mini
- **LLM Framework**: LlamaIndex 0.12+ for RAG and document processing
- **LangChain**: 0.1+ for agent workflows and chains
- **Document Processing**: PyMuPDF, pdfplumber, pytesseract
- **API Client**: OpenAI SDK, requests

**Frontend:**
- **Template Engine**: Jinja2
- **Styling**: Tailwind CSS
- **JavaScript**: Vanilla JS with modern async/await patterns
- **Icons**: Font Awesome 6

**Infrastructure:**
- **Server**: Uvicorn ASGI server
- **Monitoring**: LangSmith integration for observability
- **Logging**: Python logging with structured outputs
- **Configuration**: Pydantic settings with .env support

### Agent Architecture

#### Base Agent (Abstract)

All agents inherit from `BaseAgent`, which provides:

```python
class BaseAgent(ABC):
    """
    Abstract base class for all agents with built-in:
    - Content moderation wrapper (NEW)
    - Conversation history management
    - Status tracking (available/busy/error)
    - Input validation framework
    - Capability declaration
    """
```

**Key Features:**
- **Moderation Integration**: Automatic input/output content checking
- **State Management**: Track agent status across requests
- **History**: Maintain conversation context for multi-turn interactions
- **Validation**: Abstract validation methods for subclass customization

#### Specialized Agents

1. **Current State Agent**
   - Capabilities: Organizational analysis, process documentation, gap analysis
   - Tools: RAG, web search, document processing, LLM, validation, cache, monitoring
   - Workflow: Internal insights → External research → Document analysis → Synthesis

2. **Deep Research Agent**
   - Capabilities: Intelligence gathering, competitive analysis, trend research
   - Tools: RAG, web search, document processing, LLM, validation, cache, monitoring
   - Workflow: Multi-source gathering → Web research → Document analysis → Competitive intel → Stakeholder mapping → Synthesis

3. **Orchestrator Agent**
   - Capabilities: Task delegation, agent coordination, quality control
   - Tools: Orchestrator tool for agent coordination
   - Workflow: Task analysis → Agent selection → Coordination plan → Execution → Result aggregation

### Configurability

The platform provides comprehensive configurability through a modern web-based interface and Pydantic settings:

#### 1. **System Configuration** (`app/core/config.py`)

**Application Settings:**
- Application name, version, debug mode
- Server host, port, reload settings

**LLM Configuration:**
- Model selection (GPT-4-turbo, GPT-4o-mini, etc.)
- Temperature settings per use case
- Request timeouts
- Token limits per agent/workflow

**API Keys & Integrations:**
- OpenAI API key
- Perplexity API (optional)
- Google Serper API (optional)
- LlamaCloud API (optional)
- LangSmith for monitoring

**RAG Configuration:**
- Chunk size and overlap
- Embedding model selection
- Similarity search parameters
- Response generation mode

**Agent-Specific Settings:**
- Per-agent model selection
- Temperature tuning by workflow stage
- Quality iteration limits
- Timeout configurations

**Content Moderation Settings (NEW):**
- Enable/disable moderation globally
- Check input vs output content
- Category-specific thresholds (harassment, hate, self-harm, sexual, violence)
- Action on violation (block, warn, log)

#### 2. **Prompt Management** (`app/prompts/system_prompts.py`)

All system prompts are centralized and configurable:

- **Current State Assessment Prompts**: Main assessment, design principles, themes, case studies
- **Deep Research Prompts**: Research methodology, synthesis, insights generation
- **Orchestrator Prompts**: Task delegation, quality control, coordination

**Web Interface for Prompts:**
- Real-time prompt editing through configuration UI
- Preview before applying changes
- Save configurations locally or to server
- Reset to defaults option

#### 3. **Configuration Web UI**

Modern, user-friendly interface with:

- **Sidebar Navigation**: Quick access to Application, LLM, Agents, Prompts, Quality Control, Moderation sections
- **Sticky Action Bar**: Save/Reset buttons always visible
- **Live Validation**: Immediate feedback on configuration changes
- **Local Export**: Download configuration as timestamped JSON
- **Responsive Design**: Works on desktop and tablet

**Sections:**
- Application Settings
- LLM Configuration
- Agent Configuration
- Prompt Settings (with expandable text areas)
- Quality Control Settings
- Content Moderation (NEW)

### Monitoring & Observability

#### 1. **LangSmith Integration**

Complete observability for LLM calls and agent workflows:

```python
@langsmith_monitor(
    name="Current State Assessment",
    metadata={"agent": "current_state", "version": "1.0"}
)
async def assess_organization(...):
    # Automatic tracing and logging
```

**Tracked Metrics:**
- Token usage (input/output tokens)
- Latency per LLM call
- Agent execution times
- Success/failure rates
- Cost per request

#### 2. **Monitoring Dashboard** (`/monitoring`)

Real-time dashboard displaying:

**Agent Metrics:**
- Agent status (available/busy/error)
- Tasks completed
- Average response time
- Success rate

**LLM Metrics:**
- Total API calls
- Token usage (input/output/total)
- Estimated costs
- Average latency

**Quality Metrics:**
- Quality checks performed
- Average quality score
- Improvement iterations
- Failure rate

**Moderation Metrics (NEW):**
- Total content checks
- Violations detected
- Block rate by category
- Input vs output violations
- Category-wise breakdown (harassment, hate, self-harm, sexual, violence)

**Features:**
- Auto-refresh every 30 seconds
- Manual refresh button
- Visual charts and graphs
- Export metrics data

#### 3. **Application Logging**

Structured logging with configurable levels:

```python
logger.info(f"Agent {self.name} processing request")
logger.warning(f"Quality score below threshold: {score}")
logger.error(f"Agent execution failed: {error}")
```

**Log Storage:**
- File: `logs/app.log`
- Format: Timestamp, logger name, level, message
- Rotation: Configurable

### Guardrails & Content Moderation

#### OpenAI Moderation API Integration (NEW)

**Cost**: **FREE** (no charges from OpenAI)

**Features:**
- 11 content categories monitored
- ~200-400ms latency per check
- Configurable thresholds per category
- Dual-mode checking (input and output)

**Implementation:**

1. **Service Layer** (`app/services/moderation_service.py`)
   - `ModerationService`: Main service class
   - `ModerationResult`: Parsed results with custom threshold logic
   - Sync and async methods for flexibility
   - Fail-open strategy (allow content if API unavailable)

2. **Agent Integration** (`app/agents/base_agent.py`)
   ```python
   async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
       # Check input if enabled
       if settings.moderation_check_input:
           is_safe, violation, _ = await moderation_service.check_content_async(
               content=str(input_data),
               context="agent_input"
           )
           if not is_safe:
               return {"error": f"Input blocked: {violation}", "blocked": True}
       
       # Execute agent logic
       result = await self._execute_agent(input_data)
       
       # Check output if enabled
       if settings.moderation_check_output:
           is_safe, violation, _ = await moderation_service.check_content_async(
               content=str(result),
               context="agent_output"
           )
           if not is_safe:
               return {"error": f"Output blocked: {violation}", "blocked": True}
       
       return result
   ```

3. **Configuration**
   - Enable/disable per content type (input/output)
   - Set thresholds per category (0.0 = strict, 1.0 = lenient)
   - Choose action: block, warn, or log only

4. **Monitoring**
   - Track all moderation checks
   - Count violations by category
   - Separate input/output metrics
   - Display in monitoring dashboard

**Categories Monitored:**
- Harassment / Harassment-Threatening
- Hate / Hate-Threatening
- Self-harm / Self-harm Intent / Self-harm Instructions
- Sexual / Sexual-Minors
- Violence / Violence-Graphic

### Cost Tracking

#### Token-Based Cost Calculation

**GPT-4o-mini** (Default for most agents):
- Input: $0.150 per 1M tokens
- Output: $0.600 per 1M tokens

**GPT-4-turbo** (Current State Agent):
- Input: $10.00 per 1M tokens
- Output: $30.00 per 1M tokens

**Moderation API:**
- **FREE** (no cost)

#### Cost Estimation Example

**Current State Assessment (Typical):**
- Input tokens: ~3,000 (documents + prompts)
- Output tokens: ~2,000 (comprehensive assessment)
- Model: GPT-4-turbo

```
Cost = (3,000 × $10.00/1M) + (2,000 × $30.00/1M)
     = $0.03 + $0.06
     = $0.09 per assessment
```

**Deep Research (Typical):**
- Input tokens: ~2,000
- Output tokens: ~1,500
- Model: GPT-4o-mini

```
Cost = (2,000 × $0.150/1M) + (1,500 × $0.600/1M)
     = $0.0003 + $0.0009
     = $0.0012 per research task
```

**Monitoring Dashboard:**
- Real-time cost tracking per agent
- Cumulative costs per session
- Breakdown by model and agent type

### Quality Control

#### Multi-Layer Quality Assurance

1. **Input Validation**
   - Schema validation using Pydantic
   - Required field checking
   - Type validation

2. **Content Moderation**
   - Input checking before processing
   - Output checking before delivery
   - Policy violation detection

3. **Agent Validation**
   - Custom validation logic per agent
   - Business rule enforcement

4. **Iterative Refinement**
   - Quality scoring of outputs
   - Automatic re-generation if below threshold
   - Configurable max iterations

5. **Output Validation**
   - Completeness checking
   - Citation validation
   - Format compliance

**Configuration:**
- `max_quality_iterations`: Max refinement attempts
- `min_quality_score`: Minimum acceptable quality (0.0-1.0)
- `max_iterations`: Overall iteration limit

### RAG (Retrieval-Augmented Generation)

#### Document Processing Pipeline

1. **Ingestion**
   - Support: PDF, TXT, DOCX, images (via OCR)
   - Tools: PyMuPDF, pdfplumber, pytesseract
   - Storage: `data/` directory

2. **Chunking**
   - Configurable chunk size (default: 1000 tokens)
   - Overlap for context continuity (default: 200 tokens)

3. **Embedding**
   - Model: text-embedding-3-small (OpenAI)
   - Vector storage: In-memory (LlamaIndex)

4. **Retrieval**
   - Similarity search with configurable top-k (default: 5)
   - Hybrid search (dense + sparse)

5. **Generation**
   - Mode: tree_summarize (default)
   - Context-aware response generation

#### Integration

RAG is integrated into:
- **Current State Agent**: For internal document analysis
- **Deep Research Agent**: For document synthesis
- **All Agents**: Via `rag_tool`

### Security & Compliance

#### API Key Management
- Environment variable storage (`.env`)
- No hardcoded credentials
- Pydantic validation on startup

#### CORS Configuration
- Configurable origins
- Production-ready restrictions

#### Rate Limiting
- Configurable per-minute limits
- Protection against abuse

#### Content Moderation
- Policy enforcement on all inputs/outputs
- Compliance with OpenAI usage policies
- Audit trail for all checks

#### Data Privacy
- No data sent to external services (except OpenAI APIs)
- Local document storage
- Configurable data retention

---

## Installation & Setup

### Prerequisites

- Python 3.9 or higher
- OpenAI API key
- (Optional) Perplexity, Serper, LlamaCloud API keys

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "OD Agentic Platform"
   ```

2. **Create virtual environment**
   ```bash
   python3.9 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements/base.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the root directory:
   ```env
   # Required
   OPENAI_API_KEY=your_openai_api_key_here
   
   # Optional
   PERPLEXITY_API_KEY=your_perplexity_key
   SERPER_API_KEY=your_serper_key
   LLAMA_CLOUD_API_KEY=your_llamacloud_key
   LANGSMITH_API_KEY=your_langsmith_key
   
   # Application
   APP_NAME="OD Agentic Platform"
   DEBUG=false
   HOST=0.0.0.0
   PORT=8000
   
   # LLM Configuration
   MODEL_NAME=gpt-4o-mini
   TEMPERATURE=0.0
   
   # Moderation (NEW)
   MODERATION_ENABLED=true
   MODERATION_CHECK_INPUT=true
   MODERATION_CHECK_OUTPUT=true
   MODERATION_THRESHOLD_HARASSMENT=0.7
   MODERATION_THRESHOLD_HATE=0.7
   MODERATION_THRESHOLD_SELF_HARM=0.5
   MODERATION_THRESHOLD_SEXUAL=0.7
   MODERATION_THRESHOLD_VIOLENCE=0.7
   MODERATION_FAIL_ACTION=block
   ```

5. **Create data directory**
   ```bash
   mkdir -p data logs
   ```

6. **Run the application**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

7. **Access the platform**
   - Main UI: http://localhost:8000
   - API Docs: http://localhost:8000/docs
   - Monitoring: http://localhost:8000/monitoring
   - Configuration: http://localhost:8000/config

### Docker Deployment (Future)

```dockerfile
# Dockerfile example
FROM python:3.9-slim
WORKDIR /app
COPY requirements/base.txt .
RUN pip install -r base.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## Usage Guide

### 1. Current State Assessment

**Via Web UI:**
1. Navigate to "Current State Assessment" tab
2. Enter organization name
3. Upload relevant documents (optional)
4. Select focus areas
5. Click "Start Assessment"
6. View results in structured format

**Via API:**
```bash
curl -X POST "http://localhost:8000/api/v1/current-state/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "organization_name": "Acme Corp",
    "assessment_type": "comprehensive",
    "focus_areas": ["organizational_structure", "technology", "processes"]
  }'
```

### 2. Deep Research

**Via Web UI:**
1. Navigate to "Organization Research" tab
2. Enter research topic
3. Specify target entities (optional)
4. Select research depth
5. Click "Start Research"
6. Review synthesized findings

**Via API:**
```bash
curl -X POST "http://localhost:8000/api/v1/deep-research/research" \
  -H "Content-Type: application/json" \
  -d '{
    "research_topic": "Digital transformation trends in healthcare",
    "research_depth": "comprehensive",
    "target_entities": ["Mayo Clinic", "Cleveland Clinic"]
  }'
```

### 3. Configuration Management

**Via Web UI:**
1. Navigate to "Configuration" tab
2. Use sidebar to navigate to specific settings
3. Modify values as needed
4. Click "Save Settings" (sticky top bar)
5. Or click "Save Locally" to download JSON

**Configuration Sections:**
- **Application**: Basic app settings
- **LLM Settings**: Model, temperature, timeouts
- **Agent Configuration**: Per-agent settings
- **Prompt Settings**: Customize all system prompts
- **Quality Control**: Quality thresholds and iterations
- **Moderation**: Content safety settings (NEW)

### 4. Monitoring

**Via Web UI:**
1. Navigate to "Monitoring" tab
2. View real-time metrics:
   - Agent performance
   - LLM usage and costs
   - Quality metrics
   - Moderation statistics (NEW)
3. Click "Refresh" for latest data
4. Auto-refresh enabled (30s interval)

**Via API:**
```bash
# Get monitoring stats
curl "http://localhost:8000/api/v1/monitoring/stats"

# Get moderation stats (NEW)
curl "http://localhost:8000/api/v1/monitoring/moderation-stats"
```

---

## API Reference

### Endpoints

#### Current State Assessment

**POST** `/api/v1/current-state/analyze`
- Analyze organization's current state
- Body: `CurrentStateRequest`
- Response: `CurrentStateResponse`

**POST** `/api/v1/current-state/analyze-documents`
- Analyze specific documents
- Body: Document list
- Response: Analysis results

#### Deep Research

**POST** `/api/v1/deep-research/research`
- Conduct comprehensive research
- Body: `ResearchRequest`
- Response: Research findings

**POST** `/api/v1/deep-research/entity-research`
- Research specific entity
- Body: `EntityResearchRequest`
- Response: Entity analysis

#### Configuration

**GET** `/api/v1/config/`
- Get current configuration
- Response: All settings

**POST** `/api/v1/config/save`
- Save configuration (temporary POC feature)
- Body: Configuration JSON
- Response: Save confirmation

#### Monitoring

**GET** `/api/v1/monitoring/stats`
- Get monitoring statistics
- Response: Agent, LLM, quality metrics

**GET** `/api/v1/monitoring/moderation-stats` (NEW)
- Get moderation statistics
- Response: Moderation checks, violations, category breakdown

**GET** `/api/v1/monitoring/agents`
- Get agent statuses
- Response: Agent list with status

#### Agents

**GET** `/api/v1/agents/`
- List all agents
- Response: Agent capabilities and status

---

## Development

### Project Structure

```
OD Agentic Platform/
├── app/
│   ├── agents/              # Agent implementations
│   │   ├── base_agent.py
│   │   ├── current_state_agent.py
│   │   ├── deep_research_agent.py
│   │   └── orchestrator_agent.py
│   ├── api/                 # FastAPI routes
│   │   └── v1/
│   │       ├── endpoints/
│   │       └── router.py
│   ├── core/                # Core utilities
│   │   ├── config.py
│   │   ├── logging.py
│   │   └── monitoring.py
│   ├── prompts/             # System prompts
│   │   └── system_prompts.py
│   ├── services/            # Business logic
│   │   ├── agent_service.py
│   │   ├── current_state_service.py
│   │   ├── deep_research_service.py
│   │   └── moderation_service.py  (NEW)
│   ├── tools/               # Agent tools
│   │   ├── cache_tool.py
│   │   ├── document_tool.py
│   │   ├── llm_tool.py
│   │   ├── rag_tool.py
│   │   ├── web_search_tool.py
│   │   └── ...
│   ├── web/                 # Frontend
│   │   ├── static/
│   │   │   ├── css/
│   │   │   └── js/
│   │   └── templates/
│   └── main.py              # Application entry
├── data/                    # Document storage
├── logs/                    # Application logs
├── requirements/            # Dependencies
│   ├── base.txt
│   ├── dev.txt
│   └── prod.txt
├── tests/                   # Unit tests
└── README.md               # This file
```

### Adding a New Agent

1. **Create agent class**
   ```python
   # app/agents/my_agent.py
   from app.agents.base_agent import BaseAgent
   
   class MyAgent(BaseAgent):
       def __init__(self, model: str = "gpt-4o-mini"):
           super().__init__(
               name="My Agent",
               capabilities=["capability1", "capability2"],
               model=model
           )
       
       async def _execute_agent(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
           # Implementation
           pass
   ```

2. **Create service**
   ```python
   # app/services/my_service.py
   from app.agents.my_agent import MyAgent
   
   class MyService:
       def __init__(self):
           self.agent = MyAgent()
       
       async def perform_task(self, ...):
           return await self.agent.process(input_data)
   ```

3. **Create API endpoint**
   ```python
   # app/api/v1/endpoints/my_endpoint.py
   from fastapi import APIRouter
   from app.services.my_service import MyService
   
   router = APIRouter()
   service = MyService()
   
   @router.post("/my-task")
   async def my_task(...):
       return await service.perform_task(...)
   ```

4. **Register route**
   ```python
   # app/api/v1/router.py
   from app.api.v1.endpoints import my_endpoint
   
   api_router.include_router(
       my_endpoint.router,
       prefix="/my-endpoint",
       tags=["My Feature"]
   )
   ```

### Testing

```bash
# Run all tests
pytest

# Run specific test file
pytest app/tests/test_moderation.py

# Run with coverage
pytest --cov=app --cov-report=html
```

### Code Quality

```bash
# Format code
black app/

# Lint code
flake8 app/

# Type checking
mypy app/
```

---

## Troubleshooting

### Common Issues

**Issue**: ModuleNotFoundError
- **Solution**: Ensure virtual environment is activated and dependencies are installed

**Issue**: OpenAI API key not found
- **Solution**: Check `.env` file exists and `OPENAI_API_KEY` is set

**Issue**: Moderation not working
- **Solution**: Verify `MODERATION_ENABLED=true` in configuration

**Issue**: High costs
- **Solution**: Switch to GPT-4o-mini for non-critical workloads, check monitoring dashboard

**Issue**: Slow performance
- **Solution**: Enable caching, reduce similarity_top_k, use async endpoints

### Logs

Check `logs/app.log` for detailed error messages and stack traces.

---

## Roadmap

### Planned Features

- [ ] Database integration (PostgreSQL) for persistent storage
- [ ] User authentication and authorization
- [ ] Role-based access control (RBAC)
- [ ] Multi-tenant support
- [ ] Advanced caching with Redis
- [ ] Streaming responses for real-time feedback
- [ ] Custom agent builder UI
- [ ] Integration with Microsoft Teams/Slack
- [ ] Export to PowerPoint/Word
- [ ] Advanced analytics and reporting
- [ ] Llama Guard integration (alternative moderation)
- [ ] Fine-tuned models for domain-specific tasks

### Version History

**v1.0.0** (Current)
- Initial release
- Current State and Deep Research agents
- Orchestrator agent for coordination
- Web-based configuration UI
- Monitoring dashboard
- OpenAI Moderation API integration
- LangSmith integration
- RAG with document processing

---

## Contributing

### Guidelines

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Standards

- Follow PEP 8 style guide
- Add docstrings to all functions/classes
- Write unit tests for new features
- Update documentation

---

## License

[Your License Here]

---

## Support

For issues, questions, or contributions:
- **Email**: [Your Email]
- **Documentation**: [Your Docs URL]
- **Issues**: [Your Issue Tracker]

---

## Acknowledgments

- OpenAI for GPT-4 and moderation API
- LlamaIndex for RAG framework
- LangChain for agent orchestration
- FastAPI team for the excellent framework
- The open-source community

---

**Built with ❤️ for organizational development professionals**

