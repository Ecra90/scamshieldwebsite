import { useState } from "react";
import ResultCard from "./ResultCard";

function ScamForm() {
  const [text, setText] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

 const analyzeScam = async () => {
  if (!text.trim()) return;

  try {
    setLoading(true);

    const res = await fetch("http://127.0.0.1:5000/analyze", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ text })
    });

    const data = await res.json();
    setResult(data);

  } catch (error) {
    console.error("Backend error:", error);
    alert("Cannot connect to backend");
  } finally {
    setLoading(false);
  }
};

  return (
    <>
      <textarea
        className="input-box"
        placeholder="Paste suspicious message here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <button
        className="analyze-btn"
        onClick={analyzeScam}
        disabled={loading}
      >
        {loading ? "Analyzing..." : "Analyze"}
      </button>

      {result && <ResultCard result={result} />}
    </>
  );
}

export default ScamForm;