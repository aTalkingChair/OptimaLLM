import json
from huggingface_hub import HfApi, list_models
from UserPreference import ModelCalc

def FilterModels():
    api=HfApi()
    tag,parameters,often = ModelCalc()
    filteredmodels=[]

    models = api.list_models(pipeline_tag=tag, sort= "likes", limit= 100, num_parameters=f"min:{parameters*0.8:g}B,max:{parameters*1.10:g}B", expand=["safetensors", "likes"])
    
    for xmodel in models:
        if xmodel.safetensors and xmodel.safetensors.parameters:
            modelparameters = sum(xmodel.safetensors.parameters.values()) #adding up all the weights stored in hf safetensors file if it exists
        else:
            modelparameters = None #otherwise we skip it down
        
        filteredmodels.append({"model_id": xmodel.id,"parameters": modelparameters, "likes": xmodel.likes})

    def getparameters(model): #defining an inner function to get back the parameter count from the dictionary 'model'
        return model["parameters"] or 0
    def getlikes(model):
        return model["likes"] or 0 #sort for likes
        
    filteredmodels.sort(key=getparameters, reverse=True)
    filteredmodels.sort(key=getlikes, reverse= True)

    with open("Models.json", "w", encoding="utf-8") as file:
        json.dump(filteredmodels, file, indent=4, ensure_ascii=False)

    return len(filteredmodels) or 0

def CountCheck():
    count = int(FilterModels()) #calls FilterModels which calls the entire survey thingy
    while(count==0):
        print("Sorry, we couldn't find a suitable model for your specific constraints :<\nPlease try selecting a more popular category instead.. ")
        FilterModels()
    return count