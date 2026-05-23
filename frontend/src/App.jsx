import { useState } from "react";
import axios from "axios";

function App() {

  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const uploadPDF = async () => {

    const formData = new FormData();
    formData.append("file", file);

    await axios.post(
      "http://127.0.0.1:8000/upload-pdf/",
      formData
    );

    alert("PDF Uploaded Successfully");
  };

  const askQuestion = async () => {

    const response = await axios.get(
      `http://127.0.0.1:8000/ask/?query=${question}`
    );

    setAnswer(response.data.answer);
  };

  return (

    <div className="min-h-screen bg-gray-100 flex flex-col items-center p-10">

      <h1 className="text-4xl font-bold mb-10">
        RAG AI Assistant
      </h1>

      <div className="bg-white p-6 rounded-xl shadow-md w-full max-w-2xl">

        <input
          type="file"
          className="mb-4"
          onChange={(e) => setFile(e.target.files[0])}
        />

        <button
          onClick={uploadPDF}
          className="bg-blue-500 text-white px-4 py-2 rounded"
        >
          Upload PDF
        </button>

        <div className="mt-8">

          <input
            type="text"
            placeholder="Ask question..."
            className="border p-2 w-full"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
          />

          <button
            onClick={askQuestion}
            className="bg-green-500 text-white px-4 py-2 rounded mt-4"
          >
            Ask AI
          </button>

          <div className="mt-6 bg-gray-100 p-4 rounded">

            <h2 className="font-bold mb-2">
              Answer:
            </h2>

            <p>{answer}</p>

          </div>

        </div>

      </div>

    </div>
  );
}

export default App;