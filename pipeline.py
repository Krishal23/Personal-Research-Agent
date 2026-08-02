from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain
from rich import print

def run_research_pipeline(topic: str)->dict:
    state = {}

    print("~"*10, "Search Agent Working","~"*10)
    search_agent = build_search_agent()
    
    search_results = search_agent.invoke({
        "messages" : [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })

    state["search_results"]=search_results['messages'][-1].content
    print("\n","~"*10, "Search Agent Results","~"*10)
    print("\n",state['search_results'])

    print("\n","~"*10, "Reader Agent Scraping Resources","~"*10)
    reader_agent = build_reader_agent()
    reader_result=reader_agent.invoke({
        "messages":[("user",
            f"Based on the following search results about {topic}, "
            f"pick the most relevant URL and scrape it for deeper content. \n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )]
    })

    state["scraped_content"]=reader_result['messages'][-1].content
    print("\n","~"*10, "Scraped Content","~"*10)
    print("\n",state['scraped_content'])
    
    print("\n","~"*10, "Writer Drafting Report","~"*10)

    research_combined = (
        f"Search Results : \n {state['search_results']}\n\n"
        f"Detailed Scraped Content : \n {state['scraped_content']}"
    )
    
    state['report']=writer_chain.invoke({'topic':topic,'research':research_combined})
    
    print("\n","~"*10, "Final Report","~"*10,"\n",state['report'])

    state['feedback']=critic_chain.invoke({"report":state["report"]})

    print("\n","~"*10, "Critic Feedback","~"*10,"\n",state['feedback'])

    return state


