# Circular import fixed: removed 'from main import ai'
from google import genai
from single_news import news

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(api_key="AIzaSyDj98h2ncNGQgoYZ68B0noAN1U4dNL_stw")


def ai():

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""Sen ushbu yangilik bo'yicha o'z fikringni qisqa bayon qilishing kerak. Tasavvur qil, sen jurnalist muharrirsan va bu yangilikni qisqaroq qilib qaytarish butun bir davlatni mediasavodxoligini 100 foizga oshiradi
        
        yangilik:{news()} """,
    )

    try:
        with open("summary.txt", "a") as f:
            f.write(response.text + "\n")
    except:
        print("xatolik")

    finally:
        print("Tugadi")
