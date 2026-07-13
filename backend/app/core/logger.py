import logging

from pathlib import Path

from backend.app.core.config import LOG_LEVEL

LOG_DIR = Path("logs")

LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "glucosense.log"

logging.basicConfig(

    level=LOG_LEVEL,

    format="%(asctime)s | %(levelname)s | %(message)s",

    handlers=[

        logging.FileHandler(LOG_FILE),

        logging.StreamHandler()

    ]

)

logger = logging.getLogger("GlucoSenseAI")