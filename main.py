from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse

from tools.asr.asr_process import asr_process
from tools.comparision.comparision_of_consent import comparision_of_consent

app = FastAPI()

@app.post("/consent-confirmation")
async def consent_confirmation(audio_file: UploadFile = File(...)):
    # Save the uploaded file to a temporary location
    contents = await audio_file.read()
    temp_file_path = f"/tmp/{audio_file.filename}"
    with open(temp_file_path, "wb") as f:
        f.write(contents)

    # Perform ASR on the audio file
    asr_instance = asr_process()
    asr_result = asr_instance.perform_asr(temp_file_path)

    # Perform consent comparison
    comparison_instance = comparision_of_consent()
    comparison_result = comparison_instance.comparing_similarity(asr_result)

    return JSONResponse(content={"asr_result": asr_result, "comparison_result": comparison_result})
