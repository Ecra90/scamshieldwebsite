import Navbar from "./components/Navbar";
import ScamForm from "./components/ScamForm";
import "./App.css";

function App() {
  return (
    <div>
      <Navbar />

      <main className="container">
        <h1>Scam Shield</h1>

        <p className="subtitle">
          Paste any suspicious message, email, investment offer, or job posting
          and get an instant scam analysis.
        </p>

        <ScamForm />
      </main>
    </div>
  );
}

export default App;
