
import { useState } from "react";
import axios from "axios";
import ReactMarkdown from "react-markdown";
import {
  Rocket,
  Search,
  BrainCircuit,
  BarChart3,
  Download,
  LoaderCircle
} from "lucide-react";
import "./App.css";

function App() {
  const [idea, setIdea] = useState("");
  const [report, setReport] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const analyzeStartup = async () => {
    if (!idea.trim()) {
      setError("Please enter a startup idea.");
      return;
    }

    setLoading(true);
    setError("");
    setReport("");

    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/analyze",
        {
          startup_idea: idea
        }
      );

      setReport(response.data.report);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        "Unable to connect to the backend."
      );
    } finally {
      setLoading(false);
    }
  };

  const downloadReport = () => {
    const blob = new Blob([report], {
      type: "text/markdown;charset=utf-8"
    });

    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");

    link.href = url;
    link.download = "StartupLens_Report.md";
    link.click();

    URL.revokeObjectURL(url);
  };

  return (
    <div className="dashboard">
      <header className="navbar">
        <div className="logo">
          <Rocket size={30} />
          <h2>StartupLens AI</h2>
        </div>
        <span>AI Market Intelligence</span>
      </header>

      <main className="main-content">
        <section className="hero">
          <h1>Validate Your Next Big Idea</h1>
          <p>
            AI-powered startup validation,
            market research and business intelligence.
          </p>
        </section>

        <section className="features">
          <div className="feature-card">
            <Search />
            <h3>Live Research</h3>
            <p>Real-time market insights</p>
          </div>

          <div className="feature-card">
            <BrainCircuit />
            <h3>Generative AI</h3>
            <p>Intelligent business analysis</p>
          </div>

          <div className="feature-card">
            <BarChart3 />
            <h3>Market Intelligence</h3>
            <p>Competitors, risks and opportunities</p>
          </div>
        </section>

        <section className="input-card">
          <h2>Describe Your Startup Idea</h2>

          <textarea
            placeholder="Example: An AI-powered fitness platform for college students in India..."
            value={idea}
            onChange={(e) => setIdea(e.target.value)}
          />

          <button
            onClick={analyzeStartup}
            disabled={loading}
          >
            {loading ? (
              <>
                <LoaderCircle className="spinner" />
                Analyzing your startup...
              </>
            ) : (
              <>
                <Rocket size={20} />
                Analyze Startup
              </>
            )}
          </button>

          {error && <p className="error">{error}</p>}
        </section>

        {loading && (
          <div className="loading-card">
            <LoaderCircle className="spinner" />
            <h3>AI agents are researching your idea</h3>
            <p>
              Collecting market data and generating
              your business intelligence report...
            </p>
          </div>
        )}

        {report && (
          <section className="report-card">
            <div className="report-header">
              <h2>Startup Analysis Report</h2>

              <button onClick={downloadReport}>
                <Download size={18} />
                Download Report
              </button>
            </div>

            <ReactMarkdown>{report}</ReactMarkdown>
          </section>
        )}
      </main>

      <footer>
        StartupLens AI | Powered by Generative AI & RAG
      </footer>
    </div>
  );
}

export default App;
