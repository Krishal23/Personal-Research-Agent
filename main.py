import os
from pipeline import run_research_pipeline

os.system('cls' if os.name == 'nt' else 'clear')

print("~"*10, "Personal Research Agent","~"*10)
print(f"\ntype {"exit"} TO EXIT !!\n")


while(True):
    topic=input("\n Enter a Research Topic: ")
    if(topic.lower()=="exit"):
        print("~"*10, "See You Soon!","~"*10,'\n')
        break
    run_research_pipeline(topic)
    print("\n","="*40,"\n\n")

