import json
import subprocess
from rich.tree import Tree
from rich.console import Console
from rich import print

def llamaInstall():
    with Console().status("\n[turquoise2]Installing llamacpp..[/turquoise2]"):
        llama = subprocess.run('powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://llama.app/install.ps1 | iex"')
    if(llama.returncode!=0):
        Console().print("[red3]Installing failed -~-[red3]")
        with Console().status("[turquoise2]Installing llama.cpp..[/turquoise2]"):
            subprocess.run('powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://llama.app/install.ps1 | iex"', shell=True)
    Console().print("\n[green1]llamacpp installed successfully![/green1]")
    return 0

def LLMInstall():

    with open("Models.json", "r") as file:
        models = json.load(file)
    treeofmodels= Tree("\nYour system can comfortably run the following ([blue_violet]top 5[/blue_violet]) models: ")
    treeofmodels.add("1: "+ models[0]["model_id"])
    treeofmodels.add("2: "+ models[1]["model_id"])
    treeofmodels.add("3: "+ models[2]["model_id"])
    treeofmodels.add("4: "+ models[2]["model_id"])
    treeofmodels.add("5: "+ models[2]["model_id"])
    print(treeofmodels) 

    
    finalmodel = int(input("\nWhich one of the following LLMs would you like to run? [1/2/3/4/5]: ")) - 1
    finalmodel = models[finalmodel]["model_id"]
    with Console().status("[turquoise2]Installing..[/turquoise2]"):
        subprocess.run(f"llama cli -hf {finalmodel}", shell=True)
    Console().print("\n[chartreuse1]You're all set![/chartreuse1]")

    return 0