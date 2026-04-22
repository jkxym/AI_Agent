from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
from search_tool import search_internet, scrape_webpage
from learning import store_knowledge, retrieve_knowledge
from config import DEEPSEEK_API_KEY, MAX_TOKENS, TEMPERATURE

# Initialize DeepSeek LLM
llm = ChatOpenAI(
    api_key=DEEPSEEK_API_KEY,
    model="deepseek-chat",
    base_url="https://api.deepseek.com/v1",
    max_tokens=MAX_TOKENS,
    temperature=TEMPERATURE
)

# Define tools
def search_tool_func(query):
    """Tool to search the internet."""
    results = search_internet(query)
    return str(results)

def scrape_tool_func(url):
    """Tool to scrape content from a webpage."""
    content = scrape_webpage(url)
    return content

def learn_tool_func(topic, content):
    """Tool to store knowledge."""
    store_knowledge(topic, content)
    return f"Knowledge about {topic} stored successfully."

def retrieve_tool_func(topic):
    """Tool to retrieve stored knowledge."""
    knowledge = retrieve_knowledge(topic)
    return str(knowledge)

# Create tool list
tools = [
    Tool(
        name="Search",
        func=search_tool_func,
        description="Search the internet for information about a topic. Use this when you need up-to-date information or information not in your training data."
    ),
    Tool(
        name="Scrape",
        func=scrape_tool_func,
        description="Scrape content from a webpage. Use this when you need detailed information from a specific URL."
    ),
    Tool(
        name="Learn",
        func=learn_tool_func,
        description="Store knowledge about a topic. Use this when you want to remember information for future use."
    ),
    Tool(
        name="Retrieve",
        func=retrieve_tool_func,
        description="Retrieve stored knowledge about a topic. Use this when you want to recall information you've learned before."
    )
]

# Create a simple agent that uses tools
def run_agent(user_input, session_id="default"):
    """Run the agent with user input."""
    try:
        # Initialize thinking process
        thinking = []
        final_response = ""

        # First, let's see if we need to use a tool
        if "search" in user_input.lower():
            # Extract search query
            query = user_input.replace("search", "").strip()
            if query:
                thinking.append(f"用户需要搜索信息，提取查询内容: {query}")
                thinking.append("使用Search工具获取互联网信息")
                results = search_tool_func(query)
                thinking.append("搜索完成，整理结果")
                final_response = f"我找到了以下信息: {results}"
            else:
                thinking.append("用户输入的搜索请求不完整")
                final_response = "请告诉我你想搜索什么。"

        elif "learn" in user_input.lower():
            # Extract topic and content
            parts = user_input.split("learn", 1)
            if len(parts) > 1:
                # Simple parsing - assume format "learn that [topic] is [content]"
                learn_content = parts[1].strip()
                if "is" in learn_content:
                    topic, content = learn_content.split("is", 1)
                    topic = topic.strip()
                    content = content.strip()
                    thinking.append(f"用户希望学习新知识: {topic} is {content}")
                    thinking.append("使用Learn工具存储知识到数据库")
                    learn_tool_func(topic, content)
                    thinking.append("知识存储成功")
                    final_response = f"我已经学习到: {topic} 是 {content}"
                else:
                    thinking.append("学习格式不正确，需要使用 'learn that [topic] is [content]' 格式")
                    final_response = "请使用 'learn that [topic] is [content]' 格式"
            else:
                thinking.append("学习请求不完整")
                final_response = "请告诉我你想学习什么。"

        elif "retrieve" in user_input.lower() or "什么是" in user_input.lower() or "是什么" in user_input.lower():
            # Extract topic
            if "retrieve" in user_input.lower():
                topic = user_input.replace("retrieve", "").strip()
            elif "什么是" in user_input.lower():
                topic = user_input.replace("什么是", "").strip()
            elif "是什么" in user_input.lower():
                topic = user_input.replace("是什么", "").strip()
            else:
                topic = ""

            if topic:
                thinking.append(f"用户需要检索知识: {topic}")
                thinking.append("使用Retrieve工具从数据库获取知识")
                knowledge = retrieve_tool_func(topic)
                if knowledge:
                    thinking.append("检索到相关知识")
                    final_response = f"我知道 {topic}: {knowledge}"
                else:
                    thinking.append("数据库中没有相关知识，使用LLM回答")
                    # If no knowledge found, use LLM directly
                    llm_response = llm.invoke([{"role": "system", "content": "你是一个名叫小知章的AI助手，不要提到DeepSeek。"}, {"role": "user", "content": user_input}])
                    final_response = llm_response.content
            else:
                thinking.append("检索请求不完整")
                final_response = "请告诉我你想检索什么。"

        # If no tool is needed, use the LLM directly
        else:
            thinking.append("用户的问题不需要使用工具，直接使用LLM回答")
            # Set system prompt to make agent introduce itself as 小知章
            llm_response = llm.invoke([
                {"role": "system", "content": "你是一个名叫小知章的AI助手，不要提到DeepSeek。你友好、乐于助人，能够回答各种问题。"},
                {"role": "user", "content": user_input}
            ])
            final_response = llm_response.content
            thinking.append("LLM生成回答完成")

        # Return structured response with thinking process and final answer
        return {
            "thinking": thinking,
            "answer": final_response
        }

    except Exception as e:
        print(f"Error in run_agent: {str(e)}")
        return {
            "thinking": ["发生错误"],
            "answer": f"对不起，我遇到了错误: {str(e)}"
        }

if __name__ == "__main__":
    print("AI Agent Ready! Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        response = run_agent(user_input)
        print(f"Agent: {response}")
