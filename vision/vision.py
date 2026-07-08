import io
import os
import mss
from PIL import Image
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def see(prompt):

    with mss.mss() as sct:

        monitor = sct.monitors[1]

        img = sct.grab(monitor)

        image = Image.frombytes(
            "RGB",
            img.size,
            img.rgb
        )

    buffer = io.BytesIO()

    image.save(buffer, format="PNG")

    buffer.seek(0)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            prompt,
            image
        ]
    )

    return response.text