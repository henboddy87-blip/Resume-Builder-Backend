import os
import sys

db_path = "d:/Full-stack projects/resume-builder/backend/resume_builder.db"
try:
    if os.path.exists(db_path):
        os.remove(db_path)
        print("Successfully deleted resume_builder.db. The database will be recreated automatically with the new schema on the next Uvicorn request/restart.")
    else:
        print("resume_builder.db does not exist, so it will be created on next startup.")
except Exception as e:
    print(f"Failed to delete resume_builder.db: {e}. You may need to stop Uvicorn first and delete it manually.")
