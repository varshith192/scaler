import subprocess
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
def run_environment():
    """
    Triggers the inference.py script and returns the captured output.
    """
    try:
        # Run inference.py and capture the stdout
        result = subprocess.run(
            ["python", "inference.py"],
            capture_output=True,
            text=True,
            check=True
        )
        output = result.stdout
        return JSONResponse(content={"status": "success", "output": output})
    except subprocess.CalledProcessError as e:
        return JSONResponse(
            status_code=500,
            content={"status": "error", "message": str(e), "output": e.stdout, "error": e.stderr}
        )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"status": "error", "message": f"An unexpected error occurred: {str(e)}"}
        )
