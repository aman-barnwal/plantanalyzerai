from flask import Flask, render_template, request
from google import genai
from dotenv import load_dotenv
from PIL import Image
import os
import uuid

load_dotenv()

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    image_path = None

    if request.method == "POST":

        file = request.files["image"]

        if file:

            filename = f"{uuid.uuid4()}.jpg"
            filepath = os.path.join(
                UPLOAD_FOLDER,
                filename
            )

            file.save(filepath)

            image = Image.open(filepath)

            prompt = """
            You are an expert botanist.

            Analyze this plant image.

            Return:

             Plant Name

             Scientific Name

             Health Status

             Disease Detected

             Watering Advice

             Sunlight Advice

             Fertilizer Advice

             Treatment Suggestions

             Additional Notes
            """

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[
                    prompt,
                    image
                ]
            )

            result = response.text
            image_path = filepath

    return render_template(
        "index.html",
        result=result,
        image=image_path
    )

if __name__ == "__main__":
    app.run(debug=True)
