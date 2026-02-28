from tools import get_bbc_news, get_today_date
from agent import create_agent

print("="*70)
print("BBC News Summary:")
print("="*70)
input_text = "technology" #You can change this to "business" or "world"
print("\nToday's date:")
print(get_today_date())

print("\nTop headlines:")
print(get_bbc_news(input_text))

#try to create an agent
agent = create_agent()
if agent:
    result = agent.invoke({
        "messages": [("user", "Give me today's date and a short summary of the top headlines for technology today.")]
    })

    print("="*70)
    print("BBC News Summary from Agent:")
    print("="*70)
    print(result["messages"][-1].content)
    
else:
    print("Agent could not be created. Please check your OpenAI API key.")