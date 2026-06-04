import sys
sys.path.insert(0, r'E:\工作目录\ChillPoster')

try:
    import uvicorn
    print("uvicorn ok")
    import fastapi
    print("fastapi ok")
    import main
    print("main imported successfully")
except Exception as e:
    import traceback
    print("ERROR:", str(e))
    traceback.print_exc()
