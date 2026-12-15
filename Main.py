import os
import subprocess
import shutil
from SystemInfo import ExtractInfo
from UserPreference import ModelCalc
from ModelFilter import FilteredModels
from FinalInstall import LLMInstall
from FinalInstall import llamaInstall
subprocess.run("pip install tabulate", shell=True)
subprocess.run("pip install -U huggingface_hub")
from huggingface_hub import HfApi, list_models

def main():
    userready = str(input("Would you like to start using your OptimaLLM now? [Yes/No]\n"))
    userready.strip()
    userready.lower()
    if(userready=="true" or userready=="yes" or userready=="y" or userready=="yeah" or userready=="start" or userready=="y"):
        ExtractInfo()
        FilteredModels() #calls modelcalc which calls survey
        llamaInstall()
        LLMInstall()
    else:
        print("No worries, please take your time.")
        return 0

main()