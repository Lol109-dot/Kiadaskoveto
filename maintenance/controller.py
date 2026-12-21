import asyncio
import logging
import os
from datetime import datetime, timezone

import httpx
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")


class MaintenanceController:
    """Az alkalmazás állapotának ellenőrzéséért felel."""

    def __init__(self, api_url: str):
        self.api_url = api_url

    async def check_api(self) -> bool:
        """Aszinkron API-állapotellenőrzés."""
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(self.api_url)

                if response.status_code == 200:
                    logging.info("API működik.")
                    return True

                logging.warning(
                    "API válasza: %s", response.status_code
                )
                return False

        except httpx.RequestError as error:
            logging.error("API-kapcsolati hiba: %s", error)
            return False

    async def run_check(self):
        """Egy állapotellenőrzés végrehajtása."""
        now = datetime.now(timezone.utc)
        logging.info("Ellenőrzés: %s", now.isoformat())

        if await self.check_api():
            logging.info("Az alkalmazás rendben működik.")
        else:
            logging.warning("Az alkalmazás nem elérhető.")


async def main():
    controller = MaintenanceController(API_URL)
    await controller.run_check()


if __name__ == "__main__":
    asyncio.run(main())
