import json
from tabulate import tabulate
from rich import print

def ErrorCheck(score):
    while(score>10 or score <0):
        score = input("Invalid Input, please try again [on a scale from 1 -> 10]: ")
    return score


def Survey():
    print("\nTo make sure you can get the best possible model for your need, answer the following question: ")
    print("**[ON A SCALE OF 1 -> 10]**\n")

    global terminal
    terminal = int(input("How familiar are you with using the terminal: ")) #for choosing either llamacpp or ollama
    terminal = ErrorCheck(terminal)

    global experience
    experience = int(input("How extensively have you used LLMs in the past: ")) #same as above
    experience =  ErrorCheck(experience)

    global finetunedfor 
    finetuned = int(input("Do you have a specific use-case in mind for it? [0: No | 1: Yes]: "))
    if(finetuned == 1):
        print("Which of the following cases would you mostly use it for? \n")
        options = [ ["(*default*) image-text-to-text", "text-to-image", "text-classification", "text-to-speech", "tabular-classification"], ["audio-text-to-text", "image-to-text", "question-answering", "text-to-audio", "reinforcement-learning"], ["video-text-to-text", "image-to-image", "translation", "audio-to-audio", "robotics"], ["visual-document-retrieval", "image-to-video", "summarization", "automatic-speech-recognition", "graph-ml"], ["visual-question-answering", "text-to-video", "text-generation", "", "zero-shot-object-detection"], ["document-question-answering", "text-to-3d", "sentence-similarity", "", ""], ["", "video-to-video", "", "", ""]]
        mainoptions = ["Multimodal", "Computer Vision", "Natural Language Processing", "Audio", "Others"]
        print(tabulate(options,headers=mainoptions, tablefmt="grid", headersglobalalign = "center"))
        finetunedfor = input("\nPlease enter your exact category name: ")
        finetunedfor.strip()
        finetunedfor.lower()
    elif(finetuned ==0):
        finetunedfor = "image-text-to-text"

    global often
    often = int(input("How often would you be using it in the background: ")) #lower %resources used to make sure their system dosen't explode-
    often = ErrorCheck(often)

    global fedup
    fedup = int(input("How strongly do you believe in anti-censorship: "))
    fedup = ErrorCheck(fedup)
    return (terminal, experience, finetunedfor, often, fedup)



def ModelCalc():
    terminal,experience,finetunedfor,often,fedup= Survey()

    if(terminal+experience <= 10 and terminal <=6):
        terminal = "Ollama" #wil add ollama support soon i swear :sob:
    else:
        terminal = "llama cpp"
    
    if(fedup>= 8):
        fedup="Abliterated Model"
    else:
        fedup="General Model"

    
    with open("Systeminfo.json", "r") as f:
        data = json.load(f)
    vram = data["system"]["gpu_vram_gb"]

    # parameters = (vram) * (32/Quantization) / 4 * 1.10 [here ive taken Q = 4, 10% for idle stuff]
    parameters = int(vram*0.55)
    if(often>=7):
        parameters = int(parameters - (parameters * 10/100))
    
    return(finetunedfor, parameters, often)