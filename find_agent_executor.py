import langchain
print("LangChain version:", langchain.__version__)

# Try to find AgentExecutor
import importlib

# Check common locations
locations = [
    'langchain.agents',
    'langchain.agents.agent',
    'langchain.agents.executor',
    'langchain.agents.base',
]

for location in locations:
    try:
        module = importlib.import_module(location)
        if hasattr(module, 'AgentExecutor'):
            print(f"Found AgentExecutor in {location}")
            break
    except ImportError:
        pass
