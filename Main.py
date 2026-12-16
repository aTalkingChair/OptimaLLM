import subprocess
subprocess.run("pip install tabulate", shell=True) 
subprocess.run("pip install -U huggingface_hub", shell=True)
subprocess.run("pip install rich", shell=True)
from UserSystemInfo import ExtractInfo
from ModelFilter import CountCheck
from FinalInstall import LLMInstall, llamaInstall
from rich.prompt import Confirm


def main():
    if Confirm.ask("Would you like to start using your '[bold][purple4]OptimaLLM[/purple4][bold]' now?", default=True):
        ExtractInfo()
        CountCheck() #calls filtermodels which calls modelcalc which calls survey
        llamaInstall()
        LLMInstall()
    else:
        print("No worries, please take your time.") 
        return 0

main()