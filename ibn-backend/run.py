
from app.db.database import Base, engine
from app.models.intent_sql_model import IntentDB

import sys
import os
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

# Create the table(s)
Base.metadata.create_all(bind=engine)

from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
