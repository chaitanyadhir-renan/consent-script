from cmd import PROMPT
from tabnanny import check
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse

from tools.confirmation import double_check
from tools.language_check import LanguageDetector
from tools.llm_provider import LLM_provider
from tools.asr import ASRProcess
from tools.comparision import comparision_of_consent

app = FastAPI()

@app.post("/consent-confirmation")
async def consent_confirmation(audio_file: UploadFile = File(...)):
    # Save the uploaded file to a temporary location
    contents = await audio_file.read()
    temp_file_path = f"/tmp/{audio_file.filename}"
    with open(temp_file_path, "wb") as f:
        f.write(contents)
    print("file has been fetched.")
    # Perform ASR on the audio file
    asr_instance = ASRProcess()
    asr_result = asr_instance.perform_asr(temp_file_path)
    print("file has been transcribed")

    #language check 
    language_checkpoint=LanguageDetector()
    lang= language_checkpoint.get_language(asr_result)
    
    if lang== 'en': 
        print("language detected : english")
        # Perform consent comparison
        comparison_instance = comparision_of_consent()
        comparison_result = comparison_instance.comparing_similarity(asr_result)
        print(f"comparision thorugh wer is : {comparison_result}")

        if (comparison_result == False):
            return JSONResponse(content={"check": False})
    
    BP=double_check()
    confirmation_prompt=BP.build_prompt(asr_result)
    print(f"prompt has been built: \n {confirmation_prompt}")

    llm=LLM_provider()
    result = llm.call_llm(confirmation_prompt)
    print("llm call succeeded.")
    # Assuming llm.call_llm returns a string or dict, parse it for True/False
    # Here, we check if the result indicates confirmation
    # Adjust the parsing logic based on the LLM response format
    # For example, assume result is a string containing "true" or "false"
    if isinstance(result, dict):
        # Example: result = {"check": True} or {"check": False}
        check_val = result.get("check", False)
    else:
        processed = str(result).strip().lower()
        if "true" in processed:
            check_val = True
        elif "false" in processed:
            check_val = False
        else:
            # fallback: if the LLM answer is ambiguous, treat as not confirmed
            check_val = False
    return JSONResponse(content={"check": check_val})
        
