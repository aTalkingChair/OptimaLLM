import json
import subprocess
subprocess.run("pip install -U huggingface_hub")
from huggingface_hub import HfApi, list_models
from UserPreference import ModelCalc

def FilteredModels():
    api=HfApi()
    tag,parameters,often = ModelCalc()
    filteredmodels=[]

    models = api.list_models(pipeline_tag=tag, sort= "likes", limit= 100, num_parameters=f"max:{int(parameters*1.10)}")
    
    for x in models:
        if x.safetensors and x.safetensors.parameters:
            modelparameters = sum(x.safetensors.parameters.values()) #adding up all the weights stored in hf safetensors file if it exists
        else:
            modelparameters = None #otherwise we skip it down
        
        filteredmodels.append({"model_id": x.id,"parameters": modelparameters, "likes": x.likes})

        def getparameters(model): #defining an inner function to get back the parameter count from the dictionary 'model'
            return model["parameters"] or 0
        filteredmodels.sort(key=getparameters, reverse=True)

        with open("Models.json", "w", encoding="utf-8") as file:
           json.dump(filteredmodels, file, indent=4, ensure_ascii=False)
