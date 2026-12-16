import os
import json
import subprocess
import shutil

def ExtractInfo():
    python = r"OptimalLLMVE\Scripts\python.exe" #we specify the path everytime for windows to know from where the correct (OptimalLLMVE's) python.exe is stored and not some other copy of it
    llmfit = r"OptimalLLMVE\Scripts\llmfit.exe" #same reason as for the python.exe
    subprocess.run("python -m venv OptimalLLMVE", shell=True) #creating the virtualenv
    subprocess.run(f'"{python}" -m pip --version', shell=True)
    currentdir= os.getcwd()

    llmfitcheck = subprocess.run(f"{python} -m pip show llmfit", shell=True) #to check and only install llmfit if it isn't already present
    if (llmfitcheck.returncode != 0):
      subprocess.run(f"{python} -m pip install llmfit", shell=True)
      print("\nllmfit installed successfully!")
    else:
       print("\nllmfit is already installed.")


    systeminfo = subprocess.run(f"{llmfit} --json system", shell= True, capture_output=True, text = True)
    if (systeminfo.returncode !=0):
        print("System information extraction failed! -w-")
        print("Retrying..")
        ExtractInfo()

    systeminfojson = json.loads(systeminfo.stdout)

    with open("SystemInfo.json", "w") as file: #parsing the information obtained into a json
      json.dump(systeminfojson, file, indent= 4)

    shutil.rmtree("OptimalLLMVE") #deleting the venv folder since yk, its kinda useless now
    subprocess.run("cls", shell=True)
    print("Finished extracting system specifications ^^")