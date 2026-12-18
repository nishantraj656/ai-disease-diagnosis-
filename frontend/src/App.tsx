
import { useEffect, useMemo, useState } from "react";
import "./App.css";
import {
  getSymptoms,
  predictDisease,
  getModelPerformance,
  getReports,
  getReportDownloadUrl,
  type ModelMetric,
  type ModelReport,
} from "./services/api";
import ConfusionMatrixHeatmap from "./components/ConfusionMatrixHeatmap";
import ClassificationReport from "./components/ClassificationReport";
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend
} from "recharts";

type Page = "Dashboard" | "Disease Prediction" | "Model Performance" | "Reports" | "About Project";

function App() {
  const [activePage, setActivePage] = useState<Page>("Dashboard");
  const [symptoms, setSymptoms] = useState<string[]>([]);
  const [selected, setSelected] = useState<string[]>([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [predicting, setPredicting] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState("");
  const [performance, setPerformance] = useState<ModelMetric[]>([]);
  const [performanceLoading, setPerformanceLoading] = useState(false);
  const [performanceError, setPerformanceError] = useState("");
  const [reports, setReports] = useState<ModelReport[]>([]);
  const [reportsLoading, setReportsLoading] = useState(false);
  const [reportsError, setReportsError] = useState("");
  const [selectedHeatmapModel, setSelectedHeatmapModel] =
  useState("decision_tree");
  

  useEffect(() => {
    getSymptoms()
      .then((data) => setSymptoms(data.symptoms))
      .catch(() => setError("Unable to connect to Python API."))
      .finally(() => setLoading(false));
  }, []);

 useEffect(() => {
  if (
    activePage !== "Model Performance" &&
    activePage !== "Dashboard"
  ) {
    return;
  }

  setPerformanceLoading(true);
  setPerformanceError("");

  getModelPerformance()
    .then((data) => {
      setPerformance(data.metrics);
    })
    .catch((error) => {
      console.error("Performance API Error:", error);
      setPerformanceError("Unable to load model performance data.");
    })
    .finally(() => {
      setPerformanceLoading(false);
    });
}, [activePage]);

  useEffect(() => {
    if (activePage !== "Reports") return;

    setReportsLoading(true);
    setReportsError("");

    getReports()
      .then((data) => setReports(data.reports))
      .catch(() => setReportsError("Unable to load reports."))
      .finally(() => setReportsLoading(false));
  }, [activePage]);

  const filteredSymptoms = useMemo(
    () =>
      symptoms.filter((symptom) =>
        symptom.toLowerCase().includes(search.toLowerCase())
      ),
    [symptoms, search]
  );

  const toggleSymptom = (symptom: string) => {
    setSelected((previous) =>
      previous.includes(symptom)
        ? previous.filter((item) => item !== symptom)
        : [...previous, symptom]
    );
    setResult("");
    setError("");
  };

const handlePrediction = async () => {
  if (selected.length === 0) {
    setError("Please select at least one symptom.");
    return;
  }

  setError("");
  setResult("");
  setPredicting(true);

  try {
    const response = await predictDisease(selected);
    setResult(response.predicted_disease);
  } catch (error) {
    console.error("Prediction Error:", error);

    if (error instanceof TypeError) {
      setError(
        "Unable to connect to the server. Please start the Python backend and try again."
      );
    } else {
      setError(
        "Prediction failed. Please check your symptoms and try again."
      );
    }
  } finally {
    setPredicting(false);
  }
};

  const menuItems: Page[] = [
    "Dashboard",
    "Disease Prediction",
    "Model Performance",
    "Reports",
    "About Project",
  ];

  return (
    <div className="app-container">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">+</div>
          <div>
            <h2>MediPredict</h2>
            <span>AI Disease System</span>
          </div>
        </div>

        <p className="menu-heading">MAIN MENU</p>

        <nav>
          {menuItems.map((item) => (
            <button
              key={item}
              className={`menu-item ${activePage === item ? "active" : ""}`}
              onClick={() => setActivePage(item)}
            >
              {item}
            </button>
          ))}
        </nav>

        <div className="sidebar-footer">
          <span>Machine Learning Project</span>
          <small>Academic Prototype</small>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <h2>{activePage}</h2>
            <p>AI-Based Disease Prediction System</p>
          </div>
          <div className="profile">
            <div className="avatar">A</div>
            <span>Administrator</span>
          </div>
        </header>

        
{activePage === "Dashboard" && (
  <>
    <section className="welcome-card">
      <div>
        <span className="welcome-label">
          MACHINE LEARNING BASED SYSTEM
        </span>
        <h1>AI Disease Prediction Dashboard</h1>
        <p>
          Explore symptom-based disease prediction using machine learning.
        </p>
        <button
          className="primary-btn"
          onClick={() => setActivePage("Disease Prediction")}
        >
          Start Prediction
        </button>
      </div>
      <div className="welcome-symbol">✚</div>
    </section>

    <section className="stats-grid">
      <div className="stat-card">
        <span>Total Records</span>
        <h2>43,022</h2>
        <small>Cleaned dataset</small>
      </div>

      <div className="stat-card">
        <span>Disease Classes</span>
        <h2>37</h2>
        <small>Selected categories</small>
      </div>

      <div className="stat-card">
        <span>Total Symptoms</span>
        <h2>171</h2>
        <small>Model input features</small>
      </div>

      <div className="stat-card">
        <span>ML Models</span>
        <h2>4</h2>
        <small>Trained algorithms</small>
      </div>

      <div className="stat-card">
        <span>Training Records</span>
        <h2>34,417</h2>
        <small>80% dataset</small>
      </div>

      <div className="stat-card">
        <span>Testing Records</span>
        <h2>8,605</h2>
        <small>20% dataset</small>
      </div>
    </section>

    <section className="content-card dashboard-chart">
      <h3>Model Accuracy Comparison</h3>
      <p>Test-set accuracy of all four machine learning models.</p>

 {performanceLoading ? (
  <p>Loading model performance...</p>
) : performanceError ? (
  <p className="error-message">{performanceError}</p>
) : (
  <ResponsiveContainer width="100%" height={380}>
    <BarChart
      data={performance.map((item) => ({
        model:
          item.Model === "GaussianNB"
            ? "Gaussian NB"
            : item.Model === "SVC"
            ? "SVC"
            : item.Model,
        Accuracy: Number((item.Accuracy * 100).toFixed(2)),
        Precision: Number((item.Precision * 100).toFixed(2)),
        Recall: Number((item.Recall * 100).toFixed(2)),
        F1Score: Number((item["F1 Score"] * 100).toFixed(2)),
      }))}
      margin={{ top: 20, right: 20, left: 10, bottom: 10 }}
    >
      <CartesianGrid strokeDasharray="3 3" />
      <XAxis dataKey="model" />
      <YAxis
        domain={[90, 100]}
        tickFormatter={(value) => `${value}%`}
      />
      <Tooltip formatter={(value) => [`${value}%`]} />
      <Legend />
      <Bar dataKey="Accuracy" fill="#16877d" />
      <Bar dataKey="Precision" fill="#2563eb" />
      <Bar dataKey="Recall" fill="#d97706" />
      <Bar dataKey="F1Score" fill="#9333ea" />
    </BarChart>
  </ResponsiveContainer>
)}

    </section>

    <section className="content-card">
      <h3>Machine Learning Models</h3>

      <div className="model-list">
        <div>Decision Tree <span>95.93%</span></div>
        <div>Random Forest <span>96.54%</span></div>
        <div>Gaussian Naive Bayes <span>96.44%</span></div>
        <div>SVM <span>96.64%</span></div>
      </div>

      <div className="best-model-info">
        <h3>Best Performing Model: Support Vector Machine</h3>
        <p>Test Accuracy: 96.64%</p>
        <p>F1 Score: 96.61%</p>
      </div>
    </section>
  </>
)}


        {activePage === "Disease Prediction" && (
          <>
            <section className="page-intro">
              <h2>Symptom Checker</h2>
              <p>Select symptoms to test the trained SVM model.</p>
            </section>

            <section className="content-card">
              <div className="symptom-toolbar">
                <input
                  type="search"
                  placeholder="Search symptoms..."
                  value={search}
                  onChange={(e) => setSearch(e.target.value)}
                />
                <strong>Selected: {selected.length}</strong>
              </div>

              {loading ? (
                <p>Loading symptoms...</p>
              ) : (
                <div className="symptom-grid">
                  {filteredSymptoms.map((symptom) => (
                    <label className="symptom-option" key={symptom}>
                      <input
                        type="checkbox"
                        checked={selected.includes(symptom)}
                        onChange={() => toggleSymptom(symptom)}
                      />
                      <span>{symptom}</span>
                    </label>
                  ))}
                </div>
              )}

              {filteredSymptoms.length === 0 && !loading && (
                <p>No matching symptoms found.</p>
              )}

              <div className="prediction-actions">
                <button
                  className="clear-btn"
                  onClick={() => {
                    setSelected([]);
                    setResult("");
                    setError("");
                  }}
                >
                  Clear Selection
                </button>

                <button
                  className="predict-btn"
                  onClick={handlePrediction}
                  disabled={predicting || symptoms.length === 0}
                >
                  {predicting ? "Predicting..." : "Predict Disease"}
                </button>
              </div>

              {error && <p className="error-message">{error}</p>}
            </section>

            {result && (
              <section className="result-panel">
                <h3>Prediction Result</h3>
                <h2>{result}</h2>
                <p>Generated by the SVM model. This is not a medical diagnosis.</p>
              </section>
            )}
          </>
        )}

        
      {activePage === "Model Performance" && (
        <>
          <section className="page-intro">
            <h2>Model Performance Analysis</h2>
            <p>Comparison of four machine learning algorithms.</p>
          </section>

          {performanceLoading && (
            <section className="content-card">
              Loading model performance...
            </section>
          )}

          {performanceError && (
            <section className="content-card error-message">
              {performanceError}
            </section>
          )}

          {!performanceLoading && !performanceError && performance.length > 0 && (
            <>
              {(() => {
                const bestModel = performance.reduce((best, current) =>
                  current.Accuracy > best.Accuracy ? current : best
                );

                const metrics = [
                  { key: "Accuracy", label: "Accuracy" },
                  { key: "Precision", label: "Precision" },
                  { key: "Recall", label: "Recall" },
                  { key: "F1 Score", label: "F1 Score" },
                ] as const;

                return (
                  <>
                    <section className="stats-grid">
                      <div className="stat-card">
                        <span>Total ML Models</span>
                        <h2>{performance.length}</h2>
                        <small>Evaluated algorithms</small>
                      </div>

                      <div className="stat-card">
                        <span>Best Model</span>
                        <h2>{bestModel.Model}</h2>
                        <small>Highest accuracy</small>
                      </div>

                      <div className="stat-card">
                        <span>Best Accuracy</span>
                        <h2>{(bestModel.Accuracy * 100).toFixed(2)}%</h2>
                        <small>Test dataset</small>
                      </div>

                      <div className="stat-card">
                        <span>Best F1 Score</span>
                        <h2>{(bestModel["F1 Score"] * 100).toFixed(2)}%</h2>
                        <small>Test dataset</small>
                      </div>
                    </section>

                    <section className="content-card performance-card">
                      <h3>Model Accuracy Comparison</h3>

                      {performance.map((model) => (
                        <div className="performance-row" key={model.Model}>
                          <div className="performance-label">
                            <span>{model.Model === "SVC" ? "Support Vector Machine" : model.Model}</span>
                            <strong>{(model.Accuracy * 100).toFixed(2)}%</strong>
                          </div>

                          <div className="performance-track">
                            <div
                              className="performance-fill"
                              style={{ width: `${model.Accuracy * 100}%` }}
                            />
                          </div>
                        </div>
                      ))}
                    </section>

                    <section className="content-card performance-card">
                      <h3>Detailed Model Metrics</h3>

                      <div className="table-scroll">
                        <table className="performance-table">
                          <thead>
                            <tr>
                              <th>Model</th>
                              {metrics.map((metric) => (
                                <th key={metric.key}>{metric.label}</th>
                              ))}
                            </tr>
                          </thead>

                          <tbody>
                            {performance.map((model) => (
                              <tr key={model.Model}>
                                <td>
                                  {model.Model === "SVC"
                                    ? "SVM"
                                    : model.Model}
                                </td>

                                {metrics.map((metric) => (
                                  <td key={metric.key}>
                                    {(model[metric.key] * 100).toFixed(2)}%
                                  </td>
                                ))}
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>

                      <p className="disclaimer">
                        Evaluation results from the selected synthetic test dataset.
                      </p>
                    </section>
                  </>
                );
              })()}
            </>
          )}
        </>
      )}
              
      {activePage === "Reports" && (
        <>
          <section className="page-intro">
            <h2>Project Reports</h2>
            <p>View and download machine learning evaluation reports.</p>
          </section>

          {reportsLoading && (
            <section className="content-card">
              Loading reports...
            </section>
          )}

          {reportsError && (
            <section className="content-card error-message">
              {reportsError}
            </section>
          )}

          {!reportsLoading && !reportsError && (
            <section className="reports-grid">
              {reports.map((report) => (
                <div className="content-card report-card" key={report.model}>
                  <h3>
                    {report.model === "svc"
                      ? "Support Vector Machine"
                      : report.model.replace("_", " ").toUpperCase()}
                  </h3>

                  <div className="report-status">
                    <span>Classification Report</span>
                    <strong>
                      {report.classification_report ? "Available" : "Missing"}
                    </strong>
                  </div>

                  {report.classification_report && (
                    <a
                      className="report-download"
                      href={getReportDownloadUrl(report.model, "classification")}
                    >
                      Download Classification Report
                    </a>
                  )}

                  <div className="report-status">
                    <span>Confusion Matrix</span>
                    <strong>
                      {report.confusion_matrix ? "Available" : "Missing"}
                    </strong>
                  </div>

                  {report.confusion_matrix && (
                    <a
                      className="report-download"
                      href={getReportDownloadUrl(report.model, "confusion_matrix")}
                    >
                      Download Confusion Matrix CSV
                    </a>
                  )}
                </div>
              ))}
            </section>
          )}
          <div className="heatmaps-section">
  <h2>Confusion Matrix Visualizations</h2>

  <div className="heatmap-selector">
    <label htmlFor="heatmap-model">Select Machine Learning Model</label>

    <select
      id="heatmap-model"
      value={selectedHeatmapModel}
      onChange={(e) => setSelectedHeatmapModel(e.target.value)}
    >
      <option value="decision_tree">Decision Tree</option>
      <option value="random_forest">Random Forest</option>
      <option value="gaussiannb">Gaussian Naive Bayes</option>
      <option value="svc">Support Vector Machine</option>
    </select>
  </div>

  <ConfusionMatrixHeatmap
    model={selectedHeatmapModel}
    title={
      selectedHeatmapModel === "decision_tree"
        ? "Decision Tree"
        : selectedHeatmapModel === "random_forest"
        ? "Random Forest"
        : selectedHeatmapModel === "gaussiannb"
        ? "Gaussian Naive Bayes"
        : "Support Vector Machine"
    }
  />
  <ClassificationReport
  model={selectedHeatmapModel}
  title={
    selectedHeatmapModel === "decision_tree"
      ? "Decision Tree"
      : selectedHeatmapModel === "random_forest"
      ? "Random Forest"
      : selectedHeatmapModel === "gaussiannb"
      ? "Gaussian Naive Bayes"
      : "Support Vector Machine"
  }
/>

</div>
        </>
      )}


        
{activePage === "About Project" && (
  <div className="about-page">

    {/* Project Header */}
    <section className="about-hero">
      <div className="about-icon">✚</div>
      <div>
        <span className="about-label">MACHINE LEARNING PROJECT</span>
        <h2>About MediPredict</h2>
        <p>
          Machine Learning-Based Disease Prediction System
        </p>
      </div>
    </section>

    {/* Project Overview */}
    <section className="content-card about-section">
      <h3>Project Overview</h3>
      <p>
        MediPredict is an academic machine learning prototype
        developed to study symptom-based disease classification.
        It uses four supervised machine learning algorithms to
        analyze selected symptoms and predict a disease category.
      </p>
    </section>

    {/* Dataset Statistics */}
    <section className="about-section">
      <h3>Dataset Overview</h3>

      <div className="about-stats">
        <div className="about-stat-card">
          <h2>43,022</h2>
          <p>Total Records</p>
        </div>

        <div className="about-stat-card">
          <h2>37</h2>
          <p>Disease Classes</p>
        </div>

        <div className="about-stat-card">
          <h2>171</h2>
          <p>Symptom Features</p>
        </div>

        <div className="about-stat-card">
          <h2>4</h2>
          <p>ML Algorithms</p>
        </div>
      </div>

      <p className="about-note">
        Dataset: Artificially generated disease and symptom data.
      </p>
    </section>

    {/* Objectives */}
    <section className="content-card about-section">
      <h3>Project Objectives</h3>
      <ul>
        <li>Study symptom-based disease classification.</li>
        <li>Apply supervised machine learning algorithms.</li>
        <li>Compare model performance using evaluation metrics.</li>
        <li>Develop a web-based prediction interface.</li>
        <li>Visualize model results and classification reports.</li>
      </ul>
    </section>

    {/* Methodology */}
    <section className="content-card about-section">
      <h3>Project Methodology</h3>

      <div className="methodology-list">
        <div className="method-step">
          <span>01</span>
          <div>
            <h4>Data Collection</h4>
            <p>Collected an artificially generated disease and symptom dataset.</p>
          </div>
        </div>

        <div className="method-step">
          <span>02</span>
          <div>
            <h4>Data Preprocessing</h4>
            <p>Cleaned records, handled conflicting symptom patterns and removed constant features.</p>
          </div>
        </div>

        <div className="method-step">
          <span>03</span>
          <div>
            <h4>Feature Engineering</h4>
            <p>Prepared 171 binary symptom features for model training.</p>
          </div>
        </div>

        <div className="method-step">
          <span>04</span>
          <div>
            <h4>Model Training</h4>
            <p>Trained and evaluated four machine learning algorithms using an 80:20 train-test split.</p>
          </div>
        </div>

        <div className="method-step">
          <span>05</span>
          <div>
            <h4>Model Evaluation</h4>
            <p>Compared accuracy, precision, recall, F1-score and confusion matrices.</p>
          </div>
        </div>
      </div>
    </section>

    {/* Algorithms */}
    <section className="content-card about-section">
      <h3>Machine Learning Algorithms</h3>

      <div className="about-algorithms">
        <div>Decision Tree</div>
        <div>Random Forest</div>
        <div>Gaussian Naive Bayes</div>
        <div>Support Vector Machine (SVM)</div>
      </div>
    </section>

    {/* Best Model */}
    <section className="about-best-model">
      <span>BEST PERFORMING MODEL</span>
      <h2>Support Vector Machine</h2>
      <div className="about-best-score">96.64%</div>
      <p>Test-set Accuracy</p>
      <p>F1 Score: 96.61%</p>
    </section>

    {/* Technology Stack */}
    <section className="content-card about-section">
      <h3>Technology Stack</h3>

      <div className="about-tech">
        <span>Python</span>
        <span>FastAPI</span>
        <span>React</span>
        <span>TypeScript</span>
        <span>Scikit-learn</span>
        <span>Pandas</span>
        <span>NumPy</span>
        <span>Recharts</span>
      </div>
    </section>

    {/* Limitations */}
    <section className="about-warning">
      <h3>Project Limitations & Disclaimer</h3>
      <p>
        This project uses an artificially generated dataset and
        is intended strictly for academic and educational purposes.
        Its results do not establish real-world clinical accuracy.
        It must not be used for medical diagnosis or treatment
        decisions. Always consult a qualified healthcare professional.
      </p>
    </section>

  </div>
)}


        <footer className="disclaimer">
          Educational prototype only. Not a medical diagnosis.
          Consult a qualified healthcare professional for medical concerns.
        </footer>
      </main>
    </div>
  );
}

export default App;
