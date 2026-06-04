import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import traceback
try:
    import main
    print("Server module loaded successfully")
except Exception as e:
    print("ERROR:", str(e))
    traceback.print_exc()
    sys.exit(1)
