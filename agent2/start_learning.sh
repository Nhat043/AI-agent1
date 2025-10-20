#!/bin/bash
# Start ADK Learning Project - Linux/Mac

echo "🚀 Starting ADK Patterns Learning Project"
echo "=========================================="

# Check if ADK is installed
if ! command -v adk &> /dev/null; then
    echo "❌ ADK not found. Please install Google ADK first."
    echo "   Visit: https://github.com/google/adk-python"
    exit 1
fi

# Navigate to project directory
cd "$(dirname "$0")"

echo "📁 Project directory: $(pwd)"
echo ""

# Start ADK web interface
echo "🌐 Starting ADK web interface..."
echo "   Access at: http://localhost:8080"
echo ""
echo "Available agents:"
echo "  - adk_patterns_agent (Main learning agent)"
echo "  - research_agent (Sub-agents)"
echo "  - data_processor (Sequences)" 
echo "  - batch_processor (Loops)"
echo "  - parallel_searcher (Parallel)"
echo "  - complex_workflow (Combined)"
echo ""

# Start ADK web interface
adk web agents
