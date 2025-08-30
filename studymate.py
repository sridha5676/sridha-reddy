import PyPDF2
import openai

# Set your OpenAI API key here
openai.api_key = "your-openai-api-key"

def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        with open(pdf_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

def ask_question(pdf_text, question):
    messages = [
        {"role": "system", "content": "You are an expert tutor who answers questions clearly and concisely using provided study material."},
        {"role": "user", "content": f"Study Material:\n{pdf_text}\n\nQuestion: {question}\nAnswer:"}
    ]
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages,
            max_tokens=200,
            temperature=0.3,
            n=1,
        )
        answer = response.choices[0].message['content'].strip()
        return answer
    except Exception as e:
        return f"Error communicating with OpenAI API: {e}"

def main():
    pdf_path = "sample.pdf"  # Change to your PDF filename
    question = "Explain the main topic discussed in the PDF."

    print("Extracting text from PDF...")
    pdf_text = extract_text_from_pdf(pdf_path)

    if not pdf_text.strip():
        print("No text found in the PDF.")
        return

    print("Asking AI to answer your question...")
    answer = ask_question(pdf_text, question)

    print("\nAnswer from AI:")
    print(answer)

if __name__ == "__main__":
    main()

