# ADK Advanced Patterns Learning Project

This project demonstrates advanced Google ADK patterns:
- **Sub-agents**: Agent delegation and specialization
- **Sequences**: Step-by-step workflows
- **Loops**: Iterative processing
- **Parallel**: Concurrent execution

## 🚀 Quick Start

### Option 1: Easy Start (Recommended)
```bash
# Windows
start_learning.bat

# Linux/Mac
chmod +x start_learning.sh
./start_learning.sh
```

### Option 2: Manual ADK Commands
```bash
# Start ADK web interface
adk web agents

# Or run individual agents
adk run main
```

## Project Structure
```
agent2/
├── README.md
├── requirements.txt
├── adk_config.yaml      # ADK configuration
├── start_learning.sh    # Linux/Mac startup script
├── start_learning.bat   # Windows startup script
├── main.py              # Main ADK patterns agent
├── sub_agents/          # Sub-agent examples
├── sequences/           # Sequential workflows
├── loops/              # Loop processing
├── parallel/           # Parallel execution
├── combined/           # Complex workflows
└── utils/              # Shared utilities
```

## Learning Path
1. **Sub-agents** - Start with agent delegation
2. **Sequences** - Learn step-by-step workflows
3. **Loops** - Understand iterative processing
4. **Parallel** - Master concurrent execution
5. **Combined** - Build complex workflows

## Running Examples with ADK

### Method 1: Using ADK Web Interface (Recommended)
```bash
# Navigate to the project directory
cd agent2

# Start ADK web interface
adk web agents

# Then access the web interface at http://localhost:8080
# Select the agent you want to run:
# - adk_patterns_agent (Main learning agent)
# - research_agent (Sub-agents)
# - data_processor (Sequences)
# - batch_processor (Loops)
# - parallel_searcher (Parallel)
# - complex_workflow (Combined)
```

### Method 2: Using ADK CLI
```bash
# Navigate to the project directory
cd agent2

# Run the main patterns learning agent
adk run main

# Or run individual examples
adk run sub_agents/research_agent
adk run sequences/data_processing  
adk run loops/batch_processing
adk run parallel/concurrent_search
adk run combined/complex_workflow
```

### Method 3: Direct Python (for development)
```bash
python main.py
python sub_agents/research_agent.py
python sequences/data_processing.py
python loops/batch_processing.py
python parallel/concurrent_search.py
python combined/complex_workflow.py
```
