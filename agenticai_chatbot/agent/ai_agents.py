
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from agent.llm_provider import get_llm
from agent.tools import get_tools
import traceback

def get_response_from_ai_agent(llm_id, messages, allow_search, system_prompt, provider, session_id="default"):
    try:
        llm = get_llm(provider, llm_id)
        tools = get_tools(allow_search)
        agent = create_react_agent(model=llm, tools=tools)

        # Build full conversation history
        conversation_messages = [SystemMessage(content=system_prompt)]
        
        # Add all previous messages
        for msg in messages[:-1]:
            if msg.role == "user":  # <-- CHANGE: msg.role (object attribute)
                conversation_messages.append(HumanMessage(content=msg.content))  # <-- CHANGE: msg.content
            else:
                conversation_messages.append(AIMessage(content=msg.content))  # <-- CHANGE: msg.content

        # Add current user message
        current_user_message = messages[-1].content if messages else ""  # <-- CHANGE: messages[-1].content
        conversation_messages.append(HumanMessage(content=current_user_message))

        # Invoke agent with full history
        state = {"messages": conversation_messages}
        response = agent.invoke(state)

        # Extract response
        if isinstance(response, dict):
            msgs = response.get("messages", [])
            ai_msgs = [m.content for m in msgs if isinstance(m, AIMessage)]
            return ai_msgs[-1] if ai_msgs else "No response from AI"
        return str(response)

    except Exception as e:
        traceback.print_exc()
        return {"error": str(e)}
