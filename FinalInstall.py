import json
import subprocess

def llamaInstall():
    print("Installing llama.cpp..")
    llama = subprocess.run('powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://llama.app/install.ps1 | iex"', shell=True)
    if(llama.returncode!=0):
        print("Retrying installation..")
        subprocess.run('powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://llama.app/install.ps1 | iex"', shell=True)
    print("llama installed successfully!")
    return 0

def LLMInstall():

    with open("Models.json", "r") as file:
        models = json.load(file)

    print("Your system can comfortably run the following (top 5) models: ")
    print("1: "+ models[0]["model_id"]) 
    print("2: "+ models[1]["model_id"])
    print("3: "+ models[2]["model_id"])
    print("4: "+ models[3]["model_id"])
    print("5: "+ models[4]["model_id"])
    
    finalmodel = int(input("\nWhich one of the following llms would you like to run? [a/b/c/d/e] ")) - 1
    finalmodel = models[finalmodel]["model_id"]
    print("\nInstalling..")
    subprocess.run(f"llama cli -hf {finalmodel}", shell=True)
    return 0


